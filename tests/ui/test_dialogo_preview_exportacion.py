from unittest.mock import patch

import pytest
from PySide6.QtWidgets import QApplication

from chuspacalc.ui.dialogo_preview_exportacion import DialogoPreviewExportacion


@pytest.fixture(scope="module")
def app():
    instancia = QApplication.instance() or QApplication([])
    yield instancia


def test_botones_conservan_una_accion_cada_uno(app):
    dialogo = DialogoPreviewExportacion("csv", "a,b\n1,2")

    dialogo._btn_confirmar.click()
    assert dialogo.confirmado is True

    dialogo.confirmado = False
    dialogo._btn_cancelar.click()
    assert dialogo.confirmado is False


def test_alternar_vista_cambia_entre_preliminar_y_crudo(app):
    contenido = "a,bb\n1,2"
    dialogo = DialogoPreviewExportacion("csv", contenido)

    assert dialogo._btn_alternar.text() == "Ver crudo"
    assert dialogo._visor.toPlainText() == dialogo._texto_preliminar

    dialogo._btn_alternar.click()

    assert dialogo._btn_alternar.text() == "Ver preliminar"
    assert dialogo._visor.toPlainText() == contenido


def test_vista_preliminar_alinea_tabla_csv(app):
    dialogo = DialogoPreviewExportacion("csv", "a,bb\n111,2")

    assert dialogo._texto_preliminar == "a   | bb\n111 | 2"


def test_contenido_no_tabular_se_muestra_sin_cambios(app):
    dialogo = DialogoPreviewExportacion("txt", "texto simple")

    assert dialogo._texto_preliminar == "texto simple"


def test_contenido_vacio_no_impide_abrir_el_dialogo(app):
    dialogo = DialogoPreviewExportacion("csv", "")

    assert dialogo._texto_preliminar == ""


def test_contenido_no_cadena_muestra_error_sin_bloquear(app):
    destino = "chuspacalc.ui.dialogo_preview_exportacion.QMessageBox.warning"
    with patch(destino) as aviso:
        dialogo = DialogoPreviewExportacion("csv", None)  # type: ignore[arg-type]

    aviso.assert_called_once()
    assert dialogo._texto_preliminar is None


def test_copiar_envia_el_texto_visible_al_portapapeles(app):
    dialogo = DialogoPreviewExportacion("csv", "a,b\n1,2")

    destino = "chuspacalc.ui.dialogo_preview_exportacion.QGuiApplication.clipboard"
    with patch(destino) as portapapeles:
        dialogo._btn_copiar.click()

    esperado = dialogo._texto_preliminar
    portapapeles.return_value.setText.assert_called_once_with(esperado)
