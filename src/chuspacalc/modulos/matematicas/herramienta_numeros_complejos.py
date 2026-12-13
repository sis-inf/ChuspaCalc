import math

from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from chuspacalc.core.carrera import Carrera
from chuspacalc.core.herramienta import Herramienta
from chuspacalc.modulos.matematicas import numeros_complejos
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

# Clave de la operación: (texto del selector, etiquetas de los campos).
# Cada etiqueta corresponde a una fila de dos campos; la segunda fila solo
# se muestra en las operaciones con dos números.
_OPERACIONES: dict[str, tuple[str, tuple[tuple[str, str], ...]]] = {
    "sumar": (
        "Suma (a + b)",
        (
            ("a: parte real", "a: parte imaginaria"),
            ("b: parte real", "b: parte imaginaria"),
        ),
    ),
    "restar": (
        "Resta (a − b)",
        (
            ("a: parte real", "a: parte imaginaria"),
            ("b: parte real", "b: parte imaginaria"),
        ),
    ),
    "multiplicar": (
        "Producto (a × b)",
        (
            ("a: parte real", "a: parte imaginaria"),
            ("b: parte real", "b: parte imaginaria"),
        ),
    ),
    "dividir": (
        "División (a ÷ b)",
        (
            ("a: parte real", "a: parte imaginaria"),
            ("b: parte real", "b: parte imaginaria"),
        ),
    ),
    "modulo": ("Módulo |z|", (("z: parte real", "z: parte imaginaria"),)),
    "conjugado": ("Conjugado de z", (("z: parte real", "z: parte imaginaria"),)),
    "a_polar": ("Rectangular a polar", (("z: parte real", "z: parte imaginaria"),)),
    "a_rectangular": ("Polar a rectangular", (("Módulo r", "Ángulo θ (radianes)"),)),
}


def _formatear_real(valor: float) -> str:
    # Sumar 0.0 convierte -0.0 en 0.0.
    return f"{valor + 0.0:.10g}"


def _formatear_complejo(valor: complex) -> str:
    signo = "-" if valor.imag < 0 else "+"
    return (
        f"{_formatear_real(valor.real)} {signo} " f"{_formatear_real(abs(valor.imag))}i"
    )


class HerramientaNumerosComplejos(Herramienta):
    nombre = "Números complejos"

    carrera = Carrera.MATEMATICAS

    descripcion = (
        "Operaciones con números complejos: suma, resta, "
        "producto, división, módulo, conjugado y "
        "conversiones entre forma rectangular y polar."
    )

    _operacion: QComboBox
    _campos: list[tuple[QLineEdit, QLineEdit]]
    _etiquetas: list[tuple[QLabel, QLabel]]
    _fila_b: QWidget
    _resultado_output: QLineEdit
    _error_label: QLabel

    def crear_widget(self) -> QWidget:
        widget = QWidget()
        root = QVBoxLayout()
        root.setSpacing(10)

        ayuda = QLabel(
            "Selecciona la operación, ingresa las partes de cada número "
            "y pulsa Calcular."
        )
        ayuda.setWordWrap(True)
        root.addWidget(ayuda)

        fila_operacion = QHBoxLayout()
        fila_operacion.addWidget(QLabel("Operación:"))

        self._operacion = QComboBox()
        for clave, (texto, _) in _OPERACIONES.items():
            self._operacion.addItem(texto, clave)

        fila_operacion.addWidget(self._operacion)
        root.addLayout(fila_operacion)

        self._campos = []
        self._etiquetas = []
        filas: list[QWidget] = []

        for _ in range(2):
            fila = QWidget()
            layout_fila = QHBoxLayout(fila)
            layout_fila.setContentsMargins(0, 0, 0, 0)

            etiquetas: list[QLabel] = []
            campos: list[QLineEdit] = []

            for _ in range(2):
                etiqueta = QLabel()
                etiqueta.setFixedWidth(150)

                campo = QLineEdit()
                campo.setPlaceholderText("Ingresa un valor")
                campo.returnPressed.connect(self._calcular)

                layout_fila.addWidget(etiqueta)
                layout_fila.addWidget(campo)
                etiquetas.append(etiqueta)
                campos.append(campo)

            root.addWidget(fila)
            filas.append(fila)
            self._etiquetas.append((etiquetas[0], etiquetas[1]))
            self._campos.append((campos[0], campos[1]))

        self._fila_b = filas[1]

        botones = QHBoxLayout()

        btn_calcular = QPushButton("Calcular")
        btn_calcular.clicked.connect(self._calcular)

        btn_limpiar = QPushButton("Limpiar")
        btn_limpiar.clicked.connect(self._limpiar)

        botones.addWidget(btn_calcular)
        botones.addWidget(btn_limpiar)
        root.addLayout(botones)

        fila_resultado = QHBoxLayout()
        fila_resultado.addWidget(QLabel("Resultado:"))

        self._resultado_output = QLineEdit()
        self._resultado_output.setReadOnly(True)
        self._resultado_output.setPlaceholderText("—")

        fila_resultado.addWidget(self._resultado_output)
        root.addLayout(fila_resultado)

        self._error_label = QLabel("")
        self._error_label.setStyleSheet("color: red;")
        self._error_label.setWordWrap(True)
        root.addWidget(self._error_label)

        self._operacion.currentIndexChanged.connect(self._actualizar_campos)
        self._actualizar_campos()

        root.addStretch()
        widget.setLayout(root)

        return widget

    def _actualizar_campos(self, indice: int = -1) -> None:
        """Muestra los campos y etiquetas de la operación seleccionada."""
        _, filas = _OPERACIONES[self._operacion.currentData()]

        for numero, (etiqueta_1, etiqueta_2) in enumerate(filas):
            self._etiquetas[numero][0].setText(f"{etiqueta_1}:")
            self._etiquetas[numero][1].setText(f"{etiqueta_2}:")

        self._fila_b.setVisible(len(filas) == 2)

        # Evitar mostrar un resultado de otra operación.
        self._resultado_output.clear()
        self._error_label.clear()

    def _leer_valor(self, campo: QLineEdit, etiqueta: QLabel) -> float:
        """Lee un campo numérico; lanza ErrorValidacion si no es válido."""
        nombre = etiqueta.text().rstrip(":")
        texto = campo.text().strip()

        if texto == "":
            raise ErrorValidacion(f"Completa el campo «{nombre}».")

        try:
            valor = float(texto)
        except ValueError:
            raise ErrorValidacion(f"«{texto}» no es un número válido.") from None

        if not math.isfinite(valor):
            raise ErrorValidacion("Ingresa valores numéricos finitos.")

        return valor

    def _leer_fila(self, numero: int) -> tuple[float, float]:
        campo_1, campo_2 = self._campos[numero]
        etiqueta_1, etiqueta_2 = self._etiquetas[numero]
        return (
            self._leer_valor(campo_1, etiqueta_1),
            self._leer_valor(campo_2, etiqueta_2),
        )

    def _calcular(self) -> None:
        """Valida las entradas y ejecuta la operación seleccionada."""
        self._error_label.clear()
        self._resultado_output.clear()

        operacion = self._operacion.currentData()

        try:
            primero = self._leer_fila(0)

            if operacion == "a_rectangular":
                resultado = _formatear_complejo(
                    numeros_complejos.polar_a_rectangular(*primero)
                )
            elif operacion in ("sumar", "restar", "multiplicar", "dividir"):
                a = complex(*primero)
                b = complex(*self._leer_fila(1))
                funcion = getattr(numeros_complejos, operacion)
                resultado = _formatear_complejo(funcion(a, b))
            elif operacion == "modulo":
                resultado = _formatear_real(numeros_complejos.modulo(complex(*primero)))
            elif operacion == "conjugado":
                resultado = _formatear_complejo(
                    numeros_complejos.conjugado(complex(*primero))
                )
            else:
                r, theta = numeros_complejos.rectangular_a_polar(complex(*primero))
                resultado = (
                    f"r = {_formatear_real(r)}, " f"θ = {_formatear_real(theta)} rad"
                )
        except ErrorValidacion as error:
            self._error_label.setText(f"Error: {error}")
            return

        self._resultado_output.setText(resultado)

    def _limpiar(self) -> None:
        """Limpia las entradas, el resultado y los errores."""
        for campo_1, campo_2 in self._campos:
            campo_1.clear()
            campo_2.clear()

        self._resultado_output.clear()
        self._error_label.clear()
