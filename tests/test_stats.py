import math

import pytest

from chuspacalc.math.stats import (
    calcular_desviacion_estandar,
    calcular_media,
    calcular_mediana,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_calcular_media():
    numeros = [1, 2, 3, 4, 5]

    assert calcular_media(numeros) == 3.0


def test_calcular_mediana():
    numeros = [1, 2, 3, 4, 5]

    assert calcular_mediana(numeros) == 3.0


def test_calcular_desviacion_estandar():
    numeros = [1, 2, 3, 4, 5]

    assert math.isclose(
        calcular_desviacion_estandar(numeros),
        1.5811388300841898,
        rel_tol=1e-9,
    )


@pytest.mark.parametrize(
    "funcion",
    [calcular_media, calcular_mediana, calcular_desviacion_estandar],
)
def test_funciones_lista_vacia(funcion):
    with pytest.raises(ErrorValidacion):
        funcion([])


@pytest.mark.parametrize(
    "funcion",
    [calcular_media, calcular_mediana, calcular_desviacion_estandar],
)
@pytest.mark.parametrize("numeros", [None, "123", 123, {}, object()])
def test_funciones_entrada_invalida(funcion, numeros):
    with pytest.raises(ErrorValidacion):
        funcion(numeros)


@pytest.mark.parametrize(
    "funcion",
    [calcular_media, calcular_mediana, calcular_desviacion_estandar],
)
@pytest.mark.parametrize(
    "valor",
    ["texto", None, True, False, object()],
)
def test_funciones_elementos_invalidos(funcion, valor):
    with pytest.raises(ErrorValidacion):
        funcion([1, valor, 3])


@pytest.mark.parametrize(
    "valor",
    [float("nan"), float("inf"), float("-inf"), 10**400],
)
@pytest.mark.parametrize(
    "funcion",
    [calcular_media, calcular_mediana, calcular_desviacion_estandar],
)
def test_funciones_valores_no_finitos(funcion, valor):
    with pytest.raises(ErrorValidacion):
        funcion([1, valor, 3])


def test_calcular_desviacion_estandar_un_solo_elemento():
    with pytest.raises(ErrorValidacion):
        calcular_desviacion_estandar([5])


def test_calcular_media_tupla():
    assert calcular_media((1, 2, 3)) == 2.0


def test_calcular_mediana_tupla():
    assert calcular_mediana((1, 2, 3)) == 2.0


def test_calcular_desviacion_estandar_tupla():
    assert math.isclose(
        calcular_desviacion_estandar((1, 2, 3)),
        1.0,
        rel_tol=1e-9,
    )
