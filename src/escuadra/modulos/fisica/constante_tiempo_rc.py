"""Calculadora de constante de tiempo de un circuito RC."""

import math


def calcular_constante_tiempo_rc(resistencia, capacitancia):
    """Calcula la constante de tiempo de un circuito RC.

    Args:
        resistencia: Resistencia eléctrica en ohmios (Ω).
        capacitancia: Capacitancia en faradios (F).

    Returns:
        Constante de tiempo en segundos (s).

    Raises:
        ValueError: Si los valores son inválidos o el resultado
            no es finito.
    """
    if isinstance(resistencia, bool) or not isinstance(resistencia, (int, float)):
        raise ValueError("La resistencia debe ser un número.")

    if isinstance(capacitancia, bool) or not isinstance(capacitancia, (int, float)):
        raise ValueError("La capacitancia debe ser un número.")

    try:
        resistencia = float(resistencia)
        capacitancia = float(capacitancia)
    except (OverflowError, ValueError):
        raise ValueError("Los valores deben ser números finitos.")

    if not math.isfinite(resistencia) or resistencia <= 0:
        raise ValueError("La resistencia debe ser positiva y finita.")

    if not math.isfinite(capacitancia) or capacitancia <= 0:
        raise ValueError("La capacitancia debe ser positiva y finita.")

    constante_tiempo = resistencia * capacitancia

    if not math.isfinite(constante_tiempo):
        raise ValueError("El resultado debe ser finito.")

    return constante_tiempo
