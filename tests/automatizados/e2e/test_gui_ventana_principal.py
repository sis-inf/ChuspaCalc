"""Pruebas E2E del arranque y la navegación de la ventana principal."""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtWidgets import QMessageBox, QPushButton, QWidget  # noqa: E402

from chuspacalc.core.registry import herramientas_por_carrera  # noqa: E402
from chuspacalc.ui.cargador_herramienta import CargadorHerramienta  # noqa: E402
from chuspacalc.ui.constructor_menu import construir_menu  # noqa: E402
from chuspacalc.ui.ventana_principal import VentanaPrincipal  # noqa: E402


@pytest.fixture(autouse=True)
def dialogos_registrados(monkeypatch):
    """Evita diálogos modales (bloquearían el modo headless) y los registra."""
    mostrados = []

    def falso_mostrar_error(*args, **kwargs):
        mostrados.append(("mostrar_error", args[1:] if len(args) > 1 else args))

    def falso_cuadro(*args, **kwargs):
        mostrados.append(("QMessageBox", args[1:3]))
        return QMessageBox.StandardButton.Ok

    monkeypatch.setattr(
        "chuspacalc.ui.cargador_herramienta.mostrar_error", falso_mostrar_error
    )
    for nombre in ("warning", "critical", "information", "question"):
        monkeypatch.setattr(QMessageBox, nombre, falso_cuadro)
    return mostrados


@pytest.fixture
def carreras():
    datos = herramientas_por_carrera()
    assert datos, "herramientas_por_carrera() no devolvió carreras"
    return datos


def todas_las_herramientas(carreras):
    return [clase for lista in carreras.values() for clase in lista]


@pytest.fixture
def ventana(qtbot):
    win = VentanaPrincipal()
    qtbot.addWidget(win)
    win.show()
    qtbot.waitExposed(win)
    return win


def acciones_con_texto(menu):
    return [accion.text() for accion in menu.actions()]


def test_ventana_se_crea(ventana):
    assert ventana.isVisible()
    assert ventana.windowTitle() == "ChuspaCalc"
    textos = [a.text() for a in ventana.menuBar().actions()]
    assert textos == ["Archivo", "Carrera", "Herramientas", "Ayuda"]
    assert ventana.statusBar().currentMessage() == "Lista para usar"


def test_menu_contiene_carreras_descubiertas(ventana, carreras):
    construir_menu(ventana, carreras, lambda clase: None)

    menu_carrera = ventana.menu_carrera()
    etiquetas = acciones_con_texto(menu_carrera)
    esperadas = [c.etiqueta for c, lista in carreras.items() if lista]

    assert esperadas, "No hay carreras con herramientas"
    assert sorted(etiquetas) == sorted(esperadas)

    # Cada submenú de carrera lista exactamente sus herramientas.
    for accion in menu_carrera.actions():
        carrera = next(c for c in carreras if c.etiqueta == accion.text())
        assert acciones_con_texto(accion.menu()) == [
            clase.nombre for clase in carreras[carrera]
        ]


def test_menu_herramientas_lista_todas(ventana, carreras):
    construir_menu(ventana, carreras, lambda clase: None)

    nombres = acciones_con_texto(ventana.menu_herramientas())

    assert sorted(nombres) == sorted(c.nombre for c in todas_las_herramientas(carreras))


def test_reconstruir_menu_no_duplica_acciones(ventana, carreras):
    construir_menu(ventana, carreras, lambda clase: None)
    construir_menu(ventana, carreras, lambda clase: None)

    assert len(ventana.menu_herramientas().actions()) == len(
        todas_las_herramientas(carreras)
    )


def test_accion_del_menu_invoca_callback_con_la_clase(ventana, carreras):
    seleccionadas = []
    construir_menu(ventana, carreras, seleccionadas.append)
    esperada = todas_las_herramientas(carreras)[0]

    accion = next(
        a for a in ventana.menu_herramientas().actions() if a.text() == esperada.nombre
    )
    accion.trigger()

    assert seleccionadas == [esperada]


def test_cargar_dos_herramientas_reales(ventana, carreras, dialogos_registrados):
    clases = todas_las_herramientas(carreras)
    assert len(clases) >= 2, "Se necesitan al menos 2 herramientas registradas"
    cargador = CargadorHerramienta(ventana)

    for clase in clases[:2]:
        cargador.cargar(clase)

        actual = cargador.herramienta_actual()
        assert isinstance(actual, clase)

    assert dialogos_registrados == [], f"Hubo errores al cargar: {dialogos_registrados}"


def test_navegacion_menu_carga_herramienta(ventana, carreras, dialogos_registrados):
    cargador = CargadorHerramienta(ventana)
    construir_menu(ventana, carreras, cargador.cargar)

    for clase in todas_las_herramientas(carreras)[:2]:
        accion = next(
            a for a in ventana.menu_herramientas().actions() if a.text() == clase.nombre
        )
        accion.trigger()

        assert isinstance(cargador.herramienta_actual(), clase)

    assert dialogos_registrados == []


def test_herramienta_inexistente_no_rompe_la_ventana(ventana, dialogos_registrados):
    cargador = CargadorHerramienta(ventana)

    cargador.cargar("herramienta_que_no_existe")

    assert cargador.herramienta_actual() is None
    assert ventana.isVisible()


def boton_calcular(widget: QWidget):
    for boton in widget.findChildren(QPushButton):
        if "calcular" in boton.text().lower():
            return boton
    return None


def test_disparar_calculo_sin_excepciones(qtbot, ventana, carreras):
    cargador = CargadorHerramienta(ventana)
    calculos_disparados = 0

    for clase in todas_las_herramientas(carreras):
        cargador.cargar(clase)
        widget = ventana.centralWidget().currentWidget()
        boton = boton_calcular(widget) if widget is not None else None
        if boton is None:
            continue

        with qtbot.capture_exceptions() as excepciones:
            qtbot.mouseClick(boton, Qt.MouseButton.LeftButton)

        assert excepciones == [], f"{clase.nombre} lanzó excepciones: {excepciones}"
        calculos_disparados += 1

    assert calculos_disparados >= 1, "Ninguna herramienta tiene un botón 'Calcular'"
