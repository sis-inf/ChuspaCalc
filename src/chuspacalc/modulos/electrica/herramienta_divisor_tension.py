import math

from PySide6.QtWidgets import (
    QComboBox,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from chuspacalc.core.carrera import Carrera
from chuspacalc.core.herramienta import Herramienta
from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)


def _resultado_finito(valor: float) -> float:
    """Verifica que el resultado de un cálculo sea finito.

    Args:
        valor: Resultado a comprobar.

    Returns:
        El mismo valor, si es finito.

    Raises:
        ErrorValidacion: Si el resultado es infinito o NaN (desbordamiento).
    """
    if not math.isfinite(valor):
        raise ErrorValidacion("El resultado excede el rango numérico.")
    return valor


def calcular_vout(vin: float, r1: float, r2: float) -> float:
    """Calcula la tensión de salida Vout = Vin * R2 / (R1 + R2).

    Args:
        vin: Tensión de entrada en voltios.
        r1: Resistencia R1 en ohmios (> 0).
        r2: Resistencia R2 en ohmios (> 0).

    Returns:
        Tensión de salida en voltios.

    Raises:
        ErrorValidacion: Si algún dato no es un número real finito, si las
            resistencias no son positivas o si el resultado no es finito.
    """
    vin = validar_numero(vin, "V_in")
    r1 = validar_numero(r1, "R1")
    r2 = validar_numero(r2, "R2")

    if r1 <= 0 or r2 <= 0:
        raise ErrorValidacion("Las resistencias deben ser positivas.")

    return _resultado_finito(vin * r2 / (r1 + r2))


def calcular_r2(vin: float, vout: float, r1: float) -> float:
    """Calcula R2 = (Vout * R1) / (Vin - Vout).

    Args:
        vin: Tensión de entrada en voltios.
        vout: Tensión de salida en voltios (menor que ``vin``).
        r1: Resistencia R1 en ohmios (> 0).

    Returns:
        Resistencia R2 en ohmios.

    Raises:
        ErrorValidacion: Si algún dato no es un número real finito, si R1 no
            es positiva, si ``vin`` no es mayor que ``vout`` o si el
            resultado no es finito.
    """
    vin = validar_numero(vin, "V_in")
    vout = validar_numero(vout, "V_out")
    r1 = validar_numero(r1, "R1")

    if r1 <= 0:
        raise ErrorValidacion("R1 debe ser positiva.")

    if vin <= vout:
        raise ErrorValidacion("V_in debe ser mayor que V_out.")

    return _resultado_finito((vout * r1) / (vin - vout))


def calcular_r1(vin: float, vout: float, r2: float) -> float:
    """Calcula R1 = R2 * (Vin - Vout) / Vout.

    Args:
        vin: Tensión de entrada en voltios.
        vout: Tensión de salida en voltios (> 0 y no mayor que ``vin``).
        r2: Resistencia R2 en ohmios (> 0).

    Returns:
        Resistencia R1 en ohmios.

    Raises:
        ErrorValidacion: Si algún dato no es un número real finito, si R2 o
            ``vout`` no son positivos, si ``vout`` supera a ``vin`` o si el
            resultado no es finito.
    """
    vin = validar_numero(vin, "V_in")
    vout = validar_numero(vout, "V_out")
    r2 = validar_numero(r2, "R2")

    if r2 <= 0:
        raise ErrorValidacion("R2 debe ser positiva.")

    if vout <= 0:
        raise ErrorValidacion("V_out debe ser mayor que cero.")

    if vout > vin:
        raise ErrorValidacion("V_out no puede ser mayor que V_in.")

    return _resultado_finito(r2 * (vin - vout) / vout)


class HerramientaDivisorTension(Herramienta):
    nombre = "Divisor de tensión"
    carrera = Carrera.ELECTRICA
    descripcion = (
        "Calcula el voltaje de salida o las resistencias "
        "necesarias en un divisor de tensión."
    )

    def crear_widget(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)

        self.modo = QComboBox()
        self.modo.addItems(
            [
                "Calcular V_out conociendo V_in, R1 y R2",
                "Calcular R2 conociendo V_in, V_out y R1",
                "Calcular R1 conociendo V_in, V_out y R2",
            ]
        )

        layout.addWidget(self.modo)

        esquema = QLabel("V_in ─[R1]─┬─[R2]─ GND\n" "           │\n" "          V_out")

        layout.addWidget(esquema)

        layout.addWidget(QLabel("V_in (V)"))
        self.vin = QLineEdit()
        layout.addWidget(self.vin)

        layout.addWidget(QLabel("V_out (V)"))
        self.vout = QLineEdit()
        layout.addWidget(self.vout)

        layout.addWidget(QLabel("R1 (Ω)"))
        self.r1 = QLineEdit()
        layout.addWidget(self.r1)

        layout.addWidget(QLabel("R2 (Ω)"))
        self.r2 = QLineEdit()
        layout.addWidget(self.r2)

        boton = QPushButton("Calcular")
        layout.addWidget(boton)

        self.modo.currentIndexChanged.connect(self.actualizar_modo)

        boton.clicked.connect(self.realizar_calculo)

        self.actualizar_modo()

        return widget

    def actualizar_modo(self) -> None:
        self.vin.setReadOnly(False)
        self.vout.setReadOnly(False)
        self.r1.setReadOnly(False)
        self.r2.setReadOnly(False)

        modo = self.modo.currentIndex()

        if modo == 0:
            self.vout.setReadOnly(True)

        elif modo == 1:
            self.r2.setReadOnly(True)

        else:
            self.r1.setReadOnly(True)

    @staticmethod
    def _leer_numero(campo: QLineEdit, nombre: str) -> float:
        texto = campo.text().strip()
        if not texto:
            raise ErrorValidacion(f"El campo {nombre} es obligatorio.")
        try:
            return float(texto)
        except ValueError:
            raise ErrorValidacion(
                f"El valor de {nombre} no es un número válido."
            ) from None

    def realizar_calculo(self) -> None:
        try:
            modo = self.modo.currentIndex()

            if modo == 0:
                vin = self._leer_numero(self.vin, "V_in")
                r1 = self._leer_numero(self.r1, "R1")
                r2 = self._leer_numero(self.r2, "R2")

                resultado = calcular_vout(vin, r1, r2)

                self.vout.setText(f"{resultado:.2f}")

            elif modo == 1:
                vin = self._leer_numero(self.vin, "V_in")
                vout = self._leer_numero(self.vout, "V_out")
                r1 = self._leer_numero(self.r1, "R1")

                resultado = calcular_r2(vin, vout, r1)

                self.r2.setText(f"{resultado:.2f}")

            else:
                vin = self._leer_numero(self.vin, "V_in")
                vout = self._leer_numero(self.vout, "V_out")
                r2 = self._leer_numero(self.r2, "R2")

                resultado = calcular_r1(vin, vout, r2)

                self.r1.setText(f"{resultado:.2f}")

        except ErrorValidacion as error:
            QMessageBox.warning(None, "Error", str(error))
