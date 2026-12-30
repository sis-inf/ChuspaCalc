import pytest

from chuspacalc.modulos.matematicas.conversor_presion import convertir_presion
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


@pytest.mark.parametrize("valor", [True, False, "1", None, [1], 1 + 2j])
def test_convertir_presion_rechaza_tipos_invalidos(valor):
    with pytest.raises(ErrorValidacion):
        convertir_presion(valor, "Pa", "kPa")


@pytest.mark.parametrize("valor", [float("nan"), float("inf"), float("-inf")])
def test_convertir_presion_rechaza_no_finitos(valor):
    with pytest.raises(ErrorValidacion, match="debe ser finito"):
        convertir_presion(valor, "Pa", "kPa")


@pytest.mark.parametrize("valor", [10**400, 10**5000], ids=["e400", "e5000"])
def test_convertir_presion_entero_enorme_lanza_error_validacion(valor):
    with pytest.raises(ErrorValidacion, match="debe ser finito"):
        convertir_presion(valor, "Pa", "kPa")


def test_convertir_presion_negativa_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="mayor o igual a 0"):
        convertir_presion(-1, "Pa", "kPa")


@pytest.mark.parametrize("unidad", ["xx", "", None, 1, ["Pa"]])
def test_convertir_presion_rechaza_unidades_invalidas(unidad):
    with pytest.raises(ErrorValidacion, match="Unidad desconocida"):
        convertir_presion(1, unidad, "kPa")
    with pytest.raises(ErrorValidacion, match="Unidad desconocida"):
        convertir_presion(1, "Pa", unidad)


def test_convertir_presion_resultado_no_finito_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="no es finito"):
        convertir_presion(1e308, "MPa", "mbar")


def test_convertir_presion_conserva_conversiones_validas():
    assert convertir_presion(1, "atm", "Pa") == pytest.approx(101325.0)
    assert convertir_presion(1, "bar", "kPa") == pytest.approx(100.0)
    assert convertir_presion(0, "Pa", "kPa") == 0
