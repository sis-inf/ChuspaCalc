"""Herramientas para cálculo de divisor de tensión resistivo."""

import math
from fractions import Fraction

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)


def _validar_positivo(valor: float, nombre: str) -> float:
    numero = validar_numero(valor, nombre)
    if numero <= 0:
        raise ErrorValidacion(f"{nombre} debe ser positivo")
    return numero


def _resultado_finito(valor: Fraction, *, positivo: bool) -> float:
    try:
        resultado = float(valor)
    except OverflowError as error:
        raise ErrorValidacion("El resultado excede el rango numérico") from error
    if not math.isfinite(resultado):
        raise ErrorValidacion("El resultado excede el rango numérico")
    if positivo and resultado <= 0:
        raise ErrorValidacion("El resultado debe ser positivo y finito")
    return resultado


def _valor_tension_salida(v_entrada: float, r1: float, r2: float) -> float:
    """Calcula la tensión de salida con entradas ya validadas."""
    v_salida = v_entrada * r2 / (r1 + r2)
    if math.isfinite(v_salida) and (v_salida != 0 or v_entrada == 0):
        return v_salida
    return _resultado_finito(
        Fraction(v_entrada) * Fraction(r2) / (Fraction(r1) + Fraction(r2)),
        positivo=v_entrada > 0,
    )


def _valor_resistencia_r2(v_entrada: float, v_salida: float, r1: float) -> float:
    """Calcula R2 con entradas ya validadas."""
    r2 = v_salida * r1 / (v_entrada - v_salida)
    if math.isfinite(r2) and (r2 != 0 or v_salida == 0):
        return r2
    return _resultado_finito(
        Fraction(v_salida) * Fraction(r1) / (Fraction(v_entrada) - Fraction(v_salida)),
        positivo=v_salida > 0,
    )


def calcular_tension_salida(
    v_entrada: float, r1: float, r2: float
) -> dict[str, float | str]:
    """Calcula Vout = Vin * R2 / (R1 + R2).

    Raises:
        ErrorValidacion: Si una entrada no es real, positiva y finita o
            el resultado está fuera del rango representable.
    """
    v_entrada = _validar_positivo(v_entrada, "v_entrada")
    r1 = _validar_positivo(r1, "r1")
    r2 = _validar_positivo(r2, "r2")
    v_salida = _valor_tension_salida(v_entrada, r1, r2)
    return {
        "v_entrada": v_entrada,
        "r1": r1,
        "r2": r2,
        "v_salida": v_salida,
        "unidad": "V",
    }


def calcular_r2_para_tension(
    v_entrada: float, v_salida: float, r1: float
) -> dict[str, float | str]:
    """Calcula R2 = Vout * R1 / (Vin - Vout).

    Raises:
        ErrorValidacion: Si los valores no son reales positivos y finitos,
            Vout no es menor que Vin o R2 no es representable.
    """
    v_entrada = _validar_positivo(v_entrada, "v_entrada")
    v_salida = _validar_positivo(v_salida, "v_salida")
    r1 = _validar_positivo(r1, "r1")
    if v_salida >= v_entrada:
        raise ErrorValidacion("v_salida debe ser positiva y menor que v_entrada")
    r2 = _valor_resistencia_r2(v_entrada, v_salida, r1)
    return {
        "v_entrada": v_entrada,
        "v_salida": v_salida,
        "r1": r1,
        "r2": r2,
        "unidad": "ohm",
    }
