"""Pruebas E2E de historial, comparación y vista previa de exportación."""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtWidgets import QLabel, QListWidget, QPlainTextEdit  # noqa: E402

from chuspacalc.core.historial import Historial  # noqa: E402
from chuspacalc.ui.dialogo_comparar_historial import (  # noqa: E402
    DialogoCompararHistorial,
)
from chuspacalc.ui.dialogo_preview_exportacion import (  # noqa: E402
    DialogoPreviewExportacion,
)
from chuspacalc.ui.panel_historial import PanelHistorial  # noqa: E402


@pytest.fixture
def historial_con_registros():
    historial = Historial()
    historial.agregar_calculo("Ley de Ohm", {"i": 2, "r": 5}, {"voltaje": 10})
    historial.agregar_calculo("Densidad", {"m": 8, "v": 2}, {"densidad": 4})
    return historial


def crear_panel(qtbot, historial):
    """Crea el panel y le asigna lo que usa para renderizar.

    PanelHistorial no define __init__, así que la prueba aporta el modelo
    ``historial`` y la lista ``lista_historial``.
    """
    panel = PanelHistorial()
    qtbot.addWidget(panel)
    panel.historial = historial
    panel.lista_historial = QListWidget(panel)
    panel._refrescar_lista()
    panel.show()
    return panel


def textos(dialogo):
    return "\n".join(etiqueta.text() for etiqueta in dialogo.findChildren(QLabel))


def test_panel_historial_vacio(qtbot):
    panel = crear_panel(qtbot, Historial())

    assert panel.lista_historial.count() == 0


def test_panel_historial_con_entradas(qtbot, historial_con_registros):
    panel = crear_panel(qtbot, historial_con_registros)
    lista = panel.lista_historial
    esperadas = historial_con_registros.obtener_historial()

    assert lista.count() == 2
    for fila, entrada in enumerate(esperadas):
        item = lista.item(fila)
        assert item.text() == f"{entrada['herramienta']} - {entrada['timestamp']}"
        assert panel._obtener_datos(item) == entrada


def test_comparar_dos_calculos(qtbot, historial_con_registros):
    entrada1, entrada2 = historial_con_registros.obtener_historial()
    dialogo = DialogoCompararHistorial(entrada1, entrada2)
    qtbot.addWidget(dialogo)

    dialogo.show()
    qtbot.waitExposed(dialogo)

    assert dialogo.isVisible()
    contenido = textos(dialogo)
    assert "Densidad" in contenido
    assert "Ley de Ohm" in contenido

    qtbot.mouseClick(dialogo.boton_cerrar, Qt.MouseButton.LeftButton)

    assert not dialogo.isVisible()


def test_comparar_sin_datos(qtbot):
    dialogo = DialogoCompararHistorial({}, {})
    qtbot.addWidget(dialogo)

    assert textos(dialogo).count("No hay datos disponibles.") == 2


@pytest.mark.parametrize(
    "contenido, esperado",
    [
        ("", ""),
        ("herramienta,resultado\nLey de Ohm,10", "Ley de Ohm  | 10"),
    ],
    ids=["vacio", "con_registros"],
)
def test_preview_exportacion_muestra_contenido(qtbot, contenido, esperado):
    dialogo = DialogoPreviewExportacion("csv", contenido)
    qtbot.addWidget(dialogo)
    dialogo.show()
    visor = dialogo.findChild(QPlainTextEdit)

    assert dialogo.isVisible()
    assert visor.isReadOnly()
    if esperado:
        assert esperado in visor.toPlainText()
    else:
        assert visor.toPlainText() == ""
