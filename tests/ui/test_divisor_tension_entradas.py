import pytest
from PySide6.QtWidgets import QMessageBox, QPushButton

from chuspacalc.modulos.electrica.herramienta_divisor_tension import (
    HerramientaDivisorTension,
)


@pytest.fixture
def divisor(qtbot, monkeypatch):
    herramienta = HerramientaDivisorTension()
    widget = herramienta.crear_widget()
    qtbot.addWidget(widget)
    avisos = []
    monkeypatch.setattr(
        QMessageBox, "warning", lambda _, titulo, texto: avisos.append((titulo, texto))
    )
    yield herramienta, widget.findChild(QPushButton), avisos


@pytest.mark.parametrize(
    "modo, campo_invalido, texto, mensaje, campo_resultado",
    [
        (0, "vin", "", "El campo V_in es obligatorio.", "vout"),
        (0, "vin", "abc", "El valor de V_in no es un número válido.", "vout"),
        (0, "r1", "@#$", "El valor de R1 no es un número válido.", "vout"),
        (1, "vout", "   ", "El campo V_out es obligatorio.", "r2"),
        (2, "r2", "abc", "El valor de R2 no es un número válido.", "r1"),
    ],
)
def test_entrada_invalida_muestra_aviso(
    divisor, modo, campo_invalido, texto, mensaje, campo_resultado
):
    herramienta, boton, avisos = divisor
    herramienta.modo.setCurrentIndex(modo)
    for campo, valor in {"vin": "10", "vout": "5", "r1": "100", "r2": "100"}.items():
        if campo != campo_resultado:
            getattr(herramienta, campo).setText(valor)
    getattr(herramienta, campo_invalido).setText(texto)

    boton.click()

    assert avisos == [("Error", mensaje)]
    assert getattr(herramienta, campo_resultado).text() == ""


@pytest.mark.parametrize(
    "modo, entradas, campo_resultado, resultado",
    [
        (0, {"vin": " 10.5 ", "r1": "1e2", "r2": "100"}, "vout", "5.25"),
        (1, {"vin": "10", "vout": "5", "r1": "100"}, "r2", "100.00"),
        (2, {"vin": "10", "vout": "5", "r2": "100"}, "r1", "100.00"),
    ],
)
def test_entrada_numerica_conserva_el_calculo(
    divisor, modo, entradas, campo_resultado, resultado
):
    herramienta, boton, avisos = divisor
    herramienta.modo.setCurrentIndex(modo)
    for campo, valor in entradas.items():
        getattr(herramienta, campo).setText(valor)

    boton.click()

    assert avisos == []
    assert getattr(herramienta, campo_resultado).text() == resultado
