import pytest

from chuspacalc.math.stats import (
    calcular_desviacion_estandar,
    calcular_media,
    calcular_mediana,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

FUNCIONES = [
    calcular_media,
    calcular_mediana,
    calcular_desviacion_estandar,
]


@pytest.mark.parametrize("funcion", FUNCIONES)
@pytest.mark.parametrize(
    "datos",
    [
        None,
        [],
        10,
        True,
        "123",
        b"123",
        {"a": 1, "b": 2},
        [[1, 2], [3, 4]],
        [1, "2"],
        [1, None],
        [1, True],
        [1, float("nan")],
        [1, float("inf")],
        [1, float("-inf")],
        [1, 10**400],
    ],
)
def test_rechaza_entradas_invalidas(funcion, datos) -> None:
    with pytest.raises(ErrorValidacion):
        funcion(datos)


def test_desviacion_con_un_dato() -> None:
    with pytest.raises(ErrorValidacion, match="al menos dos"):
        calcular_desviacion_estandar([5])


def test_media_un_dato() -> None:
    assert calcular_media([5]) == 5.0


def test_mediana_un_dato() -> None:
    assert calcular_mediana([5]) == 5.0


def test_mediana_cantidad_par() -> None:
    assert calcular_mediana([1, 4, 2, 3]) == 2.5


def test_media_con_negativos() -> None:
    assert calcular_media([-5, 0, 5]) == 0.0


def test_desviacion_datos_iguales() -> None:
    assert calcular_desviacion_estandar([5, 5, 5]) == 0.0


def test_acepta_tupla() -> None:
    assert calcular_media((1, 2, 3)) == 2.0


def test_mediana_valores_grandes() -> None:
    assert calcular_mediana([1e308, 1e308]) == 1e308


def test_desviacion_fuera_de_rango() -> None:
    with pytest.raises(ErrorValidacion):
        calcular_desviacion_estandar([-1.7e308, 1.7e308])


def test_conserva_precision_enteros_grandes() -> None:
    resultado = calcular_desviacion_estandar(
        [2**53, 2**53 + 1]
    )

    assert resultado == pytest.approx(0.7071067811865476)
