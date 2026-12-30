"""
Calculadora del rango estadístico de un conjunto de datos numéricos.
"""

import math

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)


def calcular_rango(datos: list[float]) -> float:
    """
    Calcula el rango estadístico de una lista de datos numéricos.

    Args:
        datos: Lista de números reales finitos.

    Returns:
        Diferencia entre el valor máximo y el mínimo.

    Raises:
        ErrorValidacion: Si los datos no son una lista, si la lista está
            vacía, si algún elemento no es un número real finito (se
            rechazan ``bool``, tipos no numéricos, NaN, infinitos y
            enteros fuera del rango representable) o si el resultado
            excede el rango numérico.
    """
    if not isinstance(datos, list):
        raise ErrorValidacion("Los datos deben proporcionarse en una lista.")

    if not datos:
        raise ErrorValidacion("La lista de datos no puede estar vacía.")

    for indice, valor in enumerate(datos):
        validar_numero(valor, f"datos[{indice}]")

    rango = max(datos) - min(datos)

    try:
        es_finito = math.isfinite(rango)
    except OverflowError:
        es_finito = False

    if not es_finito:
        raise ErrorValidacion("El resultado excede el rango numérico.")

    return rango
