import pytest

from chuspacalc.modulos.electrica.herramienta_correccion_fp import (
    herramienta_correccion_fp,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

PARAMETROS = {
    "potencia_activa": 10000,
    "fp_actual": 0.7,
    "fp_deseado": 0.95,
    "voltaje": 220,
    "frecuencia": 60,
}


@pytest.mark.parametrize("parametro", list(PARAMETROS))
@pytest.mark.parametrize(
    "valor",
    [
        None, True, False, "10", 1j,
        float("nan"), float("inf"),
        float("-inf"), 10**400,
    ],
)
def test_rechaza_valores_invalidos(
    parametro: str, valor: object
) -> None:
    argumentos = {**PARAMETROS, parametro: valor}

    with pytest.raises(ErrorValidacion, match=parametro):
        herramienta_correccion_fp(**argumentos)


@pytest.mark.parametrize(
    "parametro",
    ["potencia_activa", "voltaje", "frecuencia"],
)
@pytest.mark.parametrize("valor", [0, -1])
def test_rechaza_no_positivos(
    parametro: str, valor: float
) -> None:
    argumentos = {**PARAMETROS, parametro: valor}

    with pytest.raises(ErrorValidacion):
        herramienta_correccion_fp(**argumentos)


@pytest.mark.parametrize("parametro", ["fp_actual", "fp_deseado"])
@pytest.mark.parametrize("valor", [0, -0.1, 1.1])
def test_factor_potencia_fuera_de_rango(
    parametro: str, valor: float
) -> None:
    argumentos = {**PARAMETROS, parametro: valor}

    with pytest.raises(ErrorValidacion, match=parametro):
        herramienta_correccion_fp(**argumentos)


@pytest.mark.parametrize("fp_deseado", [0.6, 0.7])
def test_factor_deseado_sin_mejora(fp_deseado: float) -> None:
    with pytest.raises(ErrorValidacion, match="mayor al actual"):
        herramienta_correccion_fp(10000, 0.7, fp_deseado, 220)


def test_resultado_valido() -> None:
    resultado = herramienta_correccion_fp(10000, 0.7, 0.95, 220)

    assert resultado == pytest.approx(0.0003789904244170176)
    assert isinstance(resultado, float)


def test_factor_deseado_unidad() -> None:
    resultado = herramienta_correccion_fp(10000, 0.7, 1, 220)

    assert resultado > 0


def test_resultado_fuera_de_rango() -> None:
    with pytest.raises(ErrorValidacion):
        herramienta_correccion_fp(1e308, 0.7, 0.95, 1e-200)
