"""Módulo de explicación: responde '¿por qué me lo preguntas?' y '¿cómo lo has concluido?'."""


class TrazadorExplicacion:
    def __init__(self):
        self.pasos = []

    def registrar_disparo(self, regla, estrategia):
        self.pasos.append({
            "regla_id": regla["id"],
            "si": list(regla["si"]),
            "entonces": regla["entonces"],
            "estrategia": estrategia,
        })

    def explicar_por_que_pregunta(self, hecho_preguntado, objetivo_actual, cadena_reglas):
        """Explica al usuario por qué se le hace una pregunta durante el diagnóstico."""
        lineas = [f"\n[Explicación - ¿Por qué te pregunto por '{hecho_preguntado}'?]"]
        if cadena_reglas:
            regla_inmediata = cadena_reglas[-1]
            lineas.append(
                f"  -> Estoy evaluando la regla '{regla_inmediata['id']}': "
                f"SI {' Y '.join(regla_inmediata['si'])} ENTONCES {regla_inmediata['entonces']}."
            )
            if len(cadena_reglas) > 1:
                ruta = " -> ".join(f"{r['id']} ({r['entonces']})" for r in reversed(cadena_reglas))
                lineas.append(f"  -> Esto forma parte de la cadena para comprobar: {ruta}.")
        elif objetivo_actual:
            lineas.append(f"  -> Necesito saber este dato para verificar el objetivo '{objetivo_actual}'.")
        else:
            lineas.append("  -> Es un hecho observable inicial necesario para activar las reglas de diagnóstico.")
        return "\n".join(lineas)

    def explicar_como_concluido(self, hechos_iniciales, conclusiones):
        """Explica cómo se llegó a las conclusiones nombrando cada regla utilizada."""
        if not self.pasos:
            return (
                "\n[Explicación - ¿Cómo lo he concluido?]\n"
                "  No se ha disparado ninguna regla con los hechos proporcionados, "
                "por lo que no se ha alcanzado ninguna conclusión."
            )

        lineas = ["\n[Explicación - ¿Cómo lo he concluido?]"]
        if hechos_iniciales:
            lineas.append(f"  Hechos iniciales confirmados: {', '.join(sorted(hechos_iniciales))}")
        lineas.append("  Cadena de inferencia aplicada:")
        for i, paso in enumerate(self.pasos, start=1):
            premisas_txt = " Y ".join(paso["si"])
            lineas.append(
                f"    {i}. Regla '{paso['regla_id']}' (estrategia: {paso['estrategia']}): "
                f"como se cumple [{premisas_txt}], concluyo -> '{paso['entonces']}'."
            )
        if conclusiones:
            lineas.append(f"  Conclusiones finales alcanzadas: {', '.join(sorted(conclusiones))}")
        return "\n".join(lineas)