import math
from numbers import Real
from typing import Any

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def _validar_dimension(valor: Any, nombre: str) -> float:
    """Verifica que una dimensión sea real y finita (excluyendo bool)."""
    if isinstance(valor, bool) or not isinstance(valor, Real):
        raise ErrorValidacion(f"{nombre} debe ser un numero real finito")

    if not isinstance(valor, int) and not math.isfinite(valor):
        raise ErrorValidacion(f"{nombre} debe ser un numero real finito")

    return float(valor)


def _validar_resultado(resultado: float, descripcion: str = "El resultado") -> float:
    """Verifica que el resultado calculado sea finito."""
    if not math.isfinite(resultado):
        raise ErrorValidacion(f"{descripcion} calculado no es finito")
    return float(resultado)


def perimetro_circulo(radio: float) -> float:
    r = _validar_dimension(radio, "radio")

    if r <= 0:
        raise ErrorValidacion("El radio debe ser mayor que cero")

    return _validar_resultado(2.0 * math.pi * r, "El perímetro del círculo")


def perimetro_cuadrado(lado: float) -> float:
    l = _validar_dimension(lado, "lado")

    if l <= 0:
        raise ErrorValidacion("El lado debe ser mayor que cero")

    return _validar_resultado(4.0 * l, "El perímetro del cuadrado")


def perimetro_rectangulo(largo: float, ancho: float) -> float:
    l = _validar_dimension(largo, "largo")
    a = _validar_dimension(ancho, "ancho")

    if l <= 0 or a <= 0:
        raise ErrorValidacion("Las dimensiones deben ser mayores que cero")

    return _validar_resultado(2.0 * (l + a), "El perímetro del rectángulo")


def perimetro_triangulo(a: float, b: float, c: float) -> float:
    lado_a = _validar_dimension(a, "a")
    lado_b = _validar_dimension(b, "b")
    lado_c = _validar_dimension(c, "c")

    if lado_a <= 0 or lado_b <= 0 or lado_c <= 0:
        raise ErrorValidacion("Los lados deben ser mayores que cero")

    if (
        lado_a + lado_b <= lado_c
        or lado_a + lado_c <= lado_b
        or lado_b + lado_c <= lado_a
    ):
        raise ErrorValidacion("El triángulo no cumple la desigualdad triangular")

    return _validar_resultado(
        lado_a + lado_b + lado_c, "El perímetro del triángulo"
    )


def perimetro_hexagono_regular(lado: float) -> float:
    l = _validar_dimension(lado, "lado")

    if l <= 0:
        raise ErrorValidacion("El lado debe ser mayor que cero")

    return _validar_resultado(6.0 * l, "El perímetro del hexágono regular")


def perimetro_poligono_regular(n_lados: int, longitud_lado: float) -> float:
    if isinstance(n_lados, bool) or not isinstance(n_lados, int):
        raise ErrorValidacion("El numero de lados debe ser un entero")

    if n_lados < 3:
        raise ErrorValidacion("El polígono debe tener al menos 3 lados")

    l = _validar_dimension(longitud_lado, "longitud_lado")

    if l <= 0:
        raise ErrorValidacion("El lado debe ser mayor que cero")

    return _validar_resultado(
        float(n_lados) * l, "El perímetro del polígono regular"
    )


def perimetro_trapecio(
    lado_a: float, lado_b: float, lado_c: float, lado_d: float
) -> float:
    a = _validar_dimension(lado_a, "lado_a")
    b = _validar_dimension(lado_b, "lado_b")
    c = _validar_dimension(lado_c, "lado_c")
    d = _validar_dimension(lado_d, "lado_d")

    if a <= 0 or b <= 0 or c <= 0 or d <= 0:
        raise ErrorValidacion("Los lados deben ser mayores que cero")

    return _validar_resultado(a + b + c + d, "El perímetro del trapecio")