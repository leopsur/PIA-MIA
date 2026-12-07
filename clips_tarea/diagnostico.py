import clips

informe = []

def registrar(equipo, texto):
    informe.append((str(equipo), texto))

def insertar_equipos(env, equipos):
    plantilla = env.find_template("equipo")
    for datos in equipos:
        plantilla.assert_fact(**{k: clips.Symbol(v) for k, v in datos.items()})

def explicar_como(env):
    # 1. Guardamos los hechos iniciales de cada equipo para consultar sus síntomas
    equipos = {}
    # 2. Guardamos todos los diagnósticos deducidos para cada equipo (en orden)
    deducciones = {}

    for f in env.facts():
        if f.template.name == "equipo":
            equipos[str(f["id"])] = f
        elif f.template.name == "diagnostico":
            eq = str(f["equipo"])
            deducciones.setdefault(eq, []).append((str(f["regla"]), str(f["problema"])))

    # 3. Reconstruimos la explicación equipo por equipo
    print("\n=== EXPLICACIÓN DEL DIAGNÓSTICO (CÓMO) ===")
    for eq_id, eq_fact in equipos.items():
        sintomas = [
            f"{campo}={eq_fact[campo]}"
            for campo in ["navega", "ping_externo", "ping_gateway", "ip", "led"]
            if str(eq_fact[campo]) != "desconocido"
        ]
        
        print(f"\nEquipo {eq_id}:")
        print(f"  1. Síntomas conocidos : {', '.join(sintomas)}")
        
        if eq_id not in deducciones:
            print("  2. Razonamiento       : Ninguna regla se activó (equipo operativo).")
        else:
            pasos = [f"regla '{regla}' -> deduce '{prob}'" for regla, prob in deducciones[eq_id]]
            print(f"  2. Razonamiento       : {'  ==>  '.join(pasos)}")

equipos_aula = [
    {"id": "pc01", "navega": "no", "ping_externo": "ok"},
    {"id": "pc02", "navega": "no", "ping_externo": "falla", "ping_gateway": "ok", "ip": "si", "led": "encendido"},
    {"id": "pc03", "navega": "no", "ping_externo": "falla", "ping_gateway": "ok", "ip": "si", "led": "encendido"},
    {"id": "pc04", "navega": "no", "ping_externo": "falla", "ping_gateway": "falla", "ip": "no", "led": "apagado"},
    {"id": "pc05", "navega": "no", "ping_externo": "falla", "ping_gateway": "falla", "ip": "no", "led": "encendido"},
    {"id": "pc06", "navega": "si", "ping_externo": "ok", "ping_gateway": "ok", "ip": "si", "led": "encendido"},
]

env = clips.Environment()
env.define_function(registrar)  # Siempre ANTES de load()
env.load("red.clp")
env.reset()
insertar_equipos(env, equipos_aula)
env.run()

print("INFORME:", informe)
explicar_como(env)