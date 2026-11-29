import math

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def calcular_potencia(voltaje: float, corriente: float) -> float:
    """
    Calcula la potencia eléctrica mediante la fórmula P = V * I.

    Args:
        voltaje: Tensión eléctrica expresada en voltios.
        corriente: Corriente eléctrica expresada en amperios.

    Returns:
        Potencia eléctrica expresada en vatios.

    Raises:
        ErrorValidacion: Si los argumentos no son números reales finitos o si
            los valores o el resultado exceden el rango numérico.
    """
    if isinstance(voltaje, bool) or not isinstance(voltaje, (int, float)):
        raise ErrorValidacion("El voltaje debe ser un número real.")

    if isinstance(corriente, bool) or not isinstance(corriente, (int, float)):
        raise ErrorValidacion("La corriente debe ser un número real.")

    try:
        if not math.isfinite(voltaje):
            raise ErrorValidacion("El voltaje debe ser un valor finito.")

        if not math.isfinite(corriente):
            raise ErrorValidacion("La corriente debe ser un valor finito.")

        potencia = voltaje * corriente

        if not math.isfinite(potencia):
            raise ErrorValidacion("El resultado de la potencia debe ser finito.")
    except OverflowError as error:
        raise ErrorValidacion(
            "Los valores exceden el rango numérico permitido."
        ) from error

    return potencia
