"""Calculadora de carga eléctrica."""


import math


def calcular_carga_electrica(corriente, tiempo):
    """Calcula la carga eléctrica que circula por un conductor.

    Args:
        corriente: Corriente eléctrica en amperios (A).
        tiempo: Tiempo en segundos (s).

    Returns:
        Carga eléctrica en culombios (C).

    Raises:
        ValueError: Si los valores son inválidos o el resultado
            no es finito.
    """
    if isinstance(corriente, bool) or not isinstance(
        corriente, (int, float)
    ):
        raise ValueError("La corriente debe ser un número.")

    if isinstance(tiempo, bool) or not isinstance(
        tiempo, (int, float)
    ):
        raise ValueError("El tiempo debe ser un número.")

    try:
        corriente = float(corriente)
        tiempo = float(tiempo)
    except (OverflowError, ValueError):
        raise ValueError("Los valores deben ser números finitos.")

    if not math.isfinite(corriente) or corriente < 0:
        raise ValueError("La corriente debe ser no negativa y finita.")

    if not math.isfinite(tiempo) or tiempo < 0:
        raise ValueError("El tiempo debe ser no negativo y finito.")

    carga = corriente * tiempo

    if not math.isfinite(carga):
        raise ValueError("El resultado debe ser finito.")

    return carga
