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
from chuspacalc.modulos.electrica.divisor_tension import (
    _validar_positivo,
    _valor_resistencia_r2,
    _valor_tension_salida,
)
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
    r1 = _validar_positivo(r1, "r1")
    r2 = _validar_positivo(r2, "r2")

    return _valor_tension_salida(vin, r1, r2)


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
    r1 = _validar_positivo(r1, "r1")

    if vin <= vout:
        raise ErrorValidacion("V_in debe ser mayor que V_out.")

    return _valor_resistencia_r2(vin, vout, r1)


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
    r2 = _validar_positivo(r2, "r2")

    if vout <= 0:
        raise ErrorValidacion("V_out debe ser mayor que cero.")

    if vout > vin:
        raise ErrorValidacion("V_out no puede ser mayor que V_in.")

    return _resultado_finito(r2 * (vin - vout) / vout)


def _formatear_resultado(valor: float) -> str:
    return str(valor) if abs(valor) >= 1e16 else f"{valor:.2f}"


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

    def realizar_calculo(self) -> None:
        try:
            modo = self.modo.currentIndex()

            if modo == 0:
                vin = float(self.vin.text())
                r1 = float(self.r1.text())
                r2 = float(self.r2.text())

                resultado = calcular_vout(vin, r1, r2)
                self.vout.setText(_formatear_resultado(resultado))

            elif modo == 1:
                vin = float(self.vin.text())
                vout = float(self.vout.text())
                r1 = float(self.r1.text())

                resultado = calcular_r2(vin, vout, r1)
                self.r2.setText(_formatear_resultado(resultado))

            else:
                vin = float(self.vin.text())
                vout = float(self.vout.text())
                r2 = float(self.r2.text())

                resultado = calcular_r1(vin, vout, r2)
                self.r1.setText(_formatear_resultado(resultado))

        except ValueError as error:
            QMessageBox.warning(None, "Error", str(error))
