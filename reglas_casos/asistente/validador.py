"""Validador de la base de conocimiento: reglas muertas, ciclos, premisas huérfanas e incompatibles."""


def validar_base(base_conocimiento):
    preguntas = base_conocimiento.get("preguntas", {})
    incompatibles = base_conocimiento.get("incompatibles", [])
    reglas = base_conocimiento.get("reglas", [])

    errores = []
    advertencias = []

    conclusiones = {r["entonces"] for r in reglas}
    ids_vistos = set()

    # 1. IDs duplicados y premisas sin pregunta ni regla que las concluya
    for r in reglas:
        rid = r.get("id", "<sin_id>")
        if rid in ids_vistos:
            errores.append(f"ID de regla duplicado: '{rid}'.")
        ids_vistos.add(rid)

        for premisa in r.get("si", []):
            if premisa not in preguntas and premisa not in conclusiones:
                errores.append(
                    f"Regla '{rid}': la premisa '{premisa}' no tiene pregunta en 'preguntas' "
                    "ni la concluye ninguna regla."
                )

    # 2. Detección de ciclos en el grafo de dependencias (DFS)
    grafo = {}
    for r in reglas:
        for premisa in r.get("si", []):
            grafo.setdefault(premisa, set()).add(r["entonces"])

    estado_nodo = {}

    def dfs_ciclo(nodo, camino):
        estado_nodo[nodo] = 1
        for vecino in grafo.get(nodo, []):
            if estado_nodo.get(vecino, 0) == 1:
                idx = camino.index(vecino)
                ciclo = " -> ".join(camino[idx:] + [vecino])
                errores.append(f"Ciclo detectado en las reglas: {ciclo}.")
            elif estado_nodo.get(vecino, 0) == 0:
                dfs_ciclo(vecino, camino + [vecino])
        estado_nodo[nodo] = 2

    for nodo in list(grafo.keys()):
        if estado_nodo.get(nodo, 0) == 0:
            dfs_ciclo(nodo, [nodo])

    # 3. Revisión de hechos incompatibles
    vocabulario = set(preguntas.keys()) | conclusiones | {p for r in reglas for p in r.get("si", [])}
    pares_incompatibles = []
    for par in incompatibles:
        if len(par) != 2:
            errores.append(f"Entrada mal formada en 'incompatibles': {par}.")
            continue
        a, b = par
        pares_incompatibles.append((a, b))
        if a not in vocabulario or b not in vocabulario:
            advertencias.append(f"Par incompatible [{a}, {b}] contiene un hecho no usado en preguntas ni reglas.")

    # 4. Reglas muertas (exigen hechos incompatibles o premisas inalcanzables)
    alcanzables = set(preguntas.keys())
    cambio = True
    while cambio:
        cambio = False
        for r in reglas:
            if all(p in alcanzables for p in r.get("si", [])):
                if r["entonces"] not in alcanzables:
                    alcanzables.add(r["entonces"])
                    cambio = True

    for r in reglas:
        rid = r.get("id", "<sin_id>")
        premisas = set(r.get("si", []))
        for a, b in pares_incompatibles:
            if a in premisas and b in premisas:
                errores.append(
                    f"Regla muerta '{rid}': exige simultáneamente '{a}' y '{b}', que son incompatibles."
                )
        if not all(p in alcanzables for p in premisas):
            errores.append(
                f"Regla muerta '{rid}': nunca podrá dispararse desde las preguntas observables."
            )

    return {
        "valida": len(errores) == 0,
        "errores": errores,
        "advertencias": advertencias,
        "num_preguntas": len(preguntas),
        "num_reglas": len(reglas),
        "num_incompatibles": len(incompatibles),
    }