"""Calculadora de conductancia eléctrica."""

import math


def calcular_conductancia(resistencia):
    """Calcula la conductancia eléctrica a partir de la resistencia.

    Args:
        resistencia: Resistencia eléctrica en ohmios (Ω).

    Returns:
        Conductancia eléctrica en siemens (S).

    Raises:
        ValueError: Si la resistencia es inválida o el resultado
            no es finito.
    """
    if isinstance(resistencia, bool) or not isinstance(
        resistencia, (int, float)
    ):
        raise ValueError("La resistencia debe ser un número.")

    try:
        resistencia = float(resistencia)
    except (OverflowError, ValueError):
        raise ValueError("La resistencia debe ser un número finito.")

    if not math.isfinite(resistencia) or resistencia <= 0:
        raise ValueError("La resistencia debe ser positiva y finita.")

    conductancia = 1 / resistencia

    if not math.isfinite(conductancia):
        raise ValueError("El resultado debe ser finito.")

    return conductancia
