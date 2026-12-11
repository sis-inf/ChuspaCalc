import pytest

from chuspacalc.modulos.matematicas.herramienta_numeros_complejos import (
    HerramientaNumerosComplejos,
)


@pytest.fixture
def herramienta(qapp, qtbot):
    h = HerramientaNumerosComplejos()
    widget = h.crear_widget()
    qtbot.addWidget(widget)
    widget.show()
    h._widget_prueba = widget
    return h


def _calcular(h, operacion, *valores):
    h._operacion.setCurrentIndex(h._operacion.findData(operacion))
    for indice, valor in enumerate(valores):
        h._campos[indice // 2][indice % 2].setText(valor)
    h._calcular()


def test_crear_widget_muestra_controles(herramienta):
    assert herramienta._widget_prueba.layout() is not None
    assert herramienta._operacion.count() == 8
    assert herramienta._resultado_output.isReadOnly() is True


@pytest.mark.parametrize(
    ("operacion", "valores", "esperado"),
    [
        ("sumar", ("3", "4", "1", "-2"), "4 + 2i"),
        ("restar", ("3", "4", "1", "-2"), "2 + 6i"),
        ("multiplicar", ("3", "4", "1", "-2"), "11 - 2i"),
        ("dividir", ("3", "4", "1", "-2"), "-1 + 2i"),
        ("modulo", ("3", "4"), "5"),
        ("conjugado", ("3", "4"), "3 - 4i"),
        ("a_polar", ("0", "1"), "r = 1, θ = 1.570796327 rad"),
        ("a_rectangular", ("2", "0"), "2 + 0i"),
    ],
)
def test_operaciones_muestran_resultado(herramienta, operacion, valores, esperado):
    _calcular(herramienta, operacion, *valores)

    assert herramienta._resultado_output.text() == esperado
    assert herramienta._error_label.text() == ""


@pytest.mark.parametrize(
    ("operacion", "valores", "mensaje"),
    [
        ("sumar", ("", "4", "1", "1"), "Completa el campo «a: parte real»"),
        ("sumar", ("abc", "4", "1", "1"), "no es un número válido"),
        ("sumar", ("inf", "4", "1", "1"), "finitos"),
        ("dividir", ("3", "4", "0", "0"), "dividir entre cero"),
        ("a_rectangular", ("-1", "0"), "no puede ser menor que 0"),
        ("multiplicar", ("1e308", "1e308", "1e308", "1e308"), "rango representable"),
    ],
)
def test_entradas_invalidas_muestran_error(herramienta, operacion, valores, mensaje):
    _calcular(herramienta, operacion, *valores)

    assert mensaje in herramienta._error_label.text()
    assert herramienta._resultado_output.text() == ""


@pytest.mark.parametrize(
    ("operacion", "segunda_fila", "etiqueta"),
    [
        ("sumar", True, "a: parte real:"),
        ("modulo", False, "z: parte real:"),
        ("a_rectangular", False, "Módulo r:"),
    ],
)
def test_campos_cambian_segun_operacion(herramienta, operacion, segunda_fila, etiqueta):
    herramienta._operacion.setCurrentIndex(herramienta._operacion.findData(operacion))

    assert herramienta._fila_b.isVisible() is segunda_fila
    assert herramienta._etiquetas[0][0].text() == etiqueta


def test_limpiar_borra_campos_y_errores(herramienta):
    _calcular(herramienta, "sumar", "abc", "4", "1", "1")
    herramienta._limpiar()

    assert herramienta._error_label.text() == ""
    assert herramienta._campos[0][0].text() == ""
    assert herramienta._resultado_output.text() == ""
