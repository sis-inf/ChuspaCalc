import pytest

from chuspacalc.modulos.electrica.caida_tension import calcular_caida
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

PARAMETROS = {
    "longitud": 100,
    "corriente": 15,
    "seccion": 4,
    "tension": 220,
    "factor_potencia": 1.0,
}


@pytest.mark.parametrize("parametro", list(PARAMETROS))
@pytest.mark.parametrize(
    "valor",
    ["10", None, True, False, float("nan"),
     float("inf"), float("-inf"), 10**400],
)
def test_rechaza_valores_invalidos(parametro: str, valor: object) -> None:
    argumentos = {**PARAMETROS, parametro: valor}

    with pytest.raises(ErrorValidacion, match=parametro):
        calcular_caida(**argumentos)


@pytest.mark.parametrize(
    "parametro", ["longitud", "corriente", "seccion", "tension"]
)
@pytest.mark.parametrize("valor", [0, -1])
def test_rechaza_no_positivos(parametro: str, valor: float) -> None:
    argumentos = {**PARAMETROS, parametro: valor}

    with pytest.raises(ErrorValidacion, match=parametro):
        calcular_caida(**argumentos)


@pytest.mark.parametrize("valor", [-0.1, 1.1])
def test_factor_potencia_invalido(valor: float) -> None:
    argumentos = {**PARAMETROS, "factor_potencia": valor}

    with pytest.raises(ErrorValidacion, match="factor_potencia"):
        calcular_caida(**argumentos)


@pytest.mark.parametrize("material", [None, 123, True, "plomo", ""])
def test_material_invalido(material: object) -> None:
    with pytest.raises(ErrorValidacion, match="[Mm]aterial"):
        calcular_caida(100, 15, 4, material=material)


def test_resultado_valido() -> None:
    resultado = calcular_caida(100, 15, 4)

    assert resultado["caida_v"] == pytest.approx(12.9)
    assert resultado["porcentaje"] == pytest.approx(5.8636)
    assert resultado["admisible"] is False


def test_factor_potencia_cero() -> None:
    resultado = calcular_caida(100, 15, 4, factor_potencia=0)

    assert resultado["caida_v"] == 0.0
    assert resultado["porcentaje"] == 0.0


def test_resultado_fuera_de_rango() -> None:
    with pytest.raises(ErrorValidacion, match="rango"):
        calcular_caida(1e308, 1e308, 1)


def test_desbordamiento_intermedio() -> None:
    resultado = calcular_caida(
        1e308, 1e308, 1e308, tension=1e308
    )

    assert resultado["porcentaje"] == pytest.approx(3.44)
