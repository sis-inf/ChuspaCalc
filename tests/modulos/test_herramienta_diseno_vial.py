"""Contratos numéricos y presentación de la herramienta de diseño vial."""

import sys

import pytest

from chuspacalc.modulos.civil.herramienta_diseno_vial import (
    HerramientaDisenoVial,
    herramienta_diseno_vial,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

DATOS = {
    "elevacion_inicial": 100,
    "elevacion_final": 105,
    "distancia_horizontal": 200,
    "velocidad_diseno": 60,
    "radio_curva": 120,
    "friccion_lateral": 0.15,
}


def test_resultado_valido_conserva_el_formato():
    assert herramienta_diseno_vial(**DATOS) == "PENDIENTE: 2.50%\nPERALTE: 0.0860"


@pytest.mark.parametrize("final,pendiente", [(100, "0.00"), (95, "-2.50")])
def test_pendiente_nula_y_descendente(final, pendiente):
    datos = {**DATOS, "elevacion_final": final}
    assert herramienta_diseno_vial(**datos).startswith(f"PENDIENTE: {pendiente}%")


def test_elevaciones_negativas_son_validas():
    datos = {**DATOS, "elevacion_inicial": -105, "elevacion_final": -100}
    assert herramienta_diseno_vial(**datos).startswith("PENDIENTE: 2.50%")


def test_friccion_por_defecto_equivale_a_la_explicita():
    datos = {k: v for k, v in DATOS.items() if k != "friccion_lateral"}
    assert herramienta_diseno_vial(**datos) == herramienta_diseno_vial(**DATOS)


def test_friccion_cero_y_peralte_negativo_son_validos():
    sin_friccion = herramienta_diseno_vial(**{**DATOS, "friccion_lateral": 0})
    friccion_alta = herramienta_diseno_vial(**{**DATOS, "friccion_lateral": 0.5})
    assert "PERALTE: 0.2360" in sin_friccion
    assert "PERALTE: -0.2640" in friccion_alta


@pytest.mark.parametrize("campo", DATOS)
@pytest.mark.parametrize(
    "invalido",
    [
        None,
        True,
        False,
        "60",
        [],
        complex(1),
        float("nan"),
        float("inf"),
        -float("inf"),
    ],
)
def test_wrapper_rechaza_tipos_y_valores_no_finitos(campo, invalido):
    with pytest.raises(ErrorValidacion, match=campo):
        herramienta_diseno_vial(**{**DATOS, campo: invalido})


@pytest.mark.parametrize(
    "campo",
    ["distancia_horizontal", "velocidad_diseno", "radio_curva"],
)
@pytest.mark.parametrize("invalido", [0, -0.0, -1])
def test_wrapper_rechaza_dominios_no_positivos(campo, invalido):
    with pytest.raises(ErrorValidacion, match=campo):
        herramienta_diseno_vial(**{**DATOS, campo: invalido})


def test_wrapper_rechaza_friccion_negativa():
    with pytest.raises(ErrorValidacion, match="friccion_lateral"):
        herramienta_diseno_vial(**{**DATOS, "friccion_lateral": -0.1})


@pytest.mark.parametrize(
    "cambios",
    [
        {
            "elevacion_inicial": -sys.float_info.max,
            "elevacion_final": sys.float_info.max,
            "distancia_horizontal": 1,
        },
        {"distancia_horizontal": 5e-324},
        {"velocidad_diseno": sys.float_info.max},
        {"radio_curva": 5e-324},
        {"elevacion_inicial": 10**1000},
    ],
)
def test_wrapper_no_devuelve_resultados_no_representables(cambios):
    with pytest.raises(ErrorValidacion):
        herramienta_diseno_vial(**{**DATOS, **cambios})


@pytest.fixture
def herramienta(qtbot):
    instancia = HerramientaDisenoVial()
    widget = instancia.crear_widget()
    qtbot.addWidget(widget)
    instancia._widget_raiz = widget
    for campo, valor in DATOS.items():
        instancia._campos[campo].setText(str(valor))
    return instancia


def test_interfaz_muestra_resultado_valido(herramienta):
    herramienta._calcular()
    assert herramienta._error.text() == ""
    assert herramienta._resultado.text() == "PENDIENTE: 2.50% | PERALTE: 0.0860"


@pytest.mark.parametrize("campo", DATOS)
@pytest.mark.parametrize("texto", ["nan", "inf", "-inf", "abc"])
def test_interfaz_rechaza_datos_invalidos_y_borra_resultado(herramienta, campo, texto):
    herramienta._calcular()
    herramienta._campos[campo].setText(texto)
    herramienta._calcular()
    assert campo in herramienta._error.text()
    assert herramienta._resultado.text() == ""


@pytest.mark.parametrize("campo", list(DATOS)[:-1])
def test_interfaz_rechaza_campos_obligatorios_vacios(herramienta, campo):
    herramienta._campos[campo].clear()
    with pytest.raises(ErrorValidacion, match="obligatorio"):
        herramienta._leer_campo(campo)
    herramienta._calcular()
    assert "obligatorio" in herramienta._error.text()
    assert herramienta._resultado.text() == ""


def test_interfaz_admite_friccion_vacia(herramienta):
    herramienta._campos["friccion_lateral"].setText("   ")
    herramienta._calcular()
    assert herramienta._error.text() == ""
    assert "PERALTE: 0.0860" in herramienta._resultado.text()


@pytest.mark.parametrize(
    "campo",
    ["distancia_horizontal", "velocidad_diseno", "radio_curva"],
)
def test_interfaz_rechaza_cero(herramienta, campo):
    herramienta._campos[campo].setText("0")
    herramienta._calcular()
    assert campo in herramienta._error.text()
    assert herramienta._resultado.text() == ""


def test_limpiar_borra_resultados_y_conserva_friccion(herramienta):
    herramienta._calcular()
    herramienta._limpiar()
    assert herramienta._resultado.text() == ""
    assert herramienta._error.text() == ""
    assert herramienta._campos["friccion_lateral"].text() == "0.15"
    assert all(herramienta._campos[c].text() == "" for c in list(DATOS)[:-1])
