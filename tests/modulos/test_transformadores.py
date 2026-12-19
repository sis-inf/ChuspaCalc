"""Pruebas unitarias para calcular_transformador_monofasico."""

import math

import pytest

from chuspacalc.modulos.electrica.transformadores import calcular_transformador_monofasico


def test_calcular_transformador_monofasico_nominal():
    resultado = calcular_transformador_monofasico(240, 120, 1200)

    assert resultado["relacion_transformacion"] == pytest.approx(2.0)
    assert resultado["corriente_primaria"] == pytest.approx(5.0)
    assert resultado["corriente_secundaria"] == pytest.approx(10.0)
    assert resultado["unidad_corriente"] == "A"


@pytest.mark.parametrize(
    ("v1", "v2", "s"),
    [
        (math.inf, 120, 1200),
        (240, math.nan, 1200),
        (240, 120, math.inf),
    ],
)
def test_calcular_transformador_monofasico_rechaza_no_finitos(v1, v2, s):
    with pytest.raises(ValueError, match="finitos"):
        calcular_transformador_monofasico(v1, v2, s)


@pytest.mark.parametrize(("v1", "v2"), [(0, 120), (-240, 120), (240, 0), (240, -120)])
def test_calcular_transformador_monofasico_rechaza_voltajes_no_positivos(v1, v2):
    with pytest.raises(ValueError, match="voltajes deben ser positivos"):
        calcular_transformador_monofasico(v1, v2, 1200)


@pytest.mark.parametrize("s", [0, -100])
def test_calcular_transformador_monofasico_rechaza_potencia_no_positiva(s):
    with pytest.raises(ValueError, match="potencia aparente debe ser positiva"):
        calcular_transformador_monofasico(240, 120, s)
