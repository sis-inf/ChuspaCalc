"""Pruebas unitarias para calcular_volumen_excavacion."""

import pytest

from chuspacalc.modulos.civil.volumen_excavacion import calcular_volumen_excavacion
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_calcular_volumen_excavacion_nominal():
    assert calcular_volumen_excavacion(10, 2, 1.5) == pytest.approx(30.0)


@pytest.mark.parametrize("invalido", [0, -1, float("nan")])
def test_calcular_volumen_excavacion_rechaza_longitud_invalida(invalido):
    with pytest.raises(ErrorValidacion):
        calcular_volumen_excavacion(invalido, 2, 1.5)


@pytest.mark.parametrize("invalido", [0, -1, float("nan")])
def test_calcular_volumen_excavacion_rechaza_ancho_invalido(invalido):
    with pytest.raises(ErrorValidacion):
        calcular_volumen_excavacion(10, invalido, 1.5)


@pytest.mark.parametrize("invalido", [0, -1, float("nan")])
def test_calcular_volumen_excavacion_rechaza_profundidad_invalida(invalido):
    with pytest.raises(ErrorValidacion):
        calcular_volumen_excavacion(10, 2, invalido)


def test_calcular_volumen_excavacion_rechaza_desbordamiento():
    with pytest.raises(ErrorValidacion):
        calcular_volumen_excavacion(1e200, 1e200, 1e200)
