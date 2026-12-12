"""
Módulo para resolver sistemas de ecuaciones lineales NxN.
Utiliza eliminación gaussiana con pivoteo parcial.
"""

import math
from collections.abc import Sequence

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)


def _validar_valor(valor: object, nombre: str) -> float:
    """Valida un número y conserva los mensajes de valores no finitos."""
    try:
        return validar_numero(valor, nombre)
    except ErrorValidacion as exc:
        if isinstance(valor, float) and not math.isfinite(valor):
            raise ErrorValidacion(
                f"El valor de {nombre} debe ser finito: {valor}."
            ) from exc
        raise


def resolver_sistema(
    A: Sequence[Sequence[float]],
    b: Sequence[float],
) -> list[float] | None:
    """
    Resuelve el sistema A·x = b mediante eliminación gaussiana.

    Args:
        A: Matriz cuadrada de coeficientes.
        b: Vector de términos independientes.

    Returns:
        Lista con la solución del sistema o None si es singular.

    Raises:
        ValueError: Si la matriz o el vector tienen dimensiones inválidas,
            están vacíos o no tienen una estructura válida.
        ErrorValidacion: Si algún valor no es numérico, no es finito
            o se produce un desbordamiento durante los cálculos.
    """
    if not isinstance(A, Sequence) or isinstance(A, (str, bytes, bytearray)):
        raise ValueError("La matriz A debe ser una secuencia de filas.")

    if not A:
        raise ValueError("La matriz A no puede estar vacía.")

    n = len(A)

    for fila in A:
        if not isinstance(fila, Sequence) or isinstance(fila, (str, bytes, bytearray)):
            raise ValueError("Cada fila de la matriz A debe ser una secuencia.")

        if len(fila) != n:
            raise ValueError(
                f"La matriz A debe ser cuadrada: se esperaban filas de tamaño {n}."
            )

    if not isinstance(b, Sequence) or isinstance(b, (str, bytes, bytearray)):
        raise ValueError("El vector b debe ser una secuencia.")

    if len(b) != n:
        raise ValueError(f"El vector de términos independientes debe tener tamaño {n}.")

    matriz = [
        [_validar_valor(valor, f"A[{i}][{j}]") for j, valor in enumerate(fila)]
        for i, fila in enumerate(A)
    ]

    vector = [_validar_valor(valor, f"b[{i}]") for i, valor in enumerate(b)]

    M = [matriz[i][:] + [vector[i]] for i in range(n)]

    # Eliminación hacia adelante con pivoteo parcial
    for col in range(n):
        fila_pivote = max(range(col, n), key=lambda f: abs(M[f][col]))

        M[col], M[fila_pivote] = M[fila_pivote], M[col]

        pivote = M[col][col]

        if abs(pivote) < 1e-10:
            return None

        for indice_fila in range(col + 1, n):
            factor = M[indice_fila][col] / pivote

            if not math.isfinite(factor):
                raise ErrorValidacion(
                    "Se produjo un desbordamiento durante la eliminación."
                )

            for j in range(col, n + 1):
                M[indice_fila][j] -= factor * M[col][j]

                if not math.isfinite(M[indice_fila][j]):
                    raise ErrorValidacion(
                        "Se produjo un desbordamiento durante la eliminación."
                    )

    # Sustitución hacia atrás
    x = [0.0] * n

    for i in range(n - 1, -1, -1):
        x[i] = M[i][n]

        for j in range(i + 1, n):
            x[i] -= M[i][j] * x[j]

            if not math.isfinite(x[i]):
                raise ErrorValidacion(
                    "Se produjo un desbordamiento durante la sustitución."
                )

        if abs(M[i][i]) < 1e-10:
            return None

        x[i] /= M[i][i]

        if not math.isfinite(x[i]):
            raise ErrorValidacion(
                "La solución contiene un valor fuera del rango permitido."
            )

    return x
