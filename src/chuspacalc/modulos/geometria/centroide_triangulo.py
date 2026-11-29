import math

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

Punto = tuple[int | float, int | float] | list[int | float]


def calcular_centroide_triangulo(
    p1: Punto, p2: Punto, p3: Punto
) -> tuple[float, float]:
    """

    Calcula las coordenadas del centroide de un triángulo.

    Args:
        p1: Tupla con las coordenadas (x, y) del primer vértice.
        p2: Tupla con las coordenadas (x, y) del segundo vértice.
        p3: Tupla con las coordenadas (x, y) del tercer vértice.

    Returns:
        Tupla (x, y) con las coordenadas del centroide.

    Raises:
        ErrorValidacion: Si un vértice no contiene dos coordenadas numéricas
            finitas o si el resultado excede el rango numérico.
    """

    puntos = (p1, p2, p3)

    for punto in puntos:
        if not isinstance(punto, (tuple, list)) or len(punto) != 2:
            raise ErrorValidacion("Cada vértice debe contener dos coordenadas.")

        for coordenada in punto:
            if isinstance(coordenada, bool) or not isinstance(coordenada, (int, float)):
                raise ErrorValidacion("Las coordenadas deben ser numéricas.")

            try:
                es_finita = math.isfinite(coordenada)
            except OverflowError as error:
                raise ErrorValidacion(
                    "Las coordenadas deben ser valores finitos y representables."
                ) from error

            if not es_finita:
                raise ErrorValidacion("Las coordenadas deben ser finitas.")

    try:
        cx = p1[0] / 3 + p2[0] / 3 + p3[0] / 3
        cy = p1[1] / 3 + p2[1] / 3 + p3[1] / 3
    except OverflowError as error:
        raise ErrorValidacion(
            "El centroide excede el rango numérico permitido."
        ) from error

    if not math.isfinite(cx) or not math.isfinite(cy):
        raise ErrorValidacion("Las coordenadas deben ser finitas.")

    return (cx, cy)
