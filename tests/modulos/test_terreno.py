import pytest

from chuspacalc.modulos.civil.terreno import volumen_areas_extremas
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_volumen_es_el_promedio_de_las_areas_por_la_longitud():
    resultado = volumen_areas_extremas(area_1=10, area_2=20, longitud=5)

    assert resultado == pytest.approx(75.0)


@pytest.mark.parametrize("parametro", ["area_1", "area_2"])
def test_area_negativa_lanza_error_validacion(parametro):
    valores = {"area_1": 10, "area_2": 20, "longitud": 5}
    valores[parametro] = -1
    with pytest.raises(ErrorValidacion, match=f"'{parametro}' no puede ser negativo"):
        volumen_areas_extremas(**valores)


@pytest.mark.parametrize("longitud", [0, -1])
def test_longitud_no_positiva_lanza_error_validacion(longitud):
    with pytest.raises(ErrorValidacion, match="'longitud' debe ser mayor que cero"):
        volumen_areas_extremas(10, 20, longitud)


@pytest.mark.parametrize("parametro", ["area_1", "area_2", "longitud"])
def test_parametro_nan_lanza_error_validacion(parametro):
    valores = {"area_1": 10, "area_2": 20, "longitud": 5}
    valores[parametro] = float("nan")
    with pytest.raises(ErrorValidacion, match=f"'{parametro}' debe ser finito"):
        volumen_areas_extremas(**valores)


def test_volumen_desbordado_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="fuera del rango representable"):
        volumen_areas_extremas(1e200, 1e200, 1e200)
