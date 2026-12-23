import pytest

from chuspacalc.modulos.civil.reacciones_viga import calcular_reacciones_carga_central
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_carga_central_reparte_la_mitad_en_cada_apoyo():
    resultado = calcular_reacciones_carga_central(carga=10, longitud=4)

    assert resultado == pytest.approx((5.0, 5.0))


@pytest.mark.parametrize("no_positivo", [0, -1])
@pytest.mark.parametrize("parametro", ["carga", "longitud"])
def test_parametro_no_positivo_lanza_error_validacion(parametro, no_positivo):
    valores = {"carga": 10, "longitud": 4}
    valores[parametro] = no_positivo
    with pytest.raises(ErrorValidacion, match=f"'{parametro}' debe ser mayor que cero"):
        calcular_reacciones_carga_central(**valores)


@pytest.mark.parametrize("no_finito", [float("inf"), float("nan")])
@pytest.mark.parametrize("parametro", ["carga", "longitud"])
def test_parametro_no_finito_lanza_error_validacion(parametro, no_finito):
    valores = {"carga": 10, "longitud": 4}
    valores[parametro] = no_finito
    with pytest.raises(ErrorValidacion, match=f"'{parametro}' debe ser finito"):
        calcular_reacciones_carga_central(**valores)


@pytest.mark.parametrize("invalido", ["10", None])
@pytest.mark.parametrize("parametro", ["carga", "longitud"])
def test_tipo_no_numerico_lanza_error_validacion(parametro, invalido):
    valores = {"carga": 10, "longitud": 4}
    valores[parametro] = invalido
    with pytest.raises(ErrorValidacion, match=f"'{parametro}' debe ser un número"):
        calcular_reacciones_carga_central(**valores)
