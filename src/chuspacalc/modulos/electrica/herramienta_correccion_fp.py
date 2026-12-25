"""Herramienta para calcular la corrección del factor de potencia."""

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)

from .correccion_fp import calcular_capacitancia_correccion


def herramienta_correccion_fp(
    potencia_activa: float,
    fp_actual: float,
    fp_deseado: float,
    voltaje: float,
    frecuencia: float = 60,
) -> float:
    """Calcula la capacitancia necesaria para corregir el factor de potencia.

    Args:
        potencia_activa: Potencia activa en watts.
        fp_actual: Factor de potencia actual.
        fp_deseado: Factor de potencia deseado.
        voltaje: Voltaje RMS del sistema.
        frecuencia: Frecuencia en Hz.

    Returns:
        Capacitancia necesaria en faradios.

    Raises:
        ErrorValidacion: Si los parámetros son inválidos, están fuera
            del dominio permitido o el resultado no es representable.
    """
    potencia_activa = validar_numero(
        potencia_activa, "potencia_activa"
    )
    fp_actual = validar_numero(fp_actual, "fp_actual")
    fp_deseado = validar_numero(fp_deseado, "fp_deseado")
    voltaje = validar_numero(voltaje, "voltaje")
    frecuencia = validar_numero(frecuencia, "frecuencia")

    if not 0 < fp_actual <= 1:
        raise ErrorValidacion("fp_actual debe estar entre 0 y 1")

    if not 0 < fp_deseado <= 1:
        raise ErrorValidacion("fp_deseado debe estar entre 0 y 1")

    if fp_deseado <= fp_actual:
        raise ErrorValidacion(
            "El factor de potencia deseado debe ser mayor al actual"
        )

    if potencia_activa <= 0:
        raise ErrorValidacion("La potencia debe ser positiva")

    if voltaje <= 0:
        raise ErrorValidacion("El voltaje debe ser positivo")

    if frecuencia <= 0:
        raise ErrorValidacion("La frecuencia debe ser positiva")

    return calcular_capacitancia_correccion(
        potencia_activa,
        fp_actual,
        fp_deseado,
        voltaje,
        frecuencia,
    )
