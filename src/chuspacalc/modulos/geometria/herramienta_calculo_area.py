import math
from collections.abc import Callable
from numbers import Real
from typing import Any, TypedDict

try:
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import (
        QComboBox,
        QFormLayout,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QMessageBox,
        QPushButton,
        QVBoxLayout,
        QWidget,
    )
except ModuleNotFoundError:  # pragma: no cover
    Qt = None  # type: ignore[assignment]
    QComboBox = QFormLayout = QHBoxLayout = QLabel = QLineEdit = object  # type: ignore[misc,assignment]
    QMessageBox = QPushButton = QVBoxLayout = QWidget = object  # type: ignore[misc,assignment]

from chuspacalc.core.carrera import Carrera
from chuspacalc.core.herramienta import Herramienta
from chuspacalc.modulos.geometria.calculo_area import (
    area_circulo,
    area_rectangulo,
    area_trapecio,
    area_triangulo,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


class ConfigFigura(TypedDict):
    campos: list[tuple[str, str]]
    calcular: Callable[[list[float]], float]


def validar_parametro_numerico(valor: Any, nombre: str) -> float:
    """Valida que un parámetro sea real, finito (excluyendo bool) y positivo."""
    if isinstance(valor, bool) or not isinstance(valor, Real):
        raise ErrorValidacion(f"El parámetro '{nombre}' debe ser un número real válido.")

    numero = float(valor)
    if not math.isfinite(numero):
        raise ErrorValidacion(f"El parámetro '{nombre}' debe ser un número finito.")

    if numero <= 0.0:
        raise ErrorValidacion(f"El parámetro '{nombre}' debe ser mayor que cero.")

    return numero


def validar_parametros_area(valores: list[Any], campos: list[tuple[str, str]]) -> list[float]:
    """Valida todos los parámetros numéricos de entrada según los campos de la figura."""
    if len(valores) != len(campos):
        raise ErrorValidacion(
            f"Se esperaban {len(campos)} parámetros y se recibieron {len(valores)}."
        )

    validados: list[float] = []
    for valor, (nombre_campo, _) in zip(valores, campos):
        validados.append(validar_parametro_numerico(valor, nombre_campo))
    return validados


def _calcular_triangulo(valores: list[float]) -> float:
    base, altura = validar_parametros_area(valores, _FIGURAS["Triángulo"]["campos"])
    resultado = float(area_triangulo(base, altura))
    if not math.isfinite(resultado):
        raise ErrorValidacion("El área calculada del triángulo no es un número finito.")
    return resultado


def _calcular_circulo(valores: list[float]) -> float:
    (radio,) = validar_parametros_area(valores, _FIGURAS["Círculo"]["campos"])
    resultado = float(area_circulo(radio))
    if not math.isfinite(resultado):
        raise ErrorValidacion("El área calculada del círculo no es un número finito.")
    return resultado


def _calcular_rectangulo(valores: list[float]) -> float:
    base, altura = validar_parametros_area(valores, _FIGURAS["Rectángulo"]["campos"])
    resultado = float(area_rectangulo(base, altura))
    if not math.isfinite(resultado):
        raise ErrorValidacion("El área calculada del rectángulo no es un número finito.")
    return resultado


def _calcular_trapecio(valores: list[float]) -> float:
    base_mayor, base_menor, altura = validar_parametros_area(
        valores, _FIGURAS["Trapecio"]["campos"]
    )
    resultado = float(area_trapecio(base_mayor, base_menor, altura))
    if not math.isfinite(resultado):
        raise ErrorValidacion("El área calculada del trapecio no es un número finito.")
    return resultado


def calcular_area_figura(figura: str, valores: list[Any]) -> float:
    """Calcula el área de una figura geométrica validando entradas y resultado."""
    if figura not in _FIGURAS:
        raise ErrorValidacion(f"Figura geométrica no soportada: '{figura}'.")

    config = _FIGURAS[figura]
    validados = validar_parametros_area(valores, config["campos"])
    resultado = float(config["calcular"](validados))
    if not math.isfinite(resultado):
        raise ErrorValidacion(f"El área calculada para '{figura}' no es un número finito.")
    return resultado


_MAX_CAMPOS = 3  # Número máximo de campos entre todas las figuras

# Configuración de cada figura: nombre visible -> (campos requeridos, función de cálculo)
_FIGURAS: dict[str, ConfigFigura] = {
    "Triángulo": {
        "campos": [("Base", "m"), ("Altura", "m")],
        "calcular": _calcular_triangulo,
    },
    "Círculo": {
        "campos": [("Radio", "m")],
        "calcular": _calcular_circulo,
    },
    "Rectángulo": {
        "campos": [("Base", "m"), ("Altura", "m")],
        "calcular": _calcular_rectangulo,
    },
    "Trapecio": {
        "campos": [("Base mayor", "m"), ("Base menor", "m"), ("Altura", "m")],
        "calcular": _calcular_trapecio,
    },
}


class HerramientaCalculoArea(Herramienta):
    nombre = "Cálculo de áreas"
    carrera = Carrera.GEOMETRIA
    descripcion = (
        "Calcula el área de figuras geométricas básicas: "
        "triángulo, círculo, rectángulo y trapecio."
    )

    def crear_widget(self) -> QWidget:
        widget = QWidget()
        root = QVBoxLayout()
        root.setSpacing(12)

        # -- Selector de figura --
        figura_layout = QHBoxLayout()
        figura_layout.addWidget(QLabel("Figura:"))
        self.figura_combo = QComboBox()
        self.figura_combo.addItems(list(_FIGURAS.keys()))
        self.figura_combo.currentTextChanged.connect(self._actualizar_campos)
        figura_layout.addWidget(self.figura_combo)
        root.addLayout(figura_layout)

        # -- Formulario dinámico de campos --
        self.form_layout = QFormLayout()
        self.form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        self._labels: list[QLabel] = []
        self._inputs: list[QLineEdit] = []

        for _ in range(_MAX_CAMPOS):
            label = QLabel()
            campo = QLineEdit()
            campo.setPlaceholderText("Ingrese el valor")
            campo.textChanged.connect(self._limpiar_resultado)
            self.form_layout.addRow(label, campo)
            self._labels.append(label)
            self._inputs.append(campo)

        root.addLayout(self.form_layout)

        # -- Botón calcular --
        self.btn_calcular = QPushButton("Calcular área")
        self.btn_calcular.clicked.connect(self._calcular)
        root.addWidget(self.btn_calcular)

        # -- Resultado --
        resultado_row = QHBoxLayout()
        resultado_row.addWidget(QLabel("Resultado:"))
        self.resultado_output = QLineEdit()
        self.resultado_output.setReadOnly(True)
        self.resultado_output.setPlaceholderText("-")
        resultado_row.addWidget(self.resultado_output)
        resultado_row.addWidget(QLabel("m²"))
        root.addLayout(resultado_row)

        # -- Etiqueta de error --
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red;")
        root.addWidget(self.error_label)

        root.addStretch()
        widget.setLayout(root)
        self._actualizar_campos()
        return widget

    # -- Helpers internos --

    def _actualizar_campos(self) -> None:
        """Muestra u oculta campos según la figura seleccionada."""
        figura = self.figura_combo.currentText()
        config = _FIGURAS[figura]

        self.resultado_output.clear()
        self.error_label.setText("")

        for i, (label, campo) in enumerate(zip(self._labels, self._inputs)):
            if i < len(config["campos"]):
                nombre_campo, unidad = config["campos"][i]
                label.setText(f"{nombre_campo} ({unidad}):")
                label.setVisible(True)
                campo.setVisible(True)
                campo.clear()
            else:
                label.setVisible(False)
                campo.setVisible(False)
                campo.clear()

    def _limpiar_resultado(self) -> None:
        self.resultado_output.clear()
        self.error_label.setText("")

    def _calcular(self) -> None:
        """Lee los campos, valida y muestra el resultado."""
        figura = self.figura_combo.currentText()
        config = _FIGURAS[figura]
        n_campos = len(config["campos"])

        valores_raw: list[Any] = []
        for i in range(n_campos):
            texto = self._inputs[i].text().strip()
            if not texto:
                self.error_label.setText(
                    f"Error: el campo «{config['campos'][i][0]}» está vacío."
                )
                return

            try:
                valor = float(texto)
            except ValueError:
                self.error_label.setText(
                    f"Error: «{texto}» no es un número válido."
                )
                return

            valores_raw.append(valor)

        try:
            resultado = calcular_area_figura(figura, valores_raw)
        except ErrorValidacion as exc:
            self.error_label.setText(f"Error: {exc}")
            return
        except Exception as exc:
            QMessageBox.critical(None, "Error inesperado", str(exc))
            return

        self.error_label.setText("")
        self.resultado_output.setText(f"{resultado:.6f}")