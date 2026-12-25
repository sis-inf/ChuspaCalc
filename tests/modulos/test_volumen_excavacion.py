import pytest

from chuspacalc.modulos.civil.volumen_excavacion import (
    calcular_volumen_excavacion,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_calcular_volumen_excavacion_caso_normal() -> None:
    assert calcular_volumen_excavacion(10, 2, 1.5) == 30.0


@pytest.mark.parametrize(
    ("argumento", "valor"),
    [
        ("longitud", 0),
        ("longitud", -1),
        ("longitud", float("nan")),
        ("longitud", float("inf")),
        ("longitud", float("-inf")),
        ("ancho", 0),
        ("ancho", -1),
        ("ancho", float("nan")),
        ("ancho", float("inf")),
        ("ancho", float("-inf")),
        ("profundidad", 0),
        ("profundidad", -1),
        ("profundidad", float("nan")),
        ("profundidad", float("inf")),
        ("profundidad", float("-inf")),
    ],
)
def test_calcular_volumen_excavacion_rechaza_dimensiones_invalidas(
    argumento, valor
) -> None:
    dimensiones = {
        "longitud": 10,
        "ancho": 2,
        "profundidad": 1.5,
    }
    dimensiones[argumento] = valor

    with pytest.raises(ErrorValidacion):
        calcular_volumen_excavacion(**dimensiones)


def test_calcular_volumen_excavacion_rechaza_desbordamiento() -> None:
    with pytest.raises(ErrorValidacion):
        calcular_volumen_excavacion(1e200, 1e200, 1e200)
