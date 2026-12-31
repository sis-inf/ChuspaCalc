import math

import pytest

from chuspacalc.modulos.electricidad.potencia_electrica import calcular_potencia
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_potencia_voltaje_por_corriente() -> None:
    assert calcular_potencia(12, 2) == pytest.approx(24)


def test_potencia_corriente_cero_es_cero() -> None:
    assert calcular_potencia(12, 0) == pytest.approx(0)


def test_potencia_voltaje_negativo_es_negativa() -> None:
    assert calcular_potencia(-12, 2) == pytest.approx(-24)


@pytest.mark.parametrize("valor", [True, "12", None, math.nan, math.inf, -math.inf])
def test_potencia_voltaje_invalido(valor: object) -> None:
    with pytest.raises(ErrorValidacion):
        calcular_potencia(valor, 2)


@pytest.mark.parametrize("valor", [True, "2", None, math.nan, math.inf, -math.inf])
def test_potencia_corriente_invalida(valor: object) -> None:
    with pytest.raises(ErrorValidacion):
        calcular_potencia(12, valor)


def test_potencia_resultado_no_finito() -> None:
    with pytest.raises(ErrorValidacion):
        calcular_potencia(1e200, 1e200)


def test_potencia_voltaje_fuera_de_rango() -> None:
    with pytest.raises(ErrorValidacion):
        calcular_potencia(10**400, 2)
