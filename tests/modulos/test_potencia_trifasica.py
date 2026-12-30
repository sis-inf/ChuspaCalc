import math
from fractions import Fraction

import pytest

from chuspacalc.modulos.electrica.potencia_trifasica import calcular_potencia_trifasica
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_potencia_aparente_y_activa_con_factor_de_potencia_ocho_decimas():
    resultado = calcular_potencia_trifasica(400, 10, 0.8)

    assert resultado["potencia_aparente"] == pytest.approx(6928.203230275509)
    assert resultado["potencia_activa"] == pytest.approx(5542.562584220407)


def test_potencia_reactiva_con_factor_de_potencia_ocho_decimas():
    resultado = calcular_potencia_trifasica(400, 10, 0.8)

    assert resultado["potencia_reactiva"] == pytest.approx(4156.921938165306)


def test_factor_de_potencia_unidad_da_potencia_reactiva_cero():
    resultado = calcular_potencia_trifasica(400, 10, 1)

    assert resultado["potencia_reactiva"] == pytest.approx(0.0, abs=1e-12)


def test_estrella_y_triangulo_dan_las_mismas_potencias_con_valores_de_linea():
    estrella = calcular_potencia_trifasica(400, 10, 0.8, conexion="estrella")
    triangulo = calcular_potencia_trifasica(400, 10, 0.8, conexion="triangulo")

    assert estrella == pytest.approx(triangulo)


@pytest.mark.parametrize("voltaje_linea", [0, -400])
def test_voltaje_no_positivo_lanza_value_error(voltaje_linea):
    with pytest.raises(ValueError, match="voltaje_linea debe ser mayor que 0"):
        calcular_potencia_trifasica(voltaje_linea, 10, 0.8)


@pytest.mark.parametrize("corriente_linea", [0, -10])
def test_corriente_no_positiva_lanza_value_error(corriente_linea):
    with pytest.raises(ValueError, match="corriente_linea debe ser mayor que 0"):
        calcular_potencia_trifasica(400, corriente_linea, 0.8)


@pytest.mark.parametrize("factor_potencia", [-0.5, 1.1, math.nan, math.inf, -math.inf])
def test_factor_de_potencia_fuera_del_intervalo_lanza_value_error(factor_potencia):
    with pytest.raises(ValueError, match="factor_potencia debe estar entre 0 y 1"):
        calcular_potencia_trifasica(400, 10, factor_potencia)


@pytest.mark.parametrize("voltaje_linea", [math.nan, math.inf, -math.inf])
def test_voltaje_no_finito_lanza_value_error(voltaje_linea):
    with pytest.raises(ValueError, match="voltaje_linea debe ser mayor que 0"):
        calcular_potencia_trifasica(voltaje_linea, 10, 0.8)


@pytest.mark.parametrize("corriente_linea", [math.nan, math.inf, -math.inf])
def test_corriente_no_finita_lanza_value_error(corriente_linea):
    with pytest.raises(ValueError, match="corriente_linea debe ser mayor que 0"):
        calcular_potencia_trifasica(400, corriente_linea, 0.8)


def test_factor_de_potencia_cero_da_activa_nula_y_reactiva_igual_a_aparente():
    resultado = calcular_potencia_trifasica(400, 10, 0)
    aparente = resultado["potencia_aparente"]

    assert resultado["potencia_activa"] == pytest.approx(0.0, abs=1e-12)
    assert resultado["potencia_reactiva"] == pytest.approx(aparente)


@pytest.mark.parametrize("factor_potencia", [0, 0.3, 0.8, 1])
def test_potencias_finitas_y_relaciones_esperadas(factor_potencia):
    resultado = calcular_potencia_trifasica(400, 10, factor_potencia)
    activa = resultado["potencia_activa"]
    reactiva = resultado["potencia_reactiva"]
    aparente = resultado["potencia_aparente"]

    assert all(math.isfinite(valor) for valor in (activa, reactiva, aparente))
    assert activa == pytest.approx(aparente * factor_potencia)
    assert activa**2 + reactiva**2 == pytest.approx(aparente**2)


def test_conexion_desconocida_lanza_value_error():
    with pytest.raises(ValueError, match="conexion debe ser 'estrella' o 'triangulo'"):
        calcular_potencia_trifasica(400, 10, 0.8, conexion="desconocida")


@pytest.mark.parametrize("valor", ["abc", None, True, [400], 1 + 2j])
def test_voltaje_no_numerico_lanza_error_validacion(valor):
    with pytest.raises(ErrorValidacion, match="voltaje_linea debe ser un número real"):
        calcular_potencia_trifasica(valor, 10, 0.8)


@pytest.mark.parametrize("valor", ["abc", None, False, [10], 1 + 2j])
def test_corriente_no_numerica_lanza_error_validacion(valor):
    patron = "corriente_linea debe ser un número real"
    with pytest.raises(ErrorValidacion, match=patron):
        calcular_potencia_trifasica(400, valor, 0.8)


@pytest.mark.parametrize("valor", ["0.8", None, True, [0.8], 1 + 2j])
def test_factor_potencia_no_numerico_lanza_error_validacion(valor):
    patron = "factor_potencia debe ser un número real"
    with pytest.raises(ErrorValidacion, match=patron):
        calcular_potencia_trifasica(400, 10, valor)


def test_entero_demasiado_grande_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="voltaje_linea excede el rango"):
        calcular_potencia_trifasica(10**400, 10, 0.8)


@pytest.mark.parametrize(
    "argumentos",
    [
        (0, 10, 0.8),
        (400, -10, 0.8),
        (400, 10, 1.1),
        (math.nan, 10, 0.8),
        (400, math.inf, 0.8),
        (400, 10, math.nan),
    ],
)
def test_datos_fuera_de_dominio_lanzan_error_validacion(argumentos):
    with pytest.raises(ErrorValidacion):
        calcular_potencia_trifasica(*argumentos)


def test_conexion_invalida_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="conexion debe ser"):
        calcular_potencia_trifasica(400, 10, 0.8, conexion="delta")


def test_error_validacion_es_value_error():
    with pytest.raises(ValueError):
        calcular_potencia_trifasica("abc", 10, 0.8)


def test_acepta_fraction_como_numero_real():
    resultado = calcular_potencia_trifasica(400, 10, Fraction(4, 5))

    assert resultado["potencia_activa"] == pytest.approx(5542.562584220407)


def test_resultado_no_finito_lanza_error_validacion():
    with pytest.raises(ErrorValidacion, match="finito"):
        calcular_potencia_trifasica(1e308, 1e308, 0.8)
