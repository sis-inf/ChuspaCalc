import pytest

from chuspacalc.modulos.matematicas.conversor_masa import convertir_masa
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


@pytest.mark.parametrize("valor", [True, False, "1", None, [1], 1 + 2j])
def test_convertir_masa_rechaza_tipos_invalidos(valor):
    with pytest.raises(ErrorValidacion):
        convertir_masa(valor, "kg", "g")


@pytest.mark.parametrize("valor", [float("nan"), float("inf"), float("-inf")])
def test_convertir_masa_rechaza_no_finitos(valor):
    with pytest.raises(ErrorValidacion, match="debe ser finito"):
        convertir_masa(valor, "kg", "g")


@pytest.mark.parametrize("valor", [10**400, 10**5000], ids=["e400", "e5000"])
def test_convertir_masa_entero_enorme_lanza_error_validacion(valor):
    with pytest.raises(ErrorValidacion, match="debe ser finito"):
        convertir_masa(valor, "kg", "g")


def test_convertir_masa_negativo_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="negativa"):
        convertir_masa(-1, "kg", "g")


@pytest.mark.parametrize("unidad", ["xx", "", None, 1, ["kg"]])
def test_convertir_masa_rechaza_unidades_invalidas(unidad):
    with pytest.raises(ErrorValidacion, match="Unidad desconocida"):
        convertir_masa(1, unidad, "g")
    with pytest.raises(ErrorValidacion, match="Unidad desconocida"):
        convertir_masa(1, "kg", unidad)


def test_convertir_masa_resultado_no_finito_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="no es finito"):
        convertir_masa(1e308, "t", "mg")


def test_convertir_masa_conserva_conversiones_validas():
    assert convertir_masa(1, "kg", "g") == pytest.approx(1000.0)
    assert convertir_masa(1, "kg", "lb") == pytest.approx(2.20462, rel=1e-4)
    assert convertir_masa(0, "kg", "g") == 0
