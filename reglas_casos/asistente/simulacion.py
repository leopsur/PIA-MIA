"""Simulación de ruta ciclista y comparación de métricas entre controlador difuso y clásico."""

import numpy as np
from asistente.difuso import ControladorDifusoMotor, ControladorEscalonadoClasico


def ejecutar_simulacion(duracion_s=120, dt=1.0):
    t = np.arange(0, duracion_s, dt)
    n = len(t)

    pendiente = np.zeros(n)
    cadencia = np.zeros(n)

    for i, sec in enumerate(t):
        if sec < 25:
            pendiente[i] = 0.5 * np.sin(sec / 5.0)
            cadencia[i] = 65 + 10 * np.sin(sec / 4.0)
        elif sec < 55:
            pendiente[i] = 5.0 + 1.0 * np.sin(sec / 6.0)
            cadencia[i] = 72 + 8 * np.cos(sec / 5.0)
        elif sec < 80:
            pendiente[i] = 11.0 + 1.5 * np.sin(sec / 4.0)
            cadencia[i] = 55 + 12 * np.sin(sec / 3.0)
        elif sec < 100:
            pendiente[i] = -5.0 if sec < 90 else 0.0
            cadencia[i] = 85 if sec < 90 else 95
        else:
            pendiente[i] = 1.0
            cadencia[i] = 0.0  # El ciclista deja de pedalear

    difuso = ControladorDifusoMotor()
    clasico = ControladorEscalonadoClasico()

    vel_dif = np.zeros(n)
    vel_cla = np.zeros(n)
    pot_dif = np.zeros(n)
    pot_cla = np.zeros(n)

    v_d = 14.0
    v_c = 14.0
    masa_total = 95.0  # kg (ciclista + bicicleta eléctrica)

    for i in range(n):
        vel_dif[i] = v_d
        vel_cla[i] = v_c

        p_d = difuso.calcular(cadencia[i], pendiente[i], v_d)
        p_c = clasico.calcular(cadencia[i], pendiente[i], v_c)
        pot_dif[i] = p_d
        pot_cla[i] = p_c

        p_humana = 1.4 * cadencia[i] if cadencia[i] > 0 else 0.0
        f_grav = masa_total * 9.81 * (pendiente[i] / 100.0)

        v_d_ms = max(v_d / 3.6, 1.0)
        a_d = ((p_humana + p_d) / v_d_ms - f_grav - 0.35 * v_d_ms**2) / masa_total
        v_d = float(np.clip((v_d_ms + a_d * dt) * 3.6, 0.0, 32.0))

        v_c_ms = max(v_c / 3.6, 1.0)
        a_c = ((p_humana + p_c) / v_c_ms - f_grav - 0.35 * v_c_ms**2) / masa_total
        v_c = float(np.clip((v_c_ms + a_c * dt) * 3.6, 0.0, 32.0))

    metricas = {
        "difuso": {
            "potencia_media_w": round(float(np.mean(pot_dif)), 2),
            "potencia_max_w": round(float(np.max(pot_dif)), 2),
            "energia_wh": round(float(np.sum(pot_dif) * dt / 3600.0), 3),
            "brusquedad_media_w_s": round(float(np.mean(np.abs(np.diff(pot_dif))) / dt), 2),
            "salto_maximo_w": round(float(np.max(np.abs(np.diff(pot_dif)))), 2),
            "velocidad_media_kmh": round(float(np.mean(vel_dif)), 2),
        },
        "clasico": {
            "potencia_media_w": round(float(np.mean(pot_cla)), 2),
            "potencia_max_w": round(float(np.max(pot_cla)), 2),
            "energia_wh": round(float(np.sum(pot_cla) * dt / 3600.0), 3),
            "brusquedad_media_w_s": round(float(np.mean(np.abs(np.diff(pot_cla))) / dt), 2),
            "salto_maximo_w": round(float(np.max(np.abs(np.diff(pot_cla)))), 2),
            "velocidad_media_kmh": round(float(np.mean(vel_cla)), 2),
        },
    }

    return {
        "t": t,
        "pendiente": pendiente,
        "cadencia": cadencia,
        "vel_dif": vel_dif,
        "vel_cla": vel_cla,
        "pot_dif": pot_dif,
        "pot_cla": pot_cla,
        "metricas": metricas,
        "controlador_difuso": difuso,
    }