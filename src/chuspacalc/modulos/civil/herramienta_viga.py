"""
Herramienta gráfica para calcular las reacciones en vigas simplemente apoyadas.

Permite trabajar con:
- Carga distribuida uniforme.
- Carga puntual.
- Carga distribuida parcial.
"""

from PySide6.QtWidgets import (
    QComboBox,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from chuspacalc.core.carrera import Carrera
from chuspacalc.core.herramienta import Herramienta
from chuspacalc.modulos.civil.viga import calcular_reacciones
from chuspacalc.modulos.civil.carga_distribuida import (
    calcular_reacciones_carga_parcial,
)


def _formatear_resultado(valor: float) -> str:
    """Formatea un resultado numérico con cuatro decimales."""
    return f"{valor:.4f}".rstrip("0").rstrip(".")


class HerramientaViga(Herramienta):
    """Calculadora gráfica de reacciones en vigas."""

    nombre = "Reacciones en vigas"
    carrera = Carrera.CIVIL
    descripcion = (
        "Calcula las reacciones en los apoyos de vigas simplemente "
        "apoyadas sometidas a cargas uniformes, puntuales y parciales."
    )

    def crear_widget(self) -> QWidget:
        """Construye y devuelve la interfaz gráfica de la herramienta."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        layout.addWidget(QLabel("Tipo de carga:"))

        self.modo = QComboBox()
        self.modo.addItems(
            [
                "Carga uniforme total",
                "Carga puntual",
                "Carga distribuida parcial",
            ]
        )
        layout.addWidget(self.modo)

        self.longitud = QLineEdit()
        self.longitud.setPlaceholderText("Ejemplo: 10")

        self.carga = QLineEdit()
        self.carga.setPlaceholderText("Ejemplo: 20")

        self.posicion = QLineEdit()
        self.posicion.setPlaceholderText("Posición desde el apoyo A")

        self.carga_por_metro = QLineEdit()
        self.carga_por_metro.setPlaceholderText("Ejemplo: 5")

        self.inicio = QLineEdit()
        self.inicio.setPlaceholderText("Inicio de la carga")

        self.fin = QLineEdit()
        self.fin.setPlaceholderText("Fin de la carga")

        self.campos = [
            (QLabel("Longitud de la viga (m):"), self.longitud),
            (QLabel("Carga total (kN):"), self.carga),
            (QLabel("Posición desde el apoyo A (m):"), self.posicion),
            (QLabel("Carga por metro (kN/m):"), self.carga_por_metro),
            (QLabel("Inicio de la carga (m):"), self.inicio),
            (QLabel("Fin de la carga (m):"), self.fin),
        ]

        for etiqueta, campo in self.campos:
            layout.addWidget(etiqueta)
            layout.addWidget(campo)

        self.resultado = QLabel("Ingrese los datos y pulse Calcular.")
        self.resultado.setWordWrap(True)
        layout.addWidget(self.resultado)

        boton = QPushButton("Calcular")
        layout.addWidget(boton)

        self.modo.currentIndexChanged.connect(self.actualizar_modo)
        boton.clicked.connect(self.realizar_calculo)

        self.actualizar_modo()

        return widget

    def actualizar_modo(self, *_args) -> None:
        """Habilita únicamente los campos correspondientes al modo elegido."""
        modo = self.modo.currentIndex()

        campos_habilitados = {
            0: (self.longitud, self.carga),
            1: (self.longitud, self.carga, self.posicion),
            2: (
                self.longitud,
                self.carga_por_metro,
                self.inicio,
                self.fin,
            ),
        }

        habilitados = campos_habilitados[modo]

        for etiqueta, campo in self.campos:
            activo = campo in habilitados
            etiqueta.setEnabled(activo)
            campo.setEnabled(activo)

        self.resultado.setText("Ingrese los datos y pulse Calcular.")

    def realizar_calculo(self) -> None:
        """Ejecuta el cálculo según el tipo de carga seleccionado."""
        try:
            modo = self.modo.currentIndex()

            longitud = float(self.longitud.text())

            if modo == 0:
                carga = float(self.carga.text())

                reacciones = calcular_reacciones(
                    longitud,
                    carga,
                )

                ra = reacciones["Ra"]
                rb = reacciones["Rb"]

            elif modo == 1:
                carga = float(self.carga.text())
                posicion = float(self.posicion.text())

                reacciones = calcular_reacciones(
                    longitud,
                    carga,
                    posicion,
                )

                ra = reacciones["Ra"]
                rb = reacciones["Rb"]

            else:
                carga_por_metro = float(self.carga_por_metro.text())
                inicio = float(self.inicio.text())
                fin = float(self.fin.text())

                reacciones = calcular_reacciones_carga_parcial(
                    longitud,
                    carga_por_metro,
                    inicio,
                    fin,
                )

                ra = reacciones["reaccion_izquierda"]
                rb = reacciones["reaccion_derecha"]

            self.resultado.setText(
                "RESULTADOS\n"
                f"Reacción en apoyo A (Ra): "
                f"{_formatear_resultado(ra)} kN\n"
                f"Reacción en apoyo B (Rb): "
                f"{_formatear_resultado(rb)} kN"
            )

        except ValueError as error:
            self.resultado.setText(f"Error en el cálculo: {error}")
