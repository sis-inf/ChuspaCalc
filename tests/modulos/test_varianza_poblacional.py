import math

import pytest

from chuspacalc.modulos.estadistica.varianza_poblacional import (
    calcular_varianza_poblacional,
)


def test_varianza_poblacional_valor_conocido() -> None:
    resultado = calcular_varianza_poblacional([2, 4, 4, 4, 5, 5, 7, 9])

    assert resultado == pytest.approx(4.0)


def test_varianza_poblacional_un_solo_dato_es_cero() -> None:
    assert calcular_varianza_poblacional([7]) == pytest.approx(0.0)


def test_varianza_poblacional_tupla_igual_que_lista() -> None:
    datos = [2, 4, 4, 4, 5, 5, 7, 9]

    assert calcular_varianza_poblacional(tuple(datos)) == pytest.approx(
        calcular_varianza_poblacional(datos)
    )


def test_varianza_poblacional_lista_vacia() -> None:
    with pytest.raises(ValueError):
        calcular_varianza_poblacional([])


@pytest.mark.parametrize("valor", [math.nan, math.inf, -math.inf])
def test_varianza_poblacional_valores_no_finitos(valor: float) -> None:
    with pytest.raises(ValueError):
        calcular_varianza_poblacional([1, valor])


def test_varianza_poblacional_texto_en_lugar_de_lista() -> None:
    with pytest.raises(TypeError):
        calcular_varianza_poblacional("2, 4, 4")


@pytest.mark.parametrize("valor", ["4", True, False, None])
def test_varianza_poblacional_datos_no_numericos(valor: object) -> None:
    with pytest.raises(TypeError):
        calcular_varianza_poblacional([2, valor])


def test_varianza_poblacional_desbordamiento() -> None:
    with pytest.raises(ValueError):
        calcular_varianza_poblacional([1e308, -1e308])
