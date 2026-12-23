"""
Punto de entrada principal de la aplicación ChuspaCalc.
Integra todos los componentes: registry, ventana principal,
constructor de menú y cargador de herramientas.
"""

import logging
import sys

from PySide6.QtWidgets import QApplication, QMessageBox

from chuspacalc.config.loader import load_font_scale
from chuspacalc.core.registry import descubrir_herramientas, herramientas_por_carrera
from chuspacalc.ui.cargador_herramienta import CargadorHerramienta
from chuspacalc.ui.constructor_menu import construir_menu
from chuspacalc.ui.dialogo_acerca_de import mostrar_acerca_de
from chuspacalc.ui.ventana_principal import VentanaPrincipal
from chuspacalc.utils.logging_config import configurar_logging

logger = logging.getLogger(__name__)


def main() -> None:
    """
    Función principal de la aplicación ChuspaCalc.

    Flujo de arranque:
    1. Configura el logging.
    2. Crea la QApplication.
    3. Descubre las herramientas disponibles.
    4. Crea la ventana principal.
    5. Crea el cargador de herramientas.
    6. Conecta los atajos de herramientas recientes.
    7. Construye el menú dinámico.
    8. Conecta el menú Acerca de.
    9. Muestra la ventana e inicia el event loop.

    Returns:
        None. El proceso termina con sys.exit al cerrar la aplicación
        (código 0) o si ocurre un error fatal al arrancar (código 1).
    """
    configurar_logging()

    try:
        app = QApplication(sys.argv)

        # Aplicar escala de fuente global
        font_scale = load_font_scale()
        base_font = app.font()
        base_font.setPointSizeF(base_font.pointSizeF() * font_scale)
        app.setFont(base_font)

        # Descubrir herramientas
        herramientas = descubrir_herramientas()
        if not herramientas:
            logger.warning("No se encontraron herramientas disponibles.")

        por_carrera = herramientas_por_carrera()

        # Crear ventana principal y cargador
        ventana = VentanaPrincipal()
        cargador = CargadorHerramienta(ventana)

        # Mantener las últimas nueve herramientas utilizadas.
        recientes: list[type] = []

        def seleccionar_herramienta(clase: type) -> None:
            """Carga la herramienta y la registra como reciente."""
            cargador.cargar(clase)

            if clase in recientes:
                recientes.remove(clase)

            recientes.insert(0, clase)
            del recientes[9:]

        def cargar_herramienta_reciente(indice: int) -> None:
            """Carga una herramienta según su posición en recientes."""
            if 0 <= indice < len(recientes):
                cargador.cargar(recientes[indice])

        # Conectar los atajos Ctrl+1 a Ctrl+9.
        ventana.conectar_atajos_recientes(cargar_herramienta_reciente)

        # Construir menú dinámico
        construir_menu(
            ventana,
            por_carrera,
            callback_seleccion=seleccionar_herramienta,
        )

        # Conectar Acerca de
        ventana.accion_acerca_de().triggered.connect(
            lambda: mostrar_acerca_de(parent=ventana)
        )

        ventana.show()
        sys.exit(app.exec())

    except Exception as error:
        logger.critical(
            "Error fatal al arrancar la aplicación: %s", error, exc_info=True
        )
        try:
            QMessageBox.critical(
                None,
                "Error fatal",
                f"La aplicación no pudo iniciarse:\n{error}",
            )
        except Exception as dialog_error:
            logger.warning(
                "No se pudo mostrar el diálogo del error fatal: %s",
                dialog_error,
                exc_info=True,
            )
        sys.exit(1)


def despachar() -> None:
    """
        Elige la interfaz según los argumentos de la línea de comandos.

       El ejecutable empaquetado se construye desde este módulo: con argumentos
    ejecuta la CLI (por ejemplo ``--version`` o ``listar``) y sin ellos abre
    la interfaz gráfica.
    """
    if len(sys.argv) > 1:
        from chuspacalc.cli import main as main_cli

        main_cli()
    else:
        main()


if __name__ == "__main__":
    despachar()
