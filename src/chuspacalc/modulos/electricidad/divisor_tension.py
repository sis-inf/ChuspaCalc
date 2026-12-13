"""
Calculadora de divisor de tensión.

Calcula la tensión de salida sobre la segunda resistencia
de dos resistencias conectadas en serie.

Fórmula:
    Vout = Vin * R2 / (R1 + R2)
"""

import math

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def calcular_divisor_tension(
    tension_entrada: float, resistencia_1: float, resistencia_2: float
) -> float:
    """
    Calcula la tensión de salida de un divisor resistivo.

    Args:
        tension_entrada: Tensión de entrada en voltios.
        resistencia_1: Primera resistencia en ohmios.
        resistencia_2: Segunda resistencia en ohmios.

    Returns:
        Tensión de salida sobre la segunda resistencia, en voltios.

    Raises:
        ErrorValidacion: Si algún argumento no es un número finito, las
            resistencias no son positivas o no se puede calcular la salida.
    """
    valores = (
        tension_entrada,
        resistencia_1,
        resistencia_2,
    )

    for valor in valores:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ErrorValidacion("Todos los argumentos deben ser números.")

        try:
            if not math.isfinite(valor):
                raise ErrorValidacion("Todos los valores deben ser finitos.")
        except OverflowError as error:
            raise ErrorValidacion("Todos los valores deben ser finitos.") from error

    if resistencia_1 <= 0 or resistencia_2 <= 0:
        raise ErrorValidacion("Las resistencias deben ser mayores que cero.")

    try:
        mayor = max(resistencia_1, resistencia_2)
        proporcion = (resistencia_2 / mayor) / (
            resistencia_1 / mayor + resistencia_2 / mayor
        )
        tension_salida = tension_entrada * proporcion
    except (OverflowError, ZeroDivisionError) as error:
        raise ErrorValidacion("No se pudo calcular la tensión de salida.") from error

    if not math.isfinite(tension_salida):
        raise ErrorValidacion("La tensión de salida debe ser finita.")

    return tension_salida
