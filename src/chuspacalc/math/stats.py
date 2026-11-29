"""Funciones estadísticas básicas con validación de entradas."""

import math
from collections.abc import Sequence
from statistics import StatisticsError, mean, median, stdev

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)


def _validar_numeros(numeros: Sequence[float], nombre: str) -> list[float]:
    """Valida una secuencia no vacía de números reales finitos.

    Args:
        numeros: Secuencia de valores que se desea validar.
        nombre: Nombre del parámetro para identificar errores.

    Returns:
        Una lista con los valores convertidos a float.

    Raises:
        ErrorValidacion: Si la entrada no es una secuencia válida,
            está vacía o contiene valores no numéricos o no finitos.
    """
    if (
        not isinstance(numeros, Sequence)
        or isinstance(numeros, (str, bytes, bytearray))
    ):
        raise ErrorValidacion(
            f"'{nombre}' debe ser una lista o tupla de números."
        )

    if len(numeros) == 0:
        raise ErrorValidacion(f"'{nombre}' no puede estar vacía.")

    return [
        validar_numero(valor, f"{nombre}[{i}]")
        for i, valor in enumerate(numeros)
    ]


def calcular_media(numeros: Sequence[float]) -> float:
    """Calcula la media aritmética de una secuencia de números.

    Args:
        numeros: Secuencia no vacía de números reales finitos.

    Returns:
        La media aritmética como número decimal.

    Raises:
        ErrorValidacion: Si la entrada no es válida o el resultado
            no es finito.
    """
    valores = _validar_numeros(numeros, "numeros")

    try:
        resultado = float(mean(valores))
    except (OverflowError, StatisticsError) as error:
        raise ErrorValidacion(
            "No se pudo calcular la media con los valores proporcionados."
        ) from error

    if not math.isfinite(resultado):
        raise ErrorValidacion("El resultado de la media no es finito.")

    return resultado


def calcular_mediana(numeros: Sequence[float]) -> float:
    """Calcula la mediana de una secuencia de números.

    Args:
        numeros: Secuencia no vacía de números reales finitos.

    Returns:
        La mediana como número decimal.

    Raises:
        ErrorValidacion: Si la entrada no es válida o el resultado
            no es finito.
    """
    valores = _validar_numeros(numeros, "numeros")

    try:
        resultado = float(median(valores))
    except (OverflowError, StatisticsError) as error:
        raise ErrorValidacion(
            "No se pudo calcular la mediana con los valores proporcionados."
        ) from error

    if not math.isfinite(resultado):
        raise ErrorValidacion("El resultado de la mediana no es finito.")

    return resultado


def calcular_desviacion_estandar(numeros: Sequence[float]) -> float:
    """Calcula la desviación estándar muestral de una secuencia.

    Se necesitan al menos dos valores para realizar el cálculo.

    Args:
        numeros: Secuencia de al menos dos números reales finitos.

    Returns:
        La desviación estándar muestral como número decimal.

    Raises:
        ErrorValidacion: Si la entrada no es válida, contiene menos
            de dos valores o el resultado no es finito.
    """
    valores = _validar_numeros(numeros, "numeros")

    if len(valores) < 2:
        raise ErrorValidacion(
            "Se necesitan al menos dos valores para calcular "
            "la desviación estándar."
        )

    try:
        resultado = float(stdev(valores))
    except (OverflowError, StatisticsError) as error:
        raise ErrorValidacion(
            "No se pudo calcular la desviación estándar "
            "con los valores proporcionados."
        ) from error

    if not math.isfinite(resultado):
        raise ErrorValidacion(
            "El resultado de la desviación estándar no es finito."
        )

    return resultado
