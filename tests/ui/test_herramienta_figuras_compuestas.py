import importlib
import inspect

from chuspacalc.core import registry
from chuspacalc.core.herramienta import Herramienta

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
