"""Pruebas de validación de tipos y dominio para herramienta_divisor_tension."""

import math

import pytest

from chuspacalc.modulos.electrica.herramienta_divisor_tension import (
    calcular_r1,
    calcular_r2,
    calcular_vout,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

CASOS = [
    (calcular_vout, {"vin": 12, "r1": 1000, "r2": 2000}),
    (calcular_r2, {"vin": 12, "vout": 5, "r1": 1000}),
    (calcular_r1, {"vin": 9, "vout": 3, "r2": 1000}),
]
NOMBRES = {
    "vin": "V_in",
    "vout": "V_out",
    "r1": "r1",
    "r2": "r2",
}


def test_entradas_validas_conservan_resultados():
    assert calcular_vout(12, 1000, 2000) == pytest.approx(8.0)
    assert calcular_r2(12, 5, 1000) == pytest.approx(5000 / 7)
    assert calcular_r1(9, 3, 1000) == pytest.approx(2000.0)
    assert calcular_vout(0, 1000, 2000) == 0


@pytest.mark.parametrize("funcion, base", CASOS)
@pytest.mark.parametrize("indice", [0, 1, 2])
@pytest.mark.parametrize(
    "invalido",
    [None, True, False, "12", [1], 1j, math.nan, math.inf, -math.inf, 10**400],
)
def test_entradas_no_numericas_o_no_finitas_lanzan_error_validacion(
    funcion, base, indice, invalido
):
    parametros = dict(base)
    clave = list(parametros)[indice]
    parametros[clave] = invalido
    with pytest.raises(ErrorValidacion, match=NOMBRES[clave]):
        funcion(**parametros)


def test_errores_de_dominio_son_error_validacion_con_mensaje():
    with pytest.raises(ErrorValidacion, match="r1 debe ser positivo"):
        calcular_vout(12, 0, 2000)
    with pytest.raises(ErrorValidacion, match="r1 debe ser positivo"):
        calcular_r2(12, 5, -1)
    with pytest.raises(ErrorValidacion, match="V_in debe ser mayor que V_out"):
        calcular_r2(12, 12, 1000)
    with pytest.raises(ErrorValidacion, match="r2 debe ser positivo"):
        calcular_r1(12, 5, 0)
    with pytest.raises(ErrorValidacion, match="V_out debe ser mayor que cero"):
        calcular_r1(12, 0, 1000)
    with pytest.raises(ErrorValidacion, match="V_out no puede ser mayor"):
        calcular_r1(5, 12, 1000)


def test_resultado_representable_evade_desbordamiento_intermedio():
    assert calcular_vout(1e308, 1e-308, 1e8) == pytest.approx(1e308)


def test_resultado_desbordado_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="excede el rango"):
        calcular_r1(1e308, 1e-300, 1e308)


def test_error_validacion_sigue_siendo_value_error():
    with pytest.raises(ValueError):
        calcular_vout(12, 0, 0)
