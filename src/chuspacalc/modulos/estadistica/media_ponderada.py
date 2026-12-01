"""
Calculadora de la media ponderada de un conjunto de valores.
"""
from fractions import Fraction
import math


def calcular_media_ponderada(valores, pesos):
    """
    Calcula el promedio ponderado de una colección de valores.

    Utiliza aritmética racional exacta para evitar desbordamientos
    intermedios y pérdida de precisión por subdesbordamiento cuando
    los valores o los pesos presentan magnitudes extremas.

    Args:
        valores: Lista o tupla de valores numéricos.
        pesos: Lista o tupla de pesos correspondientes a cada valor.

    Returns:
        La media ponderada calculada como flotante finito.

    Raises:
        TypeError: Si los argumentos no son listas o tuplas, o contienen
            valores no numéricos.
        ValueError: Si las secuencias están vacías, tienen distinta
            longitud, contienen valores no finitos o si los pesos
            son negativos o suman cero.
    """
    if not isinstance(valores, (list, tuple)):
        raise TypeError("Los valores deben ser una lista o tupla.")

    if not isinstance(pesos, (list, tuple)):
        raise TypeError("Los pesos deben ser una lista o tupla.")

    if not valores or not pesos:
        raise ValueError("Las listas no pueden estar vacías.")

    if len(valores) != len(pesos):
        raise ValueError("Las listas deben tener la misma longitud.")

    valores_exactos = []
    for valor in valores:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("Todos los valores deben ser numéricos.")

        try:
            if not math.isfinite(valor):
                raise ValueError("Los valores deben ser finitos.")
            valores_exactos.append(Fraction(valor))
        except OverflowError as error:
            raise ValueError("Los valores deben ser finitos.") from error
        
    pesos_exactos = []
    for peso in pesos:
        if isinstance(peso, bool) or not isinstance(peso, (int, float)):
            raise TypeError("Todos los pesos deben ser numéricos.")

        try:
            if not math.isfinite(peso):
                raise ValueError("Los pesos deben ser finitos.")
        except OverflowError as error:
            raise ValueError("Los pesos deben ser finitos.") from error

        if peso < 0:
            raise ValueError("Los pesos no pueden ser negativos.")

        try:
            pesos_exactos.append(Fraction(peso))
        except OverflowError as error:
            raise ValueError("Los pesos deben ser finitos.") from error

    try:
        suma_pesos = sum(pesos_exactos, Fraction(0))
        if suma_pesos <= 0:
            raise ValueError("La suma de los pesos debe ser mayor que cero.")

        suma_ponderada = sum(
            (valor * peso for valor, peso in zip(valores_exactos, pesos_exactos)),
            Fraction(0),
        )
        resultado = float(suma_ponderada / suma_pesos)
        
    except OverflowError as error:
        raise ValueError("El resultado está fuera del rango permitido.") from error

    if not math.isfinite(resultado):
        raise ValueError("El resultado debe ser finito.")

    return resultado
