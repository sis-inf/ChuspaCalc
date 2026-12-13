"""
Calculadora de reactancia capacitiva.

Calcula la oposición de un condensador al paso de corriente alterna.

Fórmula:
    Xc = 1 / (2 * pi * f * C)

Donde:
    f: Frecuencia en hercios (Hz).
    C: Capacitancia en faradios (F).
    Xc: Reactancia capacitiva en ohmios.
"""

import math

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def calcular_reactancia_capacitiva(frecuencia: float, capacitancia: float) -> float:
    """
    Calcula la reactancia capacitiva de un condensador.

    Args:
        frecuencia: Frecuencia de la señal en hercios.
        capacitancia: Capacitancia del condensador en faradios.

    Returns:
        Reactancia capacitiva en ohmios.

    Raises:
        ErrorValidacion: Si los argumentos no son numéricos, si los valores
            no son positivos y finitos o si el resultado no es finito.
            ErrorValidacion hereda de ValueError.
    """
    valores = (frecuencia, capacitancia)

    for valor in valores:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ErrorValidacion("La frecuencia y la capacitancia deben ser números.")

        try:
            if not math.isfinite(valor):
                raise ErrorValidacion("Los valores deben ser finitos.")
        except OverflowError as error:
            raise ErrorValidacion("Los valores deben ser finitos.") from error

        if valor <= 0:
            mensaje = "La frecuencia y la capacitancia deben ser mayores que cero."
            raise ErrorValidacion(mensaje)

    try:
        denominador = 2 * math.pi * frecuencia * capacitancia

        if not math.isfinite(denominador) or denominador <= 0:
            raise ErrorValidacion("No se puede calcular un resultado finito.")

        reactancia = 1 / denominador

    except (OverflowError, ZeroDivisionError) as error:
        mensaje = "No se pudo calcular la reactancia capacitiva."
        raise ErrorValidacion(mensaje) from error

    if not math.isfinite(reactancia) or reactancia <= 0:
        mensaje = "La reactancia debe ser un número positivo y finito."
        raise ErrorValidacion(mensaje)

    return reactancia
