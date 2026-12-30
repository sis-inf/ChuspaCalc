"""
Pruebas unitarias para media_ponderada.py.
"""

import math

import pytest

from chuspacalc.modulos.estadistica.media_ponderada import calcular_media_ponderada


# ---------------------------------------------------------------------------
# Caso normal
# ---------------------------------------------------------------------------


def test_media_ponderada_caso_basico():
    assert calcular_media_ponderada([80, 90, 100], [1, 2, 1]) == pytest.approx(90.0)


def test_media_ponderada_un_solo_valor():
    assert calcular_media_ponderada([42], [3]) == pytest.approx(42.0)


def test_media_ponderada_tupla_como_entrada():
    assert calcular_media_ponderada((1.0, 2.0), (1.0, 1.0)) == pytest.approx(1.5)


def test_media_ponderada_pesos_iguales_equivalen_a_media_simple():
    assert calcular_media_ponderada([10, 20, 30], [1, 1, 1]) == pytest.approx(20.0)


def test_media_ponderada_valores_negativos_validos():
    assert calcular_media_ponderada([-10, 10], [1, 3]) == pytest.approx(5.0)


def test_media_ponderada_retorna_float():
    assert isinstance(calcular_media_ponderada([1, 2], [1, 1]), float)


def test_media_ponderada_valores_extremos_no_desbordan():
    assert calcular_media_ponderada([1e300, 1e300], [1e300, 1e300]) == pytest.approx(1e300)


# ---------------------------------------------------------------------------
# TypeError: contenedores invalidos
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("valores", [None, "abc", 42, {"a": 1}, {1, 2}])
def test_typeerror_valores_no_lista_o_tupla(valores):
    with pytest.raises(TypeError):
        calcular_media_ponderada(valores, [1])


@pytest.mark.parametrize("pesos", [None, "abc", 42, {"a": 1}, {1, 2}])
def test_typeerror_pesos_no_lista_o_tupla(pesos):
    with pytest.raises(TypeError):
        calcular_media_ponderada([1], pesos)


@pytest.mark.parametrize("valor", ["10", None, True, False, [1]])
def test_typeerror_valores_elementos_no_numericos(valor):
    with pytest.raises(TypeError):
        calcular_media_ponderada([valor], [1])


@pytest.mark.parametrize("peso", ["2", None, True, False, [2]])
def test_typeerror_pesos_elementos_no_numericos(peso):
    with pytest.raises(TypeError):
        calcular_media_ponderada([1], [peso])


# ---------------------------------------------------------------------------
# ValueError: dominio invalido
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "valores, pesos",
    [
        ([], []),
        ([1, 2], []),
        ([], [1, 2]),
    ],
)
def test_valueerror_listas_vacias(valores, pesos):
    with pytest.raises(ValueError):
        calcular_media_ponderada(valores, pesos)


@pytest.mark.parametrize(
    "valores, pesos",
    [
        ([1, 2, 3], [1, 2]),
        ([1, 2], [1, 2, 3]),
    ],
)
def test_valueerror_longitudes_distintas(valores, pesos):
    with pytest.raises(ValueError):
        calcular_media_ponderada(valores, pesos)


@pytest.mark.parametrize("valor", [float("nan"), float("inf"), float("-inf")])
def test_valueerror_valores_no_finitos(valor):
    with pytest.raises(ValueError):
        calcular_media_ponderada([valor], [1])


@pytest.mark.parametrize("peso", [float("nan"), float("inf"), float("-inf")])
def test_valueerror_pesos_no_finitos(peso):
    with pytest.raises(ValueError):
        calcular_media_ponderada([1], [peso])


@pytest.mark.parametrize(
    "pesos",
    [
        [-1],
        [1, -2, 1],
        [-0.5],
    ],
)
def test_valueerror_pesos_negativos(pesos):
    with pytest.raises(ValueError):
        calcular_media_ponderada([1] * len(pesos), pesos)


@pytest.mark.parametrize(
    "pesos",
    [
        [0, 0],
        [0],
    ],
)
def test_valueerror_suma_pesos_cero(pesos):
    with pytest.raises(ValueError):
        calcular_media_ponderada([1, 2], pesos)


def test_media_ponderada_valores_enormes_calculo_exacto():
    # La aritmética racional exacta soporta magnitudes extremas sin overflow.
    assert calcular_media_ponderada([1e300, 1e300], [1e300, 1e300]) == pytest.approx(1e300)
