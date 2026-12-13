"""Wrapper de herramienta para cálculo y verificación de paridad."""

from typing import TypedDict

from chuspacalc.modulos.sistemas.codigo_paridad import (
    calcular_bit_paridad,
    verificar_paridad,
)


class ResultadoParidad(TypedDict):
    """Resultado del cálculo de paridad."""

    datos_originales: str
    tipo_paridad: str
    bit_paridad: int
    datos_con_paridad: str
    valido: bool


def ejecutar_calculo_paridad(
    datos_binarios: str, tipo: str = "par"
) -> ResultadoParidad:
    """
    Ejecuta las funciones de paridad y devuelve los resultados.

    Args:
        datos_binarios: Cadena de bits original.
        tipo: Tipo de paridad ("par" o "impar").

    Returns:
        Diccionario con el bit generado y verificación.

    Raises:
        ErrorValidacion: Propagada desde el motor si la cadena no es binaria
            o si el tipo no es "par" ni "impar".
    """
    bit = calcular_bit_paridad(datos_binarios, tipo)
    datos_completos = f"{datos_binarios}{bit}"

    return {
        "datos_originales": datos_binarios,
        "tipo_paridad": tipo,
        "bit_paridad": bit,
        "datos_con_paridad": datos_completos,
        "valido": verificar_paridad(datos_completos, tipo),
    }
