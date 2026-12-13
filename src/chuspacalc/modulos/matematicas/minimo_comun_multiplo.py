"""
Calculadora del mínimo común múltiplo de dos números enteros.
"""

import math

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def _validar_entero(valor: object, nombre: str) -> int:
    """Valida que un valor sea un número entero.

    Args:
        valor: Valor a validar. Se rechazan ``bool``, ``float`` (incluidos
            NaN e infinitos) y cualquier tipo no entero.
        nombre: Nombre del parámetro, usado en el mensaje de error.

    Returns:
        El mismo valor, si es un entero.

    Raises:
        ErrorValidacion: Si el valor no es un entero.
    """
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise ErrorValidacion(f"Los argumentos deben ser numeros enteros ('{nombre}').")

    return valor


def calcular_mcm(a: int, b: int) -> int:
    """
    Calcula el minimo comun multiplo de dos numeros enteros.

    Args:
        a: Primer numero entero.
        b: Segundo numero entero.

    Returns:
        El minimo comun multiplo como entero no negativo. Si alguno de
        los dos numeros es cero, el resultado es cero.

    Raises:
        ErrorValidacion: Si algún argumento no es un número entero (se
            rechazan ``bool``, ``float``, NaN, infinitos y tipos no
            numéricos).
    """
    a = _validar_entero(a, "a")
    b = _validar_entero(b, "b")

    return math.lcm(a, b)
