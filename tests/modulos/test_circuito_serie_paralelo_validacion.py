"""Regresiones de tipos, dominio y límites de representación de circuitos."""

import math
import sys
from fractions import Fraction

import pytest

from chuspacalc.modulos.electrica.circuito_serie_paralelo import (
    capacitancia_paralelo,
    capacitancia_serie,
    resistencia_paralelo,
    resistencia_serie,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

FUNCIONES = [
    resistencia_serie,
    resistencia_paralelo,
    capacitancia_paralelo,
    capacitancia_serie,
]
SUMAS = [resistencia_serie, capacitancia_paralelo]
INVERSAS = [resistencia_paralelo, capacitancia_serie]


@pytest.mark.parametrize("funcion", FUNCIONES)
@pytest.mark.parametrize("argumentos", [(), (1,)])
def test_rechaza_menos_de_dos_componentes(funcion, argumentos):
    with pytest.raises(ErrorValidacion, match="al menos 2"):
        funcion(*argumentos)


@pytest.mark.parametrize("funcion", FUNCIONES)
@pytest.mark.parametrize(
    "valor",
    [None, True, False, "10", 1j, {}, [], float("nan"), math.inf, -math.inf, 0, -1],
)
@pytest.mark.parametrize("posicion", [0, 1])
def test_rechaza_componentes_invalidos_con_posicion(funcion, valor, posicion):
    argumentos = [10, 20]
    argumentos[posicion] = valor
    with pytest.raises(ErrorValidacion, match=str(posicion + 1)):
        funcion(*argumentos)


@pytest.mark.parametrize("funcion", FUNCIONES)
def test_entero_fuera_de_rango_lanza_error_validacion(funcion):
    with pytest.raises(ErrorValidacion):
        funcion(10**1000, 1)


@pytest.mark.parametrize("funcion", [resistencia_serie, resistencia_paralelo])
@pytest.mark.parametrize("contenedor", [list, tuple])
def test_conserva_resistencias_en_lista_o_tupla(funcion, contenedor):
    assert funcion(contenedor([10, 20])) == funcion(10, 20)


@pytest.mark.parametrize("funcion", [resistencia_serie, resistencia_paralelo])
@pytest.mark.parametrize("valores", [[], [1], [1, True], [1, "2"], [1, math.nan]])
def test_valida_tambien_las_resistencias_del_contenedor(funcion, valores):
    with pytest.raises(ErrorValidacion):
        funcion(valores)


@pytest.mark.parametrize("funcion", [capacitancia_serie, capacitancia_paralelo])
def test_capacitancias_conservan_el_contrato_de_argumentos_separados(funcion):
    with pytest.raises(ErrorValidacion):
        funcion([1, 2])


@pytest.mark.parametrize("funcion", SUMAS)
def test_suma_rechaza_resultados_fuera_de_rango(funcion):
    with pytest.raises(ErrorValidacion):
        funcion(sys.float_info.max, sys.float_info.max)


@pytest.mark.parametrize("funcion", SUMAS)
@pytest.mark.parametrize("valores", [(1, 2, 3), (1e16, 1, 1), (5e-324, 5e-324)])
def test_suma_coincide_con_referencia_racional(funcion, valores):
    esperado = float(sum(map(Fraction, valores)))
    assert funcion(*valores) == esperado


@pytest.mark.parametrize("funcion", INVERSAS)
@pytest.mark.parametrize(
    "valores",
    [
        (10.0, 20.0),
        (1e-308, 1e-308),
        (1e308, 1e308),
        (sys.float_info.max, sys.float_info.max),
        (5e-324, 1.0),
        (1e-308, 1e308),
        (1e-200, 2e-200, 3e-200),
    ],
)
def test_inversa_conserva_resultados_extremos_representables(funcion, valores):
    esperado = float(1 / sum(1 / Fraction(valor) for valor in valores))
    resultado = funcion(*valores)
    assert math.isfinite(resultado) and resultado > 0
    assert resultado == pytest.approx(esperado, rel=1e-14, abs=0)


@pytest.mark.parametrize("funcion", INVERSAS)
def test_inversa_rechaza_resultado_redondeado_a_cero(funcion):
    with pytest.raises(ErrorValidacion, match="representable"):
        funcion(5e-324, 5e-324)


@pytest.mark.parametrize("funcion", SUMAS)
def test_retorno_valido_es_float(funcion):
    assert isinstance(funcion(1, 2), float)
