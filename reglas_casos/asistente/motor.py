"""Motor de inferencia genérico: encadenamiento hacia adelante y hacia atrás con estrategias."""

from asistente.explicacion import TrazadorExplicacion


class MotorInferencia:
    def __init__(self, base_conocimiento, estrategia="prioridad"):
        self.preguntas = base_conocimiento.get("preguntas", {})
        self.incompatibles = base_conocimiento.get("incompatibles", [])
        self.reglas = base_conocimiento.get("reglas", [])
        self.estrategia = estrategia
        self.trazador = TrazadorExplicacion()

    def _ordenar_conflictos(self, reglas_candidatas):
        """Aplica la estrategia de resolución de conflictos seleccionada."""
        if self.estrategia == "prioridad":
            return sorted(
                reglas_candidatas,
                key=lambda r: (r.get("prioridad", 0), len(r["si"])),
                reverse=True,
            )
        if self.estrategia == "especificidad":
            return sorted(
                reglas_candidatas,
                key=lambda r: (len(r["si"]), r.get("prioridad", 0)),
                reverse=True,
            )
        raise ValueError(f"Estrategia no soportada: {self.estrategia}. Usa 'prioridad' o 'especificidad'.")

    def _es_incompatible_con_memoria(self, nuevo_hecho, hechos_positivos):
        for par in self.incompatibles:
            if len(par) == 2:
                a, b = par
                if nuevo_hecho == a and b in hechos_positivos:
                    return (a, b)
                if nuevo_hecho == b and a in hechos_positivos:
                    return (b, a)
        return None

    def _consultar_usuario(self, hecho, memoria_si, memoria_no, proveedor_respuestas=None, cadena_reglas=None, objetivo=None):
        if hecho in memoria_si:
            return True
        if hecho in memoria_no:
            return False

        if proveedor_respuestas is not None:
            valor = bool(proveedor_respuestas.get(hecho, False))
            if valor and self._es_incompatible_con_memoria(hecho, memoria_si):
                valor = False
            if valor:
                memoria_si.add(hecho)
            else:
                memoria_no.add(hecho)
            return valor

        texto_pregunta = self.preguntas.get(hecho, f"¿Se cumple '{hecho}'?")
        while True:
            resp = input(f"{texto_pregunta} [s/n/?]: ").strip().lower()
            if resp in ("?", "por que", "por qué", "¿por qué me lo preguntas?", "por que me lo preguntas"):
                print(self.trazador.explicar_por_que_pregunta(hecho, objetivo, cadena_reglas or []))
                continue
            if resp in ("s", "si", "sí", "y", "yes"):
                conflicto = self._es_incompatible_con_memoria(hecho, memoria_si)
                if conflicto:
                    print(f"  [Aviso] '{conflicto[0]}' es incompatible con '{conflicto[1]}' (ya confirmado). Se ignora.")
                    memoria_no.add(hecho)
                    return False
                memoria_si.add(hecho)
                return True
            if resp in ("n", "no"):
                memoria_no.add(hecho)
                return False
            print("  Por favor, responde 's' (sí), 'n' (no) o '?' para saber por qué lo pregunto.")

    def encadenamiento_adelante(self, proveedor_respuestas=None):
        """Encadenamiento hacia delante (guiado por datos)."""
        self.trazador = TrazadorExplicacion()
        memoria_si = set()
        memoria_no = set()

        if proveedor_respuestas is not None:
            for hecho, val in proveedor_respuestas.items():
                if bool(val):
                    conflicto = self._es_incompatible_con_memoria(hecho, memoria_si)
                    if conflicto:
                        raise ValueError(f"Hechos iniciales incompatibles: {conflicto}")
                    memoria_si.add(hecho)
                else:
                    memoria_no.add(hecho)
        else:
            for hecho in self.preguntas:
                self._consultar_usuario(hecho, memoria_si, memoria_no, proveedor_respuestas=None)

        hechos_iniciales = set(memoria_si)
        reglas_usadas = set()

        while True:
            candidatas = [
                r for r in self.reglas
                if r["id"] not in reglas_usadas
                and all(p in memoria_si for p in r["si"])
            ]
            if not candidatas:
                break

            elegida = self._ordenar_conflictos(candidatas)[0]
            reglas_usadas.add(elegida["id"])
            for r_anulada in elegida.get("anula", []):
                reglas_usadas.add(r_anulada)

            conclusion = elegida["entonces"]
            if conclusion not in memoria_si:
                memoria_si.add(conclusion)
            self.trazador.registrar_disparo(elegida, self.estrategia)

        conclusiones = memoria_si - hechos_iniciales
        return {
            "hechos_iniciales": hechos_iniciales,
            "hechos_finales": memoria_si,
            "conclusiones": conclusiones,
            "trazador": self.trazador,
        }

    def encadenamiento_atras(self, objetivos=None, proveedor_respuestas=None):
        """Encadenamiento hacia atrás (guiado por objetivos): solo pregunta lo necesario."""
        self.trazador = TrazadorExplicacion()
        memoria_si = set()
        memoria_no = set()
        reglas_usadas = set()

        if not objetivos:
            todas_conclusiones = {r["entonces"] for r in self.reglas}
            todas_premisas = {p for r in self.reglas for p in r["si"]}
            objetivos = sorted(todas_conclusiones - todas_premisas)

        def demostrar(meta, visitados, cadena_reglas):
            if meta in memoria_si:
                return True
            if meta in memoria_no or meta in visitados:
                return False

            reglas_que_concluyen = [r for r in self.reglas if r["entonces"] == meta]
            if reglas_que_concluyen:
                for regla in self._ordenar_conflictos(reglas_que_concluyen):
                    nueva_cadena = cadena_reglas + [regla]
                    if all(demostrar(p, visitados | {meta}, nueva_cadena) for p in regla["si"]):
                        memoria_si.add(meta)
                        if regla["id"] not in reglas_usadas:
                            reglas_usadas.add(regla["id"])
                            self.trazador.registrar_disparo(regla, self.estrategia)
                        return True
                return False

            if meta in self.preguntas or proveedor_respuestas is not None:
                return self._consultar_usuario(
                    meta,
                    memoria_si,
                    memoria_no,
                    proveedor_respuestas=proveedor_respuestas,
                    cadena_reglas=cadena_reglas,
                    objetivo=meta,
                )
            return False

        objetivos_demostrados = set()
        for obj in objetivos:
            if demostrar(obj, set(), []):
                objetivos_demostrados.add(obj)

        hechos_iniciales = {h for h in memoria_si if h in self.preguntas}
        conclusiones = memoria_si - hechos_iniciales
        return {
            "hechos_iniciales": hechos_iniciales,
            "hechos_finales": memoria_si,
            "conclusiones": conclusiones,
            "objetivos_demostrados": objetivos_demostrados,
            "trazador": self.trazador,
        }