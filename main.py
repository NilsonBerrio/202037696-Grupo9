
# Sistema integrado de automatización industrial
# Lenguajes Interpretados - Tarea 5
# Grupo 9

from importlib import import_module
from time import process_time

from Tarea_3.diccionario_datos import mppt_phocos
from Tarea_4.codigo_original import procesar_coordenadas_servo
from Tarea_4.codigo_optimizado import (
    procesar_coordenadas_servo_optimizado,
)


def main():
    """Ejecuta los módulos del sistema integrado."""

    print("SISTEMA INTEGRADO DE AUTOMATIZACIÓN INDUSTRIAL")

    print("\nMÓDULO 1: CONTROL DEL BANCO DE BATERÍAS")
    import_module("Tarea_2.control")

    print("\nMÓDULO 2: DICCIONARIO MPPT PHOCOS")

    for direccion, datos in mppt_phocos.items():
        print("Registro:", direccion)
        print("Componente:", datos["hardware_source"])
        print("Límite seguro:", datos["max_safe_value"])
        print("Estado:", datos["system_flag"])

    print("\nMÓDULO 3: OPTIMIZACIÓN DEL SERVOMOTOR")

    inicio = process_time()
    resultado_original = procesar_coordenadas_servo()
    tiempo_original = process_time() - inicio

    inicio = process_time()
    resultado_optimizado = (
        procesar_coordenadas_servo_optimizado()
    )
    tiempo_optimizado = process_time() - inicio

    print("Cantidad de datos:", len(resultado_optimizado))
    print("Tiempo original:", tiempo_original, "s")
    print("Tiempo optimizado:", tiempo_optimizado, "s")
    print(
        "Resultados iguales:",
        resultado_original == resultado_optimizado,
    )

    if tiempo_original > 0:
        mejora = (
            (tiempo_original - tiempo_optimizado)
            / tiempo_original
        ) * 100

        print("Reducción del tiempo CPU:", round(mejora, 2), "%")

    print("\nFIN DEL PROCESO")


if __name__ == "__main__":
    main()
