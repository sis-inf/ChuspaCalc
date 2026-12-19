"""Pruebas unitarias para calcular_media_ponderada."""

import math

import pytest

from chuspacalc.modulos.estadistica.media_ponderada import calcular_media_ponderada


def test_calcular_media_ponderada_listas_y_tuplas():
    assert calcular_media_ponderada([80, 90, 100], [1, 2, 1]) == pytest.approx(90.0)
    assert calcular_media_ponderada((10.0, 20.0), (0.0, 3.0)) == pytest.approx(20.0)


@pytest.mark.parametrize(
    ("valores", "pesos"),
    [
        ("123", [1, 2, 3]),
        ([1, 2], "12"),
        ([True, 2], [1, 1]),
        ([1, 2], [False, 1]),
        (["x", 2], [1, 1]),
        ([1, 2], [1, "y"]),
    ],
)
def test_calcular_media_ponderada_rechaza_tipos_invalidos(valores, pesos):
    with pytest.raises(TypeError):
        calcular_media_ponderada(valores, pesos)


@pytest.mark.parametrize(
    ("valores", "pesos"),
    [
        ([], []),
        ([1], []),
        ([1, 2], [1]),
        ([math.inf, 1], [1, 1]),
        ([math.nan, 1], [1, 1]),
        ([1, 2], [math.inf, 1]),
        ([1, 2], [math.nan, 1]),
        ([1, 2], [-1, 2]),
        ([1, 2], [0, 0]),
    ],
)
def test_calcular_media_ponderada_rechaza_valores_invalidos(valores, pesos):
    with pytest.raises(ValueError):
        calcular_media_ponderada(valores, pesos)
