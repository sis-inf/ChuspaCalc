import pytest

from chuspacalc.modulos.matematicas.discriminante import calcular_discriminante
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_discriminante_casos_validos():
    assert calcular_discriminante(1, 2, 1) == 0
    assert calcular_discriminante(1, -3, 2) == 1
    assert calcular_discriminante(1.5, 2.0, 0.5) == pytest.approx(1.0)


@pytest.mark.parametrize("invalido", [True, "2", None, [1], 1 + 2j])
@pytest.mark.parametrize("posicion", range(3))
def test_discriminante_rechaza_tipos_invalidos(posicion, invalido):
    datos = [1, 2, 1]
    datos[posicion] = invalido

    with pytest.raises(ErrorValidacion):
        calcular_discriminante(*datos)


@pytest.mark.parametrize("no_finito", [float("nan"), float("inf"), float("-inf")])
@pytest.mark.parametrize("posicion", range(3))
def test_discriminante_rechaza_no_finitos(posicion, no_finito):
    datos = [1, 2, 1]
    datos[posicion] = no_finito

    with pytest.raises(ErrorValidacion):
        calcular_discriminante(*datos)


def test_discriminante_con_a_cero_lanza_error_validacion():
    with pytest.raises(ErrorValidacion):
        calcular_discriminante(0, 2, 1)


def test_discriminante_con_desbordamiento_lanza_error_validacion():
    with pytest.raises(ErrorValidacion):
        calcular_discriminante(1, 1e200, 1)
    with pytest.raises(ErrorValidacion):
        calcular_discriminante(1e200, 1, 1e200)


def test_discriminante_acepta_enteros_muy_grandes():
    assert calcular_discriminante(1, 10**400, 0) == 10**800
