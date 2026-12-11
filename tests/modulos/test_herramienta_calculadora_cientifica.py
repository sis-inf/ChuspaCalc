import pytest

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion
from chuspacalc.modulos.matematicas.herramienta_calculadora_cientifica import (
    HerramientaCalculadoraCientifica,
)


@pytest.fixture
def calculadora() -> HerramientaCalculadoraCientifica:
    return HerramientaCalculadoraCientifica()


@pytest.mark.parametrize("valor", [None, 123, 4.5, ["1+1"], True])
def test_rechaza_expresion_no_texto(calculadora, valor):
    with pytest.raises(ErrorValidacion, match="cadena de texto"):
        calculadora.evaluar_expresion(valor)


@pytest.mark.parametrize("valor", ["", "   ", "\t"])
def test_rechaza_expresion_vacia(calculadora, valor):
    with pytest.raises(ErrorValidacion, match="vacía"):
        calculadora.evaluar_expresion(valor)


@pytest.mark.parametrize("modo", ["Gradianes", "radianes", "", "GRADOS"])
def test_rechaza_modo_angular_invalido(calculadora, modo):
    with pytest.raises(ErrorValidacion, match="modo angular"):
        calculadora.evaluar_expresion("sin(1)", modo)


@pytest.mark.parametrize(
    ("expresion", "funcion"),
    [
        ("sqrt(-1)", "sqrt"),
        ("log(0)", "log"),
        ("log(-3)", "log"),
        ("ln(0)", "ln"),
        ("ln(-5)", "ln"),
    ],
)
def test_dominio_de_funciones_lanza_error_validacion(calculadora, expresion, funcion):
    with pytest.raises(ErrorValidacion, match=f"dominio de {funcion}"):
        calculadora.evaluar_expresion(expresion)


def test_division_por_cero_se_conserva(calculadora):
    with pytest.raises(ZeroDivisionError, match="División por cero"):
        calculadora.evaluar_expresion("1 / 0")


def test_resultado_fuera_de_limite_lanza_error_validacion(calculadora):
    with pytest.raises(ErrorValidacion, match="límite"):
        calculadora.evaluar_expresion("1e100 * 10")


def test_errores_siguen_siendo_value_error(calculadora):
    with pytest.raises(ValueError):
        calculadora.evaluar_expresion("sqrt(-4)")


def test_casos_validos_no_se_afectan(calculadora):
    assert calculadora.evaluar_expresion("sqrt(9)") == pytest.approx(3.0)
    assert calculadora.evaluar_expresion("sin(90)", "Grados") == pytest.approx(1.0)


@pytest.fixture
def pantalla(qapp, qtbot) -> HerramientaCalculadoraCientifica:
    herramienta = HerramientaCalculadoraCientifica()
    widget = herramienta.crear_widget()
    qtbot.addWidget(widget)
    herramienta._widget_prueba = widget
    return herramienta


def test_crear_widget_muestra_controles(pantalla):
    assert pantalla._widget_prueba.layout() is not None
    assert pantalla._expresion_input.isReadOnly() is False
    assert pantalla._modo_angular.currentText() == "Radianes"
    assert pantalla._resultado_output.isReadOnly() is True


@pytest.mark.parametrize(
    ("expresion", "modo", "esperado"),
    [
        ("2 * sin(pi / 4) + sqrt(9)", "Radianes", "4.414213562"),
        ("sin(90)", "Grados", "1"),
        ("2^3", "Radianes", "8"),
        ("-0.0", "Radianes", "0"),
    ],
)
def test_calcular_muestra_resultado(pantalla, expresion, modo, esperado):
    pantalla._expresion_input.setText(expresion)
    pantalla._modo_angular.setCurrentText(modo)
    pantalla._calcular()

    assert pantalla._resultado_output.text() == esperado
    assert pantalla._error_label.text() == ""


@pytest.mark.parametrize(
    ("expresion", "mensaje"),
    [
        ("", "vacía"),
        ("1/0", "División por cero"),
        ("2+*3", "sintaxis"),
        ("sqrt(-1)", "dominio"),
    ],
)
def test_calcular_muestra_error(pantalla, expresion, mensaje):
    pantalla._expresion_input.setText(expresion)
    pantalla._calcular()

    assert mensaje in pantalla._error_label.text()
    assert pantalla._resultado_output.text() == ""


def test_limpiar_borra_expresion_resultado_y_error(pantalla):
    pantalla._expresion_input.setText("1/0")
    pantalla._calcular()
    pantalla._limpiar()

    assert pantalla._expresion_input.text() == ""
    assert pantalla._resultado_output.text() == ""
    assert pantalla._error_label.text() == ""
