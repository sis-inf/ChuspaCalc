"""
Tests unitarios para la clase base Herramienta.
"""

import pytest
from PySide6.QtWidgets import QLabel, QWidget

from chuspacalc.core.carrera import Carrera
from chuspacalc.core.herramienta import Herramienta


# Subclase válida para pruebas
class HerramientaDummy(Herramienta):
    nombre = "Herramienta de prueba"
    carrera = Carrera.SISTEMAS
    descripcion = "Descripción de prueba."

    def crear_widget(self) -> QWidget:
        return QLabel("Dummy")


def test_herramienta_abstracta_no_instanciable():
    # Herramienta es abstracta, no debe poder instanciarse directamente
    with pytest.raises(TypeError):
        Herramienta()


def test_subclase_valida_instanciable():
    # Una subclase con todos los atributos debe instanciarse sin errores
    herramienta = HerramientaDummy()
    assert herramienta is not None


def test_subclase_sin_nombre_falla():
    # Omitir nombre debe lanzar error al definir la subclase
    with pytest.raises(ValueError):

        class HerramientaSinNombre(Herramienta):
            nombre = ""
            carrera = Carrera.SISTEMAS
            descripcion = "Sin nombre."

            def crear_widget(self) -> QWidget:
                return QLabel("x")


def test_subclase_sin_carrera_falla():
    # Omitir carrera debe lanzar error al definir la subclase
    with pytest.raises(ValueError):

        class HerramientaSinCarrera(Herramienta):
            nombre = "Sin carrera"
            carrera = None
            descripcion = "Sin carrera."

            def crear_widget(self) -> QWidget:
                return QLabel("x")


def test_subclase_sin_descripcion_falla():
    # Omitir descripcion debe lanzar error al definir la subclase
    with pytest.raises(ValueError):

        class HerramientaSinDescripcion(Herramienta):
            nombre = "Sin descripcion"
            carrera = Carrera.SISTEMAS
            descripcion = ""

            def crear_widget(self) -> QWidget:
                return QLabel("x")


def test_metadatos_devuelve_dict():
    # metadatos() debe devolver dict con claves nombre, carrera, descripcion
    meta = HerramientaDummy.metadatos()
    assert isinstance(meta, dict)
    assert "nombre" in meta
    assert "carrera" in meta
    assert "descripcion" in meta


def test_metadatos_llamable_en_clase():
    # metadatos() debe poder llamarse en la clase sin instanciar
    meta = HerramientaDummy.metadatos()
    assert meta["nombre"] == "Herramienta de prueba"
    assert meta["carrera"] == Carrera.SISTEMAS
    assert meta["descripcion"] == "Descripción de prueba."


# --- Contrato de atributos obligatorios: ausente frente a None ---


def test_nombre_ausente_lanza_error_con_mensaje():
    with pytest.raises(
        ValueError, match="La subclase debe definir el atributo 'nombre'."
    ):

        class SinNombreAusente(Herramienta):
            carrera = Carrera.SISTEMAS
            descripcion = "Descripción."

            def crear_widget(self) -> QWidget:
                return QLabel("x")


def test_nombre_none_no_lanza_error_comportamiento_actual():
    # Hallazgo: produccion solo compara contra "", por lo que None se acepta.
    class NombreNone(Herramienta):
        nombre = None  # type: ignore[assignment]
        carrera = Carrera.SISTEMAS
        descripcion = "Descripción."

        def crear_widget(self) -> QWidget:
            return QLabel("x")

    assert NombreNone.metadatos()["nombre"] is None


def test_carrera_ausente_lanza_error_con_mensaje():
    with pytest.raises(
        ValueError, match="La subclase debe definir el atributo 'carrera'."
    ):

        class SinCarreraAusente(Herramienta):
            nombre = "Sin carrera"
            descripcion = "Descripción."

            def crear_widget(self) -> QWidget:
                return QLabel("x")


def test_carrera_none_lanza_error_con_mensaje():
    with pytest.raises(
        ValueError, match="La subclase debe definir el atributo 'carrera'."
    ):

        class CarreraNone(Herramienta):
            nombre = "Carrera None"
            carrera = None
            descripcion = "Descripción."

            def crear_widget(self) -> QWidget:
                return QLabel("x")


def test_descripcion_ausente_lanza_error_con_mensaje():
    with pytest.raises(
        ValueError, match="La subclase debe definir el atributo 'descripcion'."
    ):

        class SinDescripcionAusente(Herramienta):
            nombre = "Sin descripcion"
            carrera = Carrera.SISTEMAS

            def crear_widget(self) -> QWidget:
                return QLabel("x")


def test_descripcion_none_no_lanza_error_comportamiento_actual():
    # Hallazgo: produccion solo compara contra "", por lo que None se acepta.
    class DescripcionNone(Herramienta):
        nombre = "Descripcion None"
        carrera = Carrera.SISTEMAS
        descripcion = None  # type: ignore[assignment]

        def crear_widget(self) -> QWidget:
            return QLabel("x")

    assert DescripcionNone.metadatos()["descripcion"] is None


def test_subclase_valida_conserva_metadatos_y_widget(qapp):
    assert HerramientaDummy.metadatos() == {
        "nombre": "Herramienta de prueba",
        "carrera": Carrera.SISTEMAS,
        "descripcion": "Descripción de prueba.",
    }
    widget = HerramientaDummy().crear_widget()
    assert isinstance(widget, QLabel)
    assert widget.text() == "Dummy"
