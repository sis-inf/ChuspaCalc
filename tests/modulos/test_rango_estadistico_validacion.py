"""Pruebas de validación de tipos y dominio para rango_estadistico."""

import math

import pytest

from chuspacalc.modulos.estadistica.rango_estadistico import calcular_rango
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_entradas_validas_conservan_resultados():
    assert calcular_rango([1, 5, 3]) == 4
    assert calcular_rango([-2.5, 2.5]) == pytest.approx(5.0)
    assert calcular_rango([7]) == 0
    assert calcular_rango([3, 3, 3]) == 0
    assert calcular_rango([-10, -4]) == 6


def test_enteros_conservan_precision_y_tipo():
    grande = 2**60
    resultado = calcular_rango([grande, grande + 1])
    assert resultado == 1
    assert isinstance(resultado, int)


@pytest.mark.parametrize(
    "entrada", [None, "1,2,3", 5, 2.5, (1, 2, 3), {1, 2}, {"a": 1}]
)
def test_datos_que_no_son_lista_lanzan_error_validacion(entrada):
    with pytest.raises(ErrorValidacion, match="lista"):
        calcular_rango(entrada)


def test_lista_vacia_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="vacía"):
        calcular_rango([])


@pytest.mark.parametrize("posicion", [0, 1, 2])
@pytest.mark.parametrize(
    "invalido",
    [None, True, False, "12", [1], 1j, math.nan, math.inf, -math.inf, 10**400],
)
def test_elementos_no_numericos_o_no_finitos_lanzan_error_validacion(
    posicion, invalido
):
    datos = [1, 2, 3]
    datos[posicion] = invalido
    with pytest.raises(ErrorValidacion, match=rf"datos\[{posicion}\]"):
        calcular_rango(datos)


def test_resultado_desbordado_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="excede el rango"):
        calcular_rango([1e308, -1e308])
    with pytest.raises(ErrorValidacion, match="excede el rango"):
        calcular_rango([10**308, -(10**308)])


def test_no_modifica_la_lista_de_entrada():
    datos = [5, 1, 3]
    calcular_rango(datos)
    assert datos == [5, 1, 3]


def test_error_validacion_sigue_siendo_value_error():
    with pytest.raises(ValueError):
        calcular_rango([])
