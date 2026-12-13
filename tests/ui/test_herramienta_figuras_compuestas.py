import importlib
import inspect

import pytest

from chuspacalc.core import registry
from chuspacalc.core.herramienta import Herramienta
from chuspacalc.modulos.geometria.herramienta_figuras_compuestas import (
    HerramientaFigurasCompuestas,
)

MODULO = "chuspacalc.modulos.geometria.herramienta_figuras_compuestas"


def test_miembros_clase_del_modulo_admiten_issubclass():
    modulo = importlib.import_module(MODULO)

    for _, obj in inspect.getmembers(modulo, inspect.isclass):
        issubclass(obj, Herramienta)


def test_modulo_no_expone_alias_de_tipos_en_ejecucion():
    modulo = importlib.import_module(MODULO)

    assert not hasattr(modulo, "Figuras")


def test_descubrimiento_incluye_herramienta_figuras_compuestas():
    registry.limpiar_cache()
    try:
        nombres = {h.__name__ for h in registry.descubrir_herramientas()}
    finally:
        registry.limpiar_cache()

    assert "HerramientaFigurasCompuestas" in nombres


@pytest.fixture
def herramienta(app_qt):
    """Crea la herramienta gráfica para las pruebas."""
    instancia = HerramientaFigurasCompuestas()
    widget = instancia.crear_widget()
    instancia._widget_raiz = widget

    yield instancia

    widget.close()
    app_qt.processEvents()


@pytest.mark.parametrize(
    "texto",
    [
        '[{"tipo": "rectangulo", "base": 5, "altura": 3}]',
        '[{"tipo": "rectangulo", "parametros": {"base": 5, "altura": 3}}]',
    ],
)
def test_ejemplo_de_ayuda_se_acepta_en_ambos_formatos(herramienta, texto):
    """El ejemplo de la ayuda se acepta, con o sin ``parametros`` (#2571)."""
    herramienta._entrada.setPlainText(texto)

    herramienta._calcular("area")

    assert herramienta._error.text() == ""
    assert herramienta._resultado.text() == "ÁREA: 15"


def test_formato_plano_respeta_operacion(herramienta):
    """La clave ``operacion`` no se toma como parámetro de la figura."""
    herramienta._entrada.setPlainText(
        '[{"tipo": "rectangulo", "base": 10, "altura": 5},'
        ' {"tipo": "rectangulo", "base": 2, "altura": 5, "operacion": "restar"}]'
    )

    herramienta._calcular("area")

    assert herramienta._error.text() == ""
    assert herramienta._resultado.text() == "ÁREA: 40"


def test_figura_sin_datos_sigue_informando_falta_de_parametros(herramienta):
    """Sin ``parametros`` ni datos planos se mantiene el error descriptivo."""
    herramienta._entrada.setPlainText('[{"tipo": "rectangulo"}]')

    herramienta._calcular("area")

    assert herramienta._error.text() == (
        "Error: Figura 0: falta la clave 'parametros'."
    )
