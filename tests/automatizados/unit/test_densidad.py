import pytest

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion
from chuspacalc.modulos.mecanica.densidad import calcular_densidad


@pytest.mark.parametrize("masa", [0, 0.0, -0.0])
def test_densidad_rechaza_masa_cero(masa):
    with pytest.raises(ErrorValidacion) as error:
        calcular_densidad(masa, 2)

    assert str(error.value) == "La masa debe ser positiva."


def test_densidad_rechaza_masa_negativa():
    with pytest.raises(ErrorValidacion) as error:
        calcular_densidad(-1, 2)

    assert str(error.value) == "La masa no puede ser negativa."


def test_densidad_con_masa_y_volumen_positivos():
    assert calcular_densidad(10, 2) == 5
