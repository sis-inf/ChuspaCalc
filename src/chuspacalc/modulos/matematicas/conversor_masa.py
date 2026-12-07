import math

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

FACTORES_A_KG: dict[str, float] = {
    "kg": 1.0,
    "g": 0.001,
    "mg": 0.000001,
    "lb": 0.453592,
    "oz": 0.0283495,
    "t": 1000.0,
    "slug": 14.5939,
}


def _validar_unidad(unidad: object) -> None:
    """
    Comprueba que la unidad sea un texto conocido.

    Raises:
        ErrorValidacion: Si la unidad no es texto o no está soportada.
    """
    if not isinstance(unidad, str) or unidad not in FACTORES_A_KG:
        raise ErrorValidacion(
            f"Unidad desconocida: {unidad}. "
            f"Unidades válidas: {list(FACTORES_A_KG.keys())}"
        )


def convertir_masa(
    valor: int | float, unidad_origen: str, unidad_destino: str
) -> float:
    """
    Convierte una masa entre unidades.

    Args:
        valor: Masa a convertir, no negativa.
        unidad_origen: Unidad del valor (kg, g, mg, lb, oz, t o slug).
        unidad_destino: Unidad a la que se convierte.

    Returns:
        La masa expresada en la unidad de destino.

    Raises:
        ErrorValidacion: Si el valor no es un número real finito, es negativo,
            si alguna unidad es desconocida o si el resultado no es finito.
    """
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ErrorValidacion(
            f"El valor de entrada debe ser un número real finito: {valor!r}"
        )

    try:
        es_finito = math.isfinite(valor)
    except OverflowError as error:
        raise ErrorValidacion(
            "El valor de entrada debe ser finito: está fuera del rango permitido"
        ) from error
    if not es_finito:
        raise ErrorValidacion(f"El valor de entrada debe ser finito: {valor}")

    if valor < 0:
        raise ErrorValidacion(
            f"La masa no puede ser negativa (valor recibido: {valor})",
        )

    _validar_unidad(unidad_origen)
    _validar_unidad(unidad_destino)

    try:
        resultado = valor * FACTORES_A_KG[unidad_origen] / FACTORES_A_KG[unidad_destino]
    except OverflowError as error:
        raise ErrorValidacion("El resultado calculado no es finito") from error

    if not math.isfinite(resultado):
        raise ErrorValidacion("El resultado calculado no es finito")

    return resultado
