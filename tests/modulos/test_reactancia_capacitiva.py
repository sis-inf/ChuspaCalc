import math

import pytest

from chuspacalc.modulos.electricidad.reactancia_capacitiva import (
    calcular_reactancia_capacitiva,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_reactancia_valor_conocido():
    resultado = calcular_reactancia_capacitiva(50, 1e-6)

    assert resultado == pytest.approx(3183.0988618379067)


def test_reactancia_coincide_con_la_formula():
    resultado = calcular_reactancia_capacitiva(1000, 1e-7)

    assert resultado == pytest.approx(1 / (2 * math.pi * 1000 * 1e-7))


@pytest.mark.parametrize("valor", ["50", None, True, [50], 1 + 2j])
def test_frecuencia_no_numerica_lanza_error_validacion(valor):
    with pytest.raises(ErrorValidacion, match="deben ser números"):
        calcular_reactancia_capacitiva(valor, 1e-6)


@pytest.mark.parametrize("valor", ["1e-6", None, False, [1e-6], 1 + 2j])
def test_capacitancia_no_numerica_lanza_error_validacion(valor):
    with pytest.raises(ErrorValidacion, match="deben ser números"):
        calcular_reactancia_capacitiva(50, valor)


@pytest.mark.parametrize("valor", [0, -1, -50.5])
def test_valores_no_positivos_lanzan_error_validacion(valor):
    with pytest.raises(ErrorValidacion, match="mayores que cero"):
        calcular_reactancia_capacitiva(valor, 1e-6)
    with pytest.raises(ErrorValidacion, match="mayores que cero"):
        calcular_reactancia_capacitiva(50, valor)


@pytest.mark.parametrize("valor", [math.nan, math.inf, -math.inf])
def test_valores_no_finitos_lanzan_error_validacion(valor):
    with pytest.raises(ErrorValidacion, match="finitos"):
        calcular_reactancia_capacitiva(valor, 1e-6)
    with pytest.raises(ErrorValidacion, match="finitos"):
        calcular_reactancia_capacitiva(50, valor)


def test_entero_demasiado_grande_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="finitos"):
        calcular_reactancia_capacitiva(10**400, 1e-6)


def test_denominador_desbordado_lanza_error_validacion():
    with pytest.raises(ErrorValidacion):
        calcular_reactancia_capacitiva(1e308, 1e308)


def test_resultado_desbordado_lanza_error_validacion():
    with pytest.raises(ErrorValidacion):
        calcular_reactancia_capacitiva(1e-200, 1e-200)


def test_error_validacion_es_value_error():
    with pytest.raises(ValueError):
        calcular_reactancia_capacitiva(0, 1e-6)
