"""Controlador difuso Mamdani para potencia de asistencia del motor (Reglamento UE 168/2013)."""

import numpy as np


def trimf(x, params):
    a, b, c = params
    y = np.zeros_like(x, dtype=float)
    if b > a:
        idx = (x >= a) & (x < b)
        y[idx] = (x[idx] - a) / (b - a)
    if c > b:
        idx = (x > b) & (x <= c)
        y[idx] = (c - x[idx]) / (c - b)
    y[np.isclose(x, b)] = 1.0
    return np.clip(y, 0.0, 1.0)


def trapmf(x, params):
    a, b, c, d = params
    y = np.zeros_like(x, dtype=float)
    if b > a:
        idx = (x >= a) & (x < b)
        y[idx] = (x[idx] - a) / (b - a)
    y[(x >= b) & (x <= c)] = 1.0
    if d > c:
        idx = (x > c) & (x <= d)
        y[idx] = (d - x[idx]) / (d - c)
    return np.clip(y, 0.0, 1.0)


def _centroide(x, mu):
    area = float(np.sum((mu[:-1] + mu[1:]) * np.diff(x) * 0.5))
    if area == 0.0:
        return 0.0
    momento = float(np.sum((x[:-1] * mu[:-1] + x[1:] * mu[1:]) * np.diff(x) * 0.5))
    return momento / area


class ControladorDifusoMotor:
    """Controlador difuso de asistencia (0-250 W) según cadencia (0-120 rpm) y pendiente (-10% a +15%)."""

    def __init__(self):
        self.u_cadencia = np.linspace(0, 120, 601)
        self.u_pendiente = np.linspace(-10, 15, 501)
        self.u_asistencia = np.linspace(0, 250, 501)

        self.mf_cadencia = {
            "baja": trapmf(self.u_cadencia, [0, 0, 35, 55]),
            "media": trimf(self.u_cadencia, [45, 70, 95]),
            "alta": trapmf(self.u_cadencia, [85, 105, 120, 120]),
        }

        self.mf_pendiente = {
            "bajada": trapmf(self.u_pendiente, [-10, -10, -4, -1]),
            "llano": trimf(self.u_pendiente, [-2.5, 0, 3]),
            "subida": trimf(self.u_pendiente, [1.5, 5.5, 9.5]),
            "subida_fuerte": trapmf(self.u_pendiente, [8, 11, 15, 15]),
        }

        self.mf_asistencia = {
            "nula": trimf(self.u_asistencia, [0, 0, 30]),
            "suave": trimf(self.u_asistencia, [20, 75, 130]),
            "media": trimf(self.u_asistencia, [110, 165, 215]),
            "maxima": trapmf(self.u_asistencia, [195, 230, 250, 250]),
        }

        self.reglas = [
            ("baja", "bajada", "nula"),
            ("media", "bajada", "nula"),
            ("alta", "bajada", "nula"),
            ("baja", "llano", "suave"),
            ("media", "llano", "suave"),
            ("alta", "llano", "media"),
            ("baja", "subida", "media"),
            ("media", "subida", "media"),
            ("alta", "subida", "maxima"),
            ("baja", "subida_fuerte", "maxima"),
            ("media", "subida_fuerte", "maxima"),
            ("alta", "subida_fuerte", "maxima"),
        ]

    def calcular(self, cadencia_rpm, pendiente_pct, velocidad_kmh=15.0):
        # Reglamento (UE) 168/2013 art. 2.2.h: corte si el ciclista deja de pedalear
        if cadencia_rpm <= 0:
            return 0.0

        cad = float(np.clip(cadencia_rpm, 0.0, 120.0))
        pend = float(np.clip(pendiente_pct, -10.0, 15.0))

        mu_c = {k: float(np.interp(cad, self.u_cadencia, v)) for k, v in self.mf_cadencia.items()}
        mu_p = {k: float(np.interp(pend, self.u_pendiente, v)) for k, v in self.mf_pendiente.items()}

        agregado = np.zeros_like(self.u_asistencia)
        for et_c, et_p, et_s in self.reglas:
            w = min(mu_c[et_c], mu_p[et_p])
            if w > 0:
                agregado = np.maximum(agregado, np.minimum(w, self.mf_asistencia[et_s]))

        potencia_base = _centroide(self.u_asistencia, agregado)

        # Reglamento (UE) 168/2013 art. 2.2.h: corte progresivo antes de 25 km/h y tope 250 W
        if velocidad_kmh >= 25.0:
            factor_vel = 0.0
        elif velocidad_kmh > 22.0:
            factor_vel = (25.0 - velocidad_kmh) / (25.0 - 22.0)
        else:
            factor_vel = 1.0

        return float(np.clip(potencia_base * factor_vel, 0.0, 250.0))


class ControladorEscalonadoClasico:
    """Controlador de comparación basado en umbrales rígidos (sin lógica difusa)."""

    def calcular(self, cadencia_rpm, pendiente_pct, velocidad_kmh=15.0):
        if cadencia_rpm <= 0 or velocidad_kmh >= 25.0:
            return 0.0

        if pendiente_pct < -1.0:
            pot = 0.0
        elif pendiente_pct < 2.0:
            pot = 80.0 if cadencia_rpm < 85 else 160.0
        elif pendiente_pct < 8.0:
            pot = 165.0 if cadencia_rpm < 85 else 240.0
        else:
            pot = 240.0

        if velocidad_kmh > 22.0:
            pot *= (25.0 - velocidad_kmh) / 3.0
        return float(np.clip(pot, 0.0, 250.0))