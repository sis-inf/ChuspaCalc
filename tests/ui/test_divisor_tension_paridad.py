import pytest
from PySide6.QtWidgets import QMessageBox, QPushButton

from chuspacalc.modulos.electrica.divisor_tension import (
    calcular_r2_para_tension,
    calcular_tension_salida,
)
from chuspacalc.modulos.electrica.herramienta_divisor_tension import (
    HerramientaDivisorTension,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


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


@pytest.mark.parametrize("resistencia", ["r1", "r2"])
@pytest.mark.parametrize("valor", [0.0, -100.0])
def test_gui_y_nucleo_muestran_el_mismo_error_de_resistencia(
    divisor, resistencia, valor
):
    herramienta, boton, avisos = divisor
    parametros = {"r1": 100.0, "r2": 100.0}
    parametros[resistencia] = valor
    herramienta.vin.setText("10")
    herramienta.r1.setText(str(parametros["r1"]))
    herramienta.r2.setText(str(parametros["r2"]))

    with pytest.raises(ErrorValidacion) as error:
        calcular_tension_salida(10.0, **parametros)
    boton.click()

    assert avisos == [("Error", str(error.value))]
    assert herramienta.vout.text() == ""


def test_gui_y_nucleo_calculan_tension_en_valores_extremos(divisor):
    herramienta, boton, avisos = divisor
    herramienta.vin.setText("1e308")
    herramienta.r1.setText("1e308")
    herramienta.r2.setText("1e308")

    esperado = calcular_tension_salida(1e308, 1e308, 1e308)["v_salida"]
    boton.click()

    assert avisos == []
    assert herramienta.vout.text() == "5e+307"
    assert float(herramienta.vout.text()) == esperado == 5e307


def test_gui_y_nucleo_calculan_r2_en_valores_extremos(divisor):
    herramienta, boton, avisos = divisor
    herramienta.modo.setCurrentIndex(1)
    herramienta.vin.setText("1e308")
    herramienta.vout.setText("5e307")
    herramienta.r1.setText("1e308")

    esperado = calcular_r2_para_tension(1e308, 5e307, 1e308)["r2"]
    boton.click()

    assert avisos == []
    assert herramienta.r2.text() == "1e+308"
    assert float(herramienta.r2.text()) == esperado == 1e308


def test_gui_y_nucleo_rechazan_el_mismo_resultado_fuera_de_rango(divisor):
    herramienta, boton, avisos = divisor
    herramienta.modo.setCurrentIndex(1)
    herramienta.vin.setText("1")
    herramienta.vout.setText("0.9999999999999999")
    herramienta.r1.setText("1e308")

    with pytest.raises(ErrorValidacion) as error:
        calcular_r2_para_tension(1.0, 0.9999999999999999, 1e308)
    boton.click()

    assert avisos == [("Error", str(error.value))]
    assert herramienta.r2.text() == ""
