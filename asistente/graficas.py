"""Generación de gráficas de funciones de pertenencia y simulación comparada."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def generar_graficas(resultados_sim, ruta_salida="simulacion_comparada.png"):
    ctrl = resultados_sim["controlador_difuso"]
    t = resultados_sim["t"]

    fig, axes = plt.subplots(3, 2, figsize=(13, 11))

    for et, vals in ctrl.mf_cadencia.items():
        axes[0, 0].plot(ctrl.u_cadencia, vals, label=et, linewidth=2)
    axes[0, 0].set_title("Conjuntos Difusos: Cadencia (rpm)")
    axes[0, 0].set_xlabel("Cadencia (rpm)")
    axes[0, 0].set_ylabel("Pertenencia")
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    for et, vals in ctrl.mf_pendiente.items():
        axes[0, 1].plot(ctrl.u_pendiente, vals, label=et, linewidth=2)
    axes[0, 1].set_title("Conjuntos Difusos: Pendiente (%)")
    axes[0, 1].set_xlabel("Pendiente (%)")
    axes[0, 1].set_ylabel("Pertenencia")
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)

    for et, vals in ctrl.mf_asistencia.items():
        axes[1, 0].plot(ctrl.u_asistencia, vals, label=et, linewidth=2)
    axes[1, 0].set_title("Conjuntos Difusos: Asistencia Motor (W)")
    axes[1, 0].set_xlabel("Potencia (W)")
    axes[1, 0].set_ylabel("Pertenencia")
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)

    ax_p = axes[1, 1]
    ax_c = ax_p.twinx()
    l1 = ax_p.plot(t, resultados_sim["pendiente"], color="#d9534f", label="Pendiente (%)", linewidth=1.8)
    l2 = ax_c.plot(t, resultados_sim["cadencia"], color="#5bc0de", linestyle="--", label="Cadencia (rpm)", linewidth=1.5)
    ax_p.set_title("Perfil de Ruta Simulada")
    ax_p.set_xlabel("Tiempo (s)")
    ax_p.set_ylabel("Pendiente (%)", color="#d9534f")
    ax_c.set_ylabel("Cadencia (rpm)", color="#5bc0de")
    lines = l1 + l2
    ax_p.legend(lines, [l.get_label() for l in lines], loc="upper right")
    ax_p.grid(True, alpha=0.3)

    axes[2, 0].plot(t, resultados_sim["pot_dif"], label="Controlador Difuso (suave)", color="#2e7d32", linewidth=2.2)
    axes[2, 0].plot(t, resultados_sim["pot_cla"], label="Controlador Clásico (umbrales)", color="#ef6c00", linestyle="--", linewidth=1.6)
    axes[2, 0].axhline(250, color="black", linestyle=":", label="Límite UE 250 W")
    axes[2, 0].set_title("Comparación de Potencia de Asistencia (W)")
    axes[2, 0].set_xlabel("Tiempo (s)")
    axes[2, 0].set_ylabel("Potencia (W)")
    axes[2, 0].set_ylim(-10, 270)
    axes[2, 0].legend()
    axes[2, 0].grid(True, alpha=0.3)

    axes[2, 1].plot(t, resultados_sim["vel_dif"], label="Velocidad (Difuso)", color="#1565c0", linewidth=2)
    axes[2, 1].plot(t, resultados_sim["vel_cla"], label="Velocidad (Clásico)", color="#8e24aa", linestyle="--", linewidth=1.6)
    axes[2, 1].axhline(25.0, color="red", linestyle=":", label="Corte legal 25 km/h")
    axes[2, 1].set_title("Evolución de Velocidad y Corte Reglamento (UE) 168/2013")
    axes[2, 1].set_xlabel("Tiempo (s)")
    axes[2, 1].set_ylabel("Velocidad (km/h)")
    axes[2, 1].legend()
    axes[2, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=140)
    plt.close(fig)
    return ruta_salida