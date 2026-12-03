import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# --- PARÁMETROS DEL AULA ---
VOLUMEN = 180          # m³ (60 m² x 3 m)
EMISION = 0.0003       # m³ de CO2 por persona y minuto
EXTERIOR = 420         # ppm en el aire exterior
RENOV_MAX = 8 / 60     # renovaciones por minuto al 100% de apertura
INFILTRACION = 0.5 / 60

def paso(co2, personas, apertura, volumen=VOLUMEN):
    generado = personas * EMISION / volumen * 1e6
    renovacion = INFILTRACION + RENOV_MAX * (apertura / 100)
    return co2 + generado - renovacion * (co2 - EXTERIOR)

def ocupacion(minuto):
    if minuto < 10:
        return 3 * minuto  # entrada progresiva
    if minuto < 55:
        return 30          # aula llena
    if minuto < 65:
        return 5           # descanso
    return 25              # segunda hora de clase

def simular(controlador, minutos=120, co2_inicial=450, volumen=VOLUMEN):
    co2 = co2_inicial
    historial = []
    for t in range(minutos):
        personas = ocupacion(t)
        a = controlador(co2, personas)
        historial.append((t, personas, co2, a))
        co2 = paso(co2, personas, a, volumen=volumen)
    return historial

# --- CONTROLADOR DIFUSO MAMDANI ---
def crear_controlador_difuso():
    co2 = ctrl.Antecedent(np.arange(400, 1401, 1), "co2")
    gente = ctrl.Antecedent(np.arange(0, 31, 1), "ocupacion")
    apertura = ctrl.Consequent(np.arange(0, 101, 1), "apertura")

    co2["bajo"] = fuzz.trapmf(co2.universe, [400, 400, 600, 750])
    co2["medio"] = fuzz.trimf(co2.universe, [600, 800, 1000])
    co2["alto"] = fuzz.trapmf(co2.universe, [850, 1000, 1400, 1400])

    gente["baja"] = fuzz.trapmf(gente.universe, [0, 0, 5, 12])
    gente["media"] = fuzz.trimf(gente.universe, [5, 15, 25])
    gente["alta"] = fuzz.trapmf(gente.universe, [18, 25, 30, 30])

    apertura["cerrada"] = fuzz.trimf(apertura.universe, [0, 0, 30])
    apertura["media"] = fuzz.trimf(apertura.universe, [10, 45, 80])
    apertura["abierta"] = fuzz.trimf(apertura.universe, [60, 100, 100])

    reglas = [
        ctrl.Rule(co2["alto"], apertura["abierta"]),
        ctrl.Rule(co2["medio"] & gente["alta"], apertura["abierta"]),
        ctrl.Rule(co2["medio"] & (gente["media"] | gente["baja"]), apertura["media"]),
        ctrl.Rule(co2["bajo"] & gente["alta"], apertura["media"]),
        ctrl.Rule(co2["bajo"] & (gente["baja"] | gente["media"]), apertura["cerrada"]),
    ]

    sim = ctrl.ControlSystemSimulation(ctrl.ControlSystem(reglas))

    def controlador(val_co2, val_personas):
        sim.input["co2"] = np.clip(val_co2, 400, 1400)
        sim.input["ocupacion"] = np.clip(val_personas, 0, 30)
        sim.compute()
        return float(sim.output["apertura"])

    return controlador