
angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo_optimizado():
    """Trunca la parte decimal de cada ángulo."""
    return [
        int(angulo)
        for angulo in angulos_eje_robot
    ]
