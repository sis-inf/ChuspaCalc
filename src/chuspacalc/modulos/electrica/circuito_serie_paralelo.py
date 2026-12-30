"""Resistencias y capacitancias positivas en circuitos en serie y paralelo."""

import math
from collections.abc import Sequence

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)

Resistencia = float | list[float] | tuple[float, ...]


def _validar_finitos(valores: Sequence[object], nombre: str) -> tuple[float, ...]:
    """Normaliza al menos dos números positivos y finitos, sin aceptar bool."""
    if len(valores) < 2:
        raise ErrorValidacion(f"Se requieren al menos 2 {nombre}s.")
    numeros = []
    for posicion, valor in enumerate(valores, start=1):
        etiqueta = f"{nombre} {posicion}"
        if isinstance(valor, float) and not math.isfinite(valor):
            raise ErrorValidacion(
                f"La {etiqueta} debe ser finita, se recibió: {valor}",
            )
        numero = validar_numero(valor, etiqueta)
        if numero <= 0:
            raise ErrorValidacion(
                f"Todas las {nombre}s deben ser mayores que 0 ({etiqueta}).",
            )
        numeros.append(numero)
    return tuple(numeros)


def _normalizar_resistencias(
    resistencias: tuple[Resistencia, ...],
) -> tuple[float, ...]:
    """Conserva las llamadas con varios argumentos o una única lista/tupla."""
    if len(resistencias) == 1 and isinstance(resistencias[0], (list, tuple)):
        return _validar_finitos(resistencias[0], "resistencia")
    return _validar_finitos(resistencias, "resistencia")


def _validar_resultado(resultado: float) -> float:
    """Rechaza desbordamientos y resultados positivos redondeados a cero."""
    if not math.isfinite(resultado) or resultado <= 0:
        raise ErrorValidacion(
            "El equivalente debe ser positivo, finito y representable.",
        )
    return resultado


def _sumar(valores: tuple[float, ...]) -> float:
    """Suma sin perder precisión y traduce los desbordamientos del resultado."""
    try:
        resultado = math.fsum(valores)
    except OverflowError as error:
        raise ErrorValidacion("La suma está fuera del rango representable.") from error
    return _validar_resultado(resultado)


def _equivalente_inverso(valores: tuple[float, ...]) -> float:
    """Usa una escala común para no desbordar al sumar los inversos."""
    escala = min(valores)
    denominador = math.fsum(escala / valor for valor in valores)
    return _validar_resultado(escala / denominador)


def resistencia_serie(*resistencias: Resistencia) -> float:
    """Devuelve la suma de al menos dos resistencias positivas y finitas.

    Acepta argumentos separados o una sola lista/tupla. Lanza
    ErrorValidacion ante tipos, dominios o resultados no representables.
    """
    return _sumar(_normalizar_resistencias(resistencias))


def resistencia_paralelo(*resistencias: Resistencia) -> float:
    """Calcula 1 / sum(1 / R) con escala para valores finitos extremos.

    Acepta al menos dos resistencias, separadas o en una sola lista/tupla.
    Lanza ErrorValidacion ante datos inválidos o un equivalente no representable.
    """
    return _equivalente_inverso(_normalizar_resistencias(resistencias))


def capacitancia_paralelo(*capacitancias: float) -> float:
    """Suma al menos dos capacitancias positivas y finitas separadas.

    Lanza ErrorValidacion ante entradas inválidas o desbordamiento de la suma.
    """
    return _sumar(_validar_finitos(capacitancias, "capacitancia"))


def capacitancia_serie(*capacitancias: float) -> float:
    """Calcula 1 / sum(1 / C) sin desbordar los inversos intermedios.

    Recibe al menos dos capacitancias separadas y lanza ErrorValidacion
    ante datos inválidos o un equivalente no representable.
    """
    return _equivalente_inverso(_validar_finitos(capacitancias, "capacitancia"))
