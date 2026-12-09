"""Utilidades comunes para cargar archivos YAML de conocimiento."""


def cargar_yaml(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        texto = f.read()
    try:
        import yaml
        return yaml.safe_load(texto)
    except ImportError:
        return _parsear_yaml_basico(texto)


def _parsear_valor(val):
    val = val.strip()
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        return val[1:-1]
    if val == "{}":
        return {}
    if val.lower() in ("si", "sí", "true", "yes"):
        return True
    if val.lower() in ("no", "false"):
        return False
    if val.startswith("[") and val.endswith("]"):
        contenido = val[1:-1].strip()
        if not contenido:
            return []
        return [_parsear_valor(x) for x in contenido.split(",")]
    if val.isdigit():
        return int(val)
    return val


def _parsear_yaml_basico(texto):
    """Parser de respaldo si PyYAML no está instalado."""
    data = {}
    seccion = None
    item_actual = None
    subseccion = None

    for raw in texto.splitlines():
        linea_sin_comentario = raw.split("#", 1)[0].rstrip()
        if not linea_sin_comentario.strip():
            continue
        indent = len(linea_sin_comentario) - len(linea_sin_comentario.lstrip(" "))
        linea = linea_sin_comentario.strip()

        if indent == 0 and linea.endswith(":"):
            seccion = linea[:-1]
            data[seccion] = {} if seccion == "preguntas" else []
            item_actual = None
            subseccion = None
            continue

        if seccion == "preguntas":
            k, v = linea.split(":", 1)
            data["preguntas"][k.strip()] = _parsear_valor(v)
        elif seccion == "incompatibles" and linea.startswith("-"):
            data["incompatibles"].append(_parsear_valor(linea[1:].strip()))
        elif seccion in ("reglas", "casos"):
            if linea.startswith("- "):
                item_actual = {}
                data[seccion].append(item_actual)
                subseccion = None
                resto = linea[2:].strip()
                if ":" in resto:
                    k, v = resto.split(":", 1)
                    item_actual[k.strip()] = _parsear_valor(v)
            elif item_actual is not None:
                if linea.endswith(":") and indent == 4:
                    subseccion = linea[:-1].strip()
                    item_actual[subseccion] = {}
                elif indent >= 6 and subseccion is not None and ":" in linea:
                    k, v = linea.split(":", 1)
                    item_actual[subseccion][k.strip()] = _parsear_valor(v)
                elif ":" in linea:
                    subseccion = None
                    k, v = linea.split(":", 1)
                    item_actual[k.strip()] = _parsear_valor(v)
    return data