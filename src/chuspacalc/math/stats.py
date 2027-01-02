"""Funciones estadísticas con validación de entradas y resultados."""

import math
from collections.abc import Callable, Sequence
from statistics import StatisticsError, mean, stdev

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)


def _validar_datos(
    numeros: Sequence[float], minimo: int = 1
) -> list[float]:
    """Valida una secuencia unidimensional de números finitos."""
    if not isinstance(numeros, Sequence) or isinstance(
        numeros, (str, bytes, bytearray)
    ):
        raise ErrorValidacion(
            "Se requiere una secuencia numérica unidimensional."
        )

    if len(numeros) == 0:
        raise ErrorValidacion("La lista está vacía")

    if len(numeros) < minimo:
        raise ErrorValidacion(
            "Se requieren al menos dos datos."
        )

    valores: list[float] = []

    for indice, valor in enumerate(numeros):
        validar_numero(valor, f"numeros[{indice}]")
        valores.append(valor)

    return valores


def _calcular_finito(
    calculo: Callable[[list[float]], float],
    numeros: list[float],
) -> float:
    """Ejecuta un cálculo y comprueba que su resultado sea finito."""
    try:
        resultado = float(calculo(numeros))
    except (OverflowError, StatisticsError) as error:
        raise ErrorValidacion(
            "El resultado estadístico excede el rango permitido "
            "o no pudo calcularse."
        ) from error

    if not math.isfinite(resultado):
        raise ErrorValidacion(
            "El resultado estadístico debe ser finito."
        )

    return resultado


def calcular_media(numeros: Sequence[float]) -> float:
    """Calcula la media aritmética de una secuencia no vacía.

    Raises:
        ErrorValidacion: Si los datos o el resultado son inválidos.
    """
    datos = _validar_datos(numeros)
    return _calcular_finito(mean, datos)


def calcular_mediana(numeros: Sequence[float]) -> float:
    """Calcula la mediana de una secuencia no vacía.

    Raises:
        ErrorValidacion: Si los datos o el resultado son inválidos.
    """
    datos = sorted(_validar_datos(numeros))
    centro = len(datos) // 2

    if len(datos) % 2:
        return float(datos[centro])

    return _calcular_finito(mean, datos[centro - 1:centro + 1])


def calcular_desviacion_estandar(
    numeros: Sequence[float],
) -> float:
    """Calcula la desviación estándar muestral de al menos dos datos.

    Raises:
        ErrorValidacion: Si los datos o el resultado son inválidos.
    """
    datos = _validar_datos(numeros, minimo=2)
    return _calcular_finito(stdev, datos)
