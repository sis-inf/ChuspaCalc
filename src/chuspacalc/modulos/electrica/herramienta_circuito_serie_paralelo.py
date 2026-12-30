"""Interfaz gráfica para calcular resistencias y capacitancias equivalentes."""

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
from chuspacalc.modulos.electrica.circuito_serie_paralelo import (
    capacitancia_paralelo,
    capacitancia_serie,
    resistencia_paralelo,
    resistencia_serie,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


class HerramientaCircuitoSerieParalelo(Herramienta):
    """Calcula equivalentes de resistencias y capacitancias."""

    nombre = "Serie y paralelo"
    carrera = Carrera.ELECTRICA
    descripcion = (
        "Calcula resistencias y capacitancias equivalentes "
        "en circuitos en serie y paralelo."
    )

    _tipo_componente: QComboBox
    _tipo_conexion: QComboBox
    _valores_input: QLineEdit
    _resultado_output: QLabel
    _error_label: QLabel

    def crear_widget(self) -> QWidget:
        """Construye la interfaz gráfica de la herramienta."""
        widget = QWidget()
        root = QVBoxLayout()
        root.setSpacing(10)

        root.addWidget(QLabel("Tipo de componente:"))
        self._tipo_componente = QComboBox()
        self._tipo_componente.addItems(["Resistencias", "Capacitancias"])
        root.addWidget(self._tipo_componente)

        root.addWidget(QLabel("Tipo de conexión:"))
        self._tipo_conexion = QComboBox()
        self._tipo_conexion.addItems(["Serie", "Paralelo"])
        root.addWidget(self._tipo_conexion)

        root.addWidget(QLabel("Valores separados por comas:"))
        self._valores_input = QLineEdit()
        self._valores_input.setPlaceholderText("Ejemplo: 100, 200, 300")
        self._valores_input.returnPressed.connect(self._calcular)
        root.addWidget(self._valores_input)

        boton_calcular = QPushButton("Calcular")
        boton_calcular.clicked.connect(self._calcular)
        root.addWidget(boton_calcular)

        root.addWidget(QLabel("Resultado:"))
        self._resultado_output = QLabel("—")
        root.addWidget(self._resultado_output)

        self._error_label = QLabel("")
        self._error_label.setStyleSheet("color: red;")
        self._error_label.setWordWrap(True)
        root.addWidget(self._error_label)

        root.addStretch()
        widget.setLayout(root)
        return widget

    def _calcular(self) -> None:
        """Calcula el equivalente y muestra el resultado o el error."""
        self._error_label.clear()
        self._resultado_output.setText("")

        try:
            texto = self._valores_input.text().strip()
            if not texto:
                raise ErrorValidacion("Debes ingresar al menos dos valores.")

            valores = [float(valor.strip()) for valor in texto.split(",")]

            funciones = {
                ("Resistencias", "Serie"): resistencia_serie,
                ("Resistencias", "Paralelo"): resistencia_paralelo,
                ("Capacitancias", "Serie"): capacitancia_serie,
                ("Capacitancias", "Paralelo"): capacitancia_paralelo,
            }

            clave = (
                self._tipo_componente.currentText(),
                self._tipo_conexion.currentText(),
            )
            resultado = funciones[clave](*valores)

        except (ValueError, OverflowError) as error:
            self._error_label.setText(str(error))
            return

        unidad = "Ω" if clave[0] == "Resistencias" else "F"
        self._resultado_output.setText(f"{resultado:.10g} {unidad}")
