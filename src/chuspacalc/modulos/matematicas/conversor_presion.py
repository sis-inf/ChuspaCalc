import math

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

FACTORES_A_PA: dict[str, float] = {
    "Pa": 1.0,
    "kPa": 1000.0,
    "MPa": 1000000.0,
    "bar": 100000.0,
    "mbar": 100.0,
    "atm": 101325.0,
    "psi": 6894.76,
    "mmHg": 133.322,
    "torr": 133.322,
}


def _validar_unidad(unidad: object) -> None:
    """
    Comprueba que la unidad sea un texto conocido.

    Raises:
        ErrorValidacion: Si la unidad no es texto o no está soportada.
    """
    if not isinstance(unidad, str) or unidad not in FACTORES_A_PA:
        raise ErrorValidacion(
            f"Unidad desconocida: {unidad}. "
            f"Unidades válidas: {list(FACTORES_A_PA.keys())}"
        )


def convertir_presion(
    valor: int | float, unidad_origen: str, unidad_destino: str
) -> float:
    """Convierte un valor de presión entre unidades, usando Pa como base.

    Unidades disponibles: Pa, kPa, MPa, bar, mbar, atm, psi, mmHg y torr.

    Args:
        valor (int | float): Valor a convertir (mayor o igual a 0).
        unidad_origen (str): Unidad del valor de entrada.
        unidad_destino (str): Unidad a la que se convierte.

    Returns:
        float: Valor convertido a la unidad de destino.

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
        raise ErrorValidacion("El valor debe ser mayor o igual a 0")

    _validar_unidad(unidad_origen)
    _validar_unidad(unidad_destino)

    try:
        resultado = valor * FACTORES_A_PA[unidad_origen] / FACTORES_A_PA[unidad_destino]
    except OverflowError as error:
        raise ErrorValidacion("El resultado calculado no es finito") from error

    if not math.isfinite(resultado):
        raise ErrorValidacion("El resultado calculado no es finito")

    return resultado
