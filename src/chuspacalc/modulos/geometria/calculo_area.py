import math
from collections.abc import Callable
from numbers import Real

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def _validar_dimension(valor: object, nombre: str) -> None:
    """Verifica que una dimensión sea real, finita y positiva."""
    if isinstance(valor, bool) or not isinstance(valor, Real):
        raise ErrorValidacion(f"{nombre} debe ser un numero real finito")

    try:
        es_finito = isinstance(valor, int) or math.isfinite(valor)
    except OverflowError as error:
        raise ErrorValidacion(f"{nombre} excede el rango numerico") from error

    if not es_finito:
        raise ErrorValidacion(f"{nombre} debe ser un numero real finito")


def _calcular_area(formula: Callable[[], float]) -> float:
    """Evalúa una fórmula y rechaza áreas fuera del rango numérico."""
    try:
        area = formula()
        es_finita = isinstance(area, int) or math.isfinite(area)
    except OverflowError as error:
        raise ErrorValidacion("El area excede el rango numerico") from error

    if not es_finita:
        raise ErrorValidacion("El area excede el rango numerico")

    return area


def area_triangulo(base: float, altura: float) -> float:
    _validar_dimension(base, "base")
    _validar_dimension(altura, "altura")

    if base <= 0 or altura <= 0:
        raise ErrorValidacion("La base y la altura deben ser mayores que cero")

    return _calcular_area(lambda: (base * altura) / 2)


def area_circulo(radio: float) -> float:
    _validar_dimension(radio, "radio")

    if radio <= 0:
        raise ErrorValidacion("El radio debe ser mayor que cero")

    return _calcular_area(lambda: 3.1416 * (radio**2))


def area_rectangulo(base: float, altura: float) -> float:
    _validar_dimension(base, "base")
    _validar_dimension(altura, "altura")

    if base <= 0 or altura <= 0:
        raise ErrorValidacion("La base y la altura deben ser mayores que cero")

    return _calcular_area(lambda: base * altura)


def area_trapecio(base_mayor: float, base_menor: float, altura: float) -> float:
    """Calcula el área de un trapecio con dimensiones reales positivas."""
    _validar_dimension(base_mayor, "base_mayor")
    _validar_dimension(base_menor, "base_menor")
    _validar_dimension(altura, "altura")

    if base_mayor <= 0 or base_menor <= 0 or altura <= 0:
        raise ErrorValidacion("Las bases y la altura deben ser mayores que cero")

    return _calcular_area(lambda: ((base_mayor + base_menor) * altura) / 2)
