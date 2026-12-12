"""Calculadora de energía eléctrica almacenada en un capacitor."""

import math


def calcular_energia_capacitor(capacitancia, voltaje):
    """Calcula la energía almacenada en un capacitor.

    Args:
        capacitancia: Capacitancia en faradios (F).
        voltaje: Voltaje en voltios (V).

    Returns:
        Energía almacenada en julios (J).

    Raises:
        ValueError: Si los valores son inválidos o el resultado
            no es finito.
    """
    if isinstance(capacitancia, bool) or not isinstance(
        capacitancia, (int, float)
    ):
        raise ValueError("La capacitancia debe ser un número.")

    if isinstance(voltaje, bool) or not isinstance(
        voltaje, (int, float)
    ):
        raise ValueError("El voltaje debe ser un número.")

    try:
        capacitancia = float(capacitancia)
        voltaje = float(voltaje)
    except (OverflowError, ValueError):
        raise ValueError("Los valores deben ser números finitos.")

    if not math.isfinite(capacitancia) or capacitancia <= 0:
        raise ValueError("La capacitancia debe ser positiva y finita.")

    if not math.isfinite(voltaje):
        raise ValueError("El voltaje debe ser finito.")

    energia = (capacitancia * voltaje**2) / 2

    if not math.isfinite(energia):
        raise ValueError("El resultado debe ser finito.")

    return energia
