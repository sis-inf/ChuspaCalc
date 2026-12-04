"""
Calculadora de varianza poblacional.
"""

import math


def calcular_varianza_poblacional(datos):
    """
    Calcula la varianza poblacional de un conjunto de datos.

    Usa el algoritmo de Welford para evitar desbordamientos intermedios
    cuando los valores son de gran magnitud.

    Args:
        datos: Lista de valores numericos.

    Returns:
        Varianza poblacional calculada.
    """
    if not isinstance(datos, (list, tuple)):
        raise TypeError("Los datos deben ser una lista o tupla.")

    if not datos:
        raise ValueError("La lista de datos no puede estar vacia.")

    for valor in datos:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("Todos los datos deben ser numericos.")

        try:
            if not math.isfinite(valor):
                raise ValueError("Todos los datos deben ser finitos.")
        except OverflowError as error:
            raise ValueError("Todos los datos deben ser finitos.") from error

    try:
        cantidad = 0
        media = 0.0
        suma_cuadrados = 0.0

        for valor in datos:
            cantidad += 1
            diferencia = valor - media
            media += diferencia / cantidad
            suma_cuadrados += diferencia * (valor - media)

            if not math.isfinite(suma_cuadrados):
                raise ValueError("El resultado debe ser finito.")

        varianza = suma_cuadrados / cantidad
    except (OverflowError, ValueError) as error:
        raise ValueError("No se pudo calcular la varianza poblacional.") from error

    if not math.isfinite(varianza):
        raise ValueError("El resultado debe ser finito.")

    return varianza
