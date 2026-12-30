"""
Herramientas para cálculo de transformadores monofásicos.
"""

import math

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)


def calcular_transformador_monofasico(
    v_primario: float, v_secundario: float, potencia_aparente: float
) -> dict[str, float | str]:
    """
    Calcula la relación de transformación y las corrientes nominales
    de un transformador monofásico ideal.

    Asume un transformador ideal: sin pérdidas, por lo que la potencia
    aparente es la misma en el primario y en el secundario.

    Fórmulas:
        a = V1 / V2
        I1 = S / V1
        I2 = S / V2

    Args:
        v_primario: Voltaje primario V1, en V. Debe ser finito y mayor
            que cero.
        v_secundario: Voltaje secundario V2, en V. Debe ser finito y
            mayor que cero.
        potencia_aparente: Potencia aparente S, en VA. Debe ser finita y
            mayor que cero.

    Returns:
        Diccionario con la relación de transformación (adimensional)
        y las corrientes primaria y secundaria, en A.

    Raises:
        ErrorValidacion: Si algún valor no es un número real finito, si
            es booleano, si no es mayor que cero o si algún resultado se
            desborda.
    """

    parametros = (
        ("v_primario", v_primario),
        ("v_secundario", v_secundario),
        ("potencia_aparente", potencia_aparente),
    )

    validados: list[float] = []

    for nombre, valor in parametros:
        numero = validar_numero(valor, nombre)

        if numero <= 0:
            raise ErrorValidacion(
                f"El valor de '{nombre}' debe ser mayor que cero "
                f"(valor recibido: {numero})."
            )

        validados.append(numero)

    primario, secundario, potencia = validados

    resultados = {
        "relacion_transformacion": primario / secundario,
        "corriente_primaria": potencia / primario,
        "corriente_secundaria": potencia / secundario,
    }

    for nombre, valor in resultados.items():
        if not math.isfinite(valor):
            raise ErrorValidacion(
                f"El resultado '{nombre}' está fuera del rango representable."
            )

    return {**resultados, "unidad_corriente": "A"}
