#!/usr/bin/env python3
"""Puerta de entrada única del sistema: diagnosticar, simular, validar y probar."""

import argparse
import sys
from asistente import cargar_yaml
from asistente.motor import MotorInferencia
from asistente.validador import validar_base
from asistente.simulacion import ejecutar_simulacion
from asistente.graficas import generar_graficas


def cmd_diagnosticar(args):
    kb = cargar_yaml(args.reglas)
    motor = MotorInferencia(kb, estrategia=args.estrategia)

    print(f"=== DIAGNÓSTICO (modo={args.modo}, estrategia={args.estrategia}) ===")
    print("Escribe 's' (sí), 'n' (no), o '?' para preguntar '¿por qué me lo preguntas?'.\n")

    if args.modo == "adelante":
        res = motor.encadenamiento_adelante()
    else:
        objetivos = [args.objetivo] if args.objetivo else None
        res = motor.encadenamiento_atras(objetivos=objetivos)

    print("\n=== RESULTADO DEL DIAGNÓSTICO ===")
    if res["conclusiones"]:
        for c in sorted(res["conclusiones"]):
            print(f"  -> {c}")
    else:
        print("  No se ha detectado ninguna avería ni acción necesaria.")

    resp = input("\n¿Quieres ver la explicación ('¿cómo lo has concluido?')? [s/n]: ").strip().lower()
    if resp in ("s", "si", "sí", "como", "cómo", "¿cómo lo has concluido?"):
        print(res["trazador"].explicar_como_concluido(res["hechos_iniciales"], res["conclusiones"]))


def cmd_validar(args):
    kb = cargar_yaml(args.reglas)
    informe = validar_base(kb)
    print(f"=== VALIDACIÓN DE {args.reglas} ===")
    print(f"Preguntas: {informe['num_preguntas']} | Reglas: {informe['num_reglas']} | Incompatibles: {informe['num_incompatibles']}")
    if informe["advertencias"]:
        print("\nAdvertencias:")
        for adv in informe["advertencias"]:
            print(f"  [AVISO] {adv}")
    if informe["errores"]:
        print("\nErrores encontrados:")
        for err in informe["errores"]:
            print(f"  [ERROR] {err}")
        sys.exit(1)
    print("\n[OK] La base de conocimiento es válida: sin reglas muertas, ciclos ni errores.")


def cmd_probar(args):
    kb = cargar_yaml(args.reglas)
    datos_casos = cargar_yaml(args.casos)
    casos = datos_casos.get("casos", [])
    motor = MotorInferencia(kb, estrategia=args.estrategia)

    print(f"=== EJECUTANDO {len(casos)} CASOS DE PRUEBA (estrategia={args.estrategia}) ===\n")
    fallos = 0

    for caso in casos:
        cid = caso["id"]
        desc = caso.get("descripcion", "")
        respuestas = caso.get("respuestas", {}) or {}
        espera = set(caso.get("espera", []) or [])
        no_espera = set(caso.get("no_espera", []) or [])

        res = motor.encadenamiento_adelante(proveedor_respuestas=respuestas)
        obtenidas = res["conclusiones"]

        faltan = espera - obtenidas
        sobran = no_espera & obtenidas

        if not faltan and not sobran:
            print(f"[PASS] {cid}: {desc}")
        else:
            fallos += 1
            print(f"[FAIL] {cid}: {desc}")
            if faltan:
                print(f"       Faltan conclusiones esperadas : {sorted(faltan)}")
            if sobran:
                print(f"       Salieron conclusiones prohibidas: {sorted(sobran)}")

    print(f"\nResumen: {len(casos) - fallos}/{len(casos)} casos superados.")
    if fallos > 0:
        sys.exit(1)


def cmd_simular(args):
    print("=== SIMULACIÓN COMPARADA: CONTROL DIFUSO VS CONTROL CLÁSICO ===")
    res = ejecutar_simulacion(duracion_s=args.duracion)
    ruta_img = generar_graficas(res, ruta_salida=args.salida)

    m_dif = res["metricas"]["difuso"]
    m_cla = res["metricas"]["clasico"]

    print(f"\n{'Métrica':<30} | {'Control Difuso':>15} | {'Control Clásico':>15}")
    print("-" * 66)
    print(f"{'Potencia media (W)':<30} | {m_dif['potencia_media_w']:>15.2f} | {m_cla['potencia_media_w']:>15.2f}")
    print(f"{'Potencia máxima (W)':<30} | {m_dif['potencia_max_w']:>15.2f} | {m_cla['potencia_max_w']:>15.2f}")
    print(f"{'Energía consumida (Wh)':<30} | {m_dif['energia_wh']:>15.3f} | {m_cla['energia_wh']:>15.3f}")
    print(f"{'Brusquedad media (W/s)':<30} | {m_dif['brusquedad_media_w_s']:>15.2f} | {m_cla['brusquedad_media_w_s']:>15.2f}")
    print(f"{'Salto máximo en 1s (W)':<30} | {m_dif['salto_maximo_w']:>15.2f} | {m_cla['salto_maximo_w']:>15.2f}")
    print(f"{'Velocidad media (km/h)':<30} | {m_dif['velocidad_media_kmh']:>15.2f} | {m_cla['velocidad_media_kmh']:>15.2f}")
    print(f"\nGráficas guardadas en: {ruta_img}")


def main():
    parser = argparse.ArgumentParser(description="Sistema Experto y Control Difuso - Bicicleta Eléctrica")
    subparsers = parser.add_subparsers(dest="comando", required=True)

    p_diag = subparsers.add_parser("diagnosticar", help="Inicia un diagnóstico interactivo")
    p_diag.add_argument("--reglas", default="conocimiento/reglas.yaml")
    p_diag.add_argument("--modo", choices=["adelante", "atras"], default="atras")
    p_diag.add_argument("--estrategia", choices=["prioridad", "especificidad"], default="prioridad")
    p_diag.add_argument("--objetivo", default=None)
    p_diag.set_defaults(func=cmd_diagnosticar)

    p_sim = subparsers.add_parser("simular", help="Ejecuta la simulación difusa y la compara con control clásico")
    p_sim.add_argument("--duracion", type=int, default=120)
    p_sim.add_argument("--salida", default="simulacion_comparada.png")
    p_sim.set_defaults(func=cmd_simular)

    p_val = subparsers.add_parser("validar", help="Valida reglas muertas, ciclos e incompatibilidades")
    p_val.add_argument("--reglas", default="conocimiento/reglas.yaml")
    p_val.set_defaults(func=cmd_validar)

    p_prob = subparsers.add_parser("probar", help="Pasa todos los casos de prueba de casos.yaml")
    p_prob.add_argument("--reglas", default="conocimiento/reglas.yaml")
    p_prob.add_argument("--casos", default="conocimiento/casos.yaml")
    p_prob.add_argument("--estrategia", choices=["prioridad", "especificidad"], default="prioridad")
    p_prob.set_defaults(func=cmd_probar)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()