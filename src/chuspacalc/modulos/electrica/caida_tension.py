"""
Modulo para el calculo de caida de tension en conductores electricos.

Formula aplicada:
    DV = 2 * p * L * I / S

Donde:
    p = resistividad del material (Ohm*mm2/m)
    L = longitud del conductor (m)
    I = corriente (A)
    S = seccion transversal del conductor (mm2)
"""

from __future__ import annotations

import math
from fractions import Fraction

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)

# Resistividades en Ohm*mm2/m a 20 C
RESISTIVIDADES: dict[str, float] = {
    "cobre": 0.0172,
    "aluminio": 0.0282,
}

TENSION_REFERENCIA_V: float = 220.0
PORCENTAJE_ADMISIBLE: float = 3.0

def _validar_positivo(valor: float, nombre: str) -> float:
    """Valida que el parámetro sea numérico, finito y positivo."""
    numero = validar_numero(valor, nombre)

    if numero <= 0:
        raise ErrorValidacion(
            f"El parametro '{nombre}' debe ser positivo. "
            f"Se recibio: {numero}."
        )

    return numero

def calcular_caida(
    longitud: float,
    corriente: float,
    seccion: float,
    material: str = "cobre",
    tension: float = TENSION_REFERENCIA_V,
    factor_potencia: float = 1.0,
) -> dict[str, float | bool]:
    """Calcula la caida de tension en un conductor electrico.

    Aplica la formula DV = 2 * p * L * I / S para circuitos
    monofasicos de ida y vuelta.

    Args:
        longitud:  Longitud del conductor en metros (m). Debe ser > 0.
        corriente: Corriente que circula en amperios (A). Debe ser > 0.
        seccion:   Seccion transversal del conductor en mm2. Debe ser > 0.
        material:  Material del conductor. Valores aceptados: ``'cobre'``
                   (por defecto) y ``'aluminio'``.
        tension:   Tension nominal de referencia en voltios (V). Debe ser > 0.
                   Por defecto 220.0.
        factor_potencia: Factor de potencia (cos phi) de la carga. Debe estar
                   en el intervalo [0.0, 1.0]. Por defecto 1.0, que equivale
                   a la formula sin factor de potencia.
    Returns:
        Diccionario con los siguientes campos:

        * ``caida_v``    - Caida de tension en voltios (float).
        * ``porcentaje`` - Caida expresada como porcentaje respecto a
                           ``tension`` (float).
        * ``admisible``  - ``True`` si el porcentaje es <= 3 % (bool).
        * ``tension_v``  - Tension de referencia utilizada, en voltios (float).

        Raises:
            ErrorValidacion: Si el material no es válido, los parámetros
            no son numéricos o finitos, están fuera del dominio
            permitido o el resultado excede el rango representable.

    Examples:
        >>> calcular_caida(longitud=100, corriente=15, seccion=4)
        {'caida_v': 12.9, 'porcentaje': 5.8636, 'admisible': False, 'tension_v': 220.0}
    """

    # Validar material

    if not isinstance(material, str):
        raise ErrorValidacion("El material debe ser una cadena de texto.")

    material_lower = material.lower()

    if material_lower not in RESISTIVIDADES:
        materiales_validos = ", ".join(
            f"'{m}'" for m in RESISTIVIDADES
        )
        raise ErrorValidacion(
            f"Material '{material}' no reconocido. "
            f"Valores aceptados: {materiales_validos}."
        )

    longitud = _validar_positivo(longitud, "longitud")
    corriente = _validar_positivo(corriente, "corriente")
    seccion = _validar_positivo(seccion, "seccion")
    tension = _validar_positivo(tension, "tension")

    factor_potencia = validar_numero(
        factor_potencia, "factor_potencia"
    )

    if not 0.0 <= factor_potencia <= 1.0:
        raise ErrorValidacion(
            "El factor de potencia (factor_potencia) "
            "debe pertenecer al intervalo [0.0, 1.0]."
        )

    resistividad = RESISTIVIDADES[material_lower]

    if factor_potencia == 0:
        caida_v = 0.0
    else:
        caida_v = (
            2 * resistividad * longitud * corriente
            * factor_potencia / seccion
        )

    porcentaje = (caida_v / tension) * 100

    # Evitar desbordamientos intermedios en valores extremos.
    if (
        not math.isfinite(caida_v)
        or not math.isfinite(porcentaje)
        or (caida_v == 0 and factor_potencia > 0)
    ):
        try:
            exacta = (
                2 * Fraction(resistividad)
                * Fraction(longitud)
                * Fraction(corriente)
                * Fraction(factor_potencia)
                / Fraction(seccion)
            )

            caida_v = float(exacta)
            porcentaje = float(exacta * 100 / Fraction(tension))

        except OverflowError as error:
            raise ErrorValidacion(
                "El resultado excede el rango numerico permitido."
            ) from error

    admisible = porcentaje <= PORCENTAJE_ADMISIBLE

    return {
        "caida_v": round(caida_v, 4),
        "porcentaje": round(porcentaje, 4),
        "admisible": admisible,
        "tension_v": tension,
    }
