"""Calculadora de energía magnética almacenada en una bobina."""

import math


def calcular_energia_bobina(inductancia, corriente):
    """Calcula la energía magnética almacenada en una bobina en julios.

    Args:
        inductancia: Inductancia de la bobina en henrios (H).
        corriente: Corriente eléctrica en amperios (A).

    Returns:
        Energía almacenada en julios (J).

    Raises:
        ValueError: Si la inductancia no es positiva y finita,
            la corriente no es finita o el resultado no es finito.
    """
    if not math.isfinite(inductancia) or inductancia <= 0:
        raise ValueError("La inductancia debe ser positiva y finita.")

    if not math.isfinite(corriente):
        raise ValueError("La corriente debe ser finita.")

    energia = (inductancia * corriente**2) / 2

    if not math.isfinite(energia):
        raise ValueError("El resultado de la energía debe ser finito.")

    return energia
