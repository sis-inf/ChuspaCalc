"""Pruebas de validación de tipos para minimo_comun_multiplo."""

import math

import pytest

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion
from chuspacalc.modulos.matematicas.minimo_comun_multiplo import calcular_mcm


@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (4, 6, 12),
        (-4, 6, 12),
        (4, -6, 12),
        (-4, -6, 12),
        (0, 5, 0),
        (5, 0, 0),
        (0, 0, 0),
        (7, 7, 7),
        (1, 13, 13),
        (21, 6, 42),
    ],
)
def test_entradas_validas_conservan_resultados(a, b, esperado):
    resultado = calcular_mcm(a, b)
    assert resultado == esperado
    assert isinstance(resultado, int)


def test_enteros_grandes_conservan_precision():
    grande = 10**400
    assert calcular_mcm(grande, grande) == grande
    assert calcular_mcm(grande, 3) == 3 * grande


@pytest.mark.parametrize("posicion", [0, 1])
@pytest.mark.parametrize(
    "invalido",
    [
        None,
        True,
        False,
        "12",
        [1],
        1j,
        2.5,
        4.0,
        math.nan,
        math.inf,
        -math.inf,
    ],
)
def test_argumentos_no_enteros_lanzan_error_validacion(posicion, invalido):
    argumentos = [4, 6]
    argumentos[posicion] = invalido
    nombre = ["a", "b"][posicion]
    with pytest.raises(ErrorValidacion, match=rf"'{nombre}'"):
        calcular_mcm(*argumentos)


def test_mensaje_es_descriptivo():
    with pytest.raises(ErrorValidacion, match="numeros enteros"):
        calcular_mcm("x", 3)


def test_error_validacion_sigue_siendo_value_error():
    with pytest.raises(ValueError):
        calcular_mcm(None, 3)
