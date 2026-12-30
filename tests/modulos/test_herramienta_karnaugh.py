import pytest

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion
from chuspacalc.modulos.sistemas.herramienta_karnaugh import (
    parsear_minterms,
    validar_num_variables,
)


def test_minterms_validos():
    assert parsear_minterms("0, 1, 3", 3) == [0, 1, 3]


def test_minterm_no_numerico():
    with pytest.raises(ErrorValidacion):
        parsear_minterms("0,a,3", 3)


def test_minterm_fuera_de_rango():
    with pytest.raises(ErrorValidacion):
        parsear_minterms("0,8", 3)


def test_minterms_vacios():
    with pytest.raises(ErrorValidacion):
        parsear_minterms("  ,  ", 3)


@pytest.mark.parametrize("valor", [1, 5, True, 2.5, "3"])
def test_num_variables_invalido(valor):
    with pytest.raises(ErrorValidacion):
        validar_num_variables(valor)
