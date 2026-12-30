"""
Herramienta de Diseño Vial para ChuspaCalc.
"""

import math

from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from chuspacalc.core.carrera import Carrera
from chuspacalc.core.herramienta import Herramienta
from chuspacalc.modulos.civil.diseno_vial import (
    ErrorDisenoVial,
    calcular_pendiente,
    calcular_peralte_curva,
)
from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
    validar_rango,
)


def _calcular_diseno_vial(
    elevacion_inicial: float,
    elevacion_final: float,
    distancia_horizontal: float,
    velocidad_diseno: float,
    radio_curva: float,
    friccion_lateral: float,
) -> tuple[float, float]:
    """Valida las entradas y obtiene resultados finitos para ambas interfaces."""
    inicial = validar_numero(elevacion_inicial, "elevacion_inicial")
    final = validar_numero(elevacion_final, "elevacion_final")
    positivos = {
        "distancia_horizontal": distancia_horizontal,
        "velocidad_diseno": velocidad_diseno,
        "radio_curva": radio_curva,
    }
    for nombre, valor in positivos.items():
        numero = validar_numero(valor, nombre)
        if numero <= 0:
            raise ErrorValidacion(f"El valor de '{nombre}' debe ser mayor que cero.")
        positivos[nombre] = numero
    friccion = validar_rango(friccion_lateral, "friccion_lateral", minimo=0.0)

    try:
        pendiente = calcular_pendiente(
            inicial,
            final,
            positivos["distancia_horizontal"],
        )
        peralte = calcular_peralte_curva(
            positivos["velocidad_diseno"], positivos["radio_curva"], friccion
        )
    except (ErrorDisenoVial, OverflowError, ZeroDivisionError) as error:
        raise ErrorValidacion(
            "Los datos de diseño vial están fuera del rango de cálculo permitido."
        ) from error
    if not math.isfinite(pendiente) or not math.isfinite(peralte):
        raise ErrorValidacion(
            "La pendiente y el peralte deben tener resultados finitos.",
        )
    return pendiente, peralte


class HerramientaDisenoVial(Herramienta):
    nombre: str = "Diseño Vial"
    carrera: Carrera = Carrera.CIVIL
    descripcion: str = "Calcula pendiente y peralte de curva para diseño vial."

    def crear_widget(self) -> QWidget:
        widget = QWidget()
        root = QVBoxLayout()
        root.setSpacing(10)

        ayuda = QLabel(
            "Ingresa datos de rasante y curva para calcular pendiente y peralte.",
        )
        ayuda.setWordWrap(True)
        root.addWidget(ayuda)

        self._campos: dict[str, QLineEdit] = {}
        for etiqueta, clave, placeholder in [
            ("Elevación inicial (m)", "elevacion_inicial", "Ej: 100"),
            ("Elevación final (m)", "elevacion_final", "Ej: 105"),
            ("Dist. horizontal (m)", "distancia_horizontal", "Ej: 200"),
            ("Vel. diseño (km/h)", "velocidad_diseno", "Ej: 60"),
            ("Radio curva (m)", "radio_curva", "Ej: 120"),
            ("Fricción lateral", "friccion_lateral", "Ej: 0.15"),
        ]:
            fila = QHBoxLayout()
            lab = QLabel(etiqueta)
            lab.setFixedWidth(180)
            campo = QLineEdit()
            campo.setPlaceholderText(placeholder)
            if clave == "friccion_lateral":
                campo.setText("0.15")
            fila.addWidget(lab)
            fila.addWidget(campo)
            root.addLayout(fila)
            self._campos[clave] = campo

        botones = QHBoxLayout()
        btn_calc = QPushButton("Calcular")
        btn_calc.clicked.connect(self._calcular)
        btn_lim = QPushButton("Limpiar")
        btn_lim.clicked.connect(self._limpiar)
        botones.addWidget(btn_calc)
        botones.addWidget(btn_lim)
        root.addLayout(botones)

        self._resultado = QLineEdit()
        self._resultado.setReadOnly(True)
        self._resultado.setPlaceholderText("—")
        root.addWidget(self._resultado)

        self._error = QLabel("")
        self._error.setStyleSheet("color: red;")
        self._error.setWordWrap(True)
        root.addWidget(self._error)

        root.addStretch()
        widget.setLayout(root)
        return widget

    def _leer_campo(self, clave: str) -> float:
        """Lee un campo numérico; la fricción vacía conserva el valor por defecto."""
        texto = self._campos[clave].text().strip()
        if not texto:
            if clave == "friccion_lateral":
                return 0.15
            raise ErrorValidacion(f"El campo '{clave}' es obligatorio.")
        try:
            return float(texto)
        except ValueError as error:
            raise ErrorValidacion(
                f"El campo '{clave}' debe contener un número válido.",
            ) from error

    def _calcular(self) -> None:
        self._error.setText("")
        self._resultado.clear()
        try:
            vals = {clave: self._leer_campo(clave) for clave in self._campos}
            pendiente, peralte = _calcular_diseno_vial(
                vals["elevacion_inicial"],
                vals["elevacion_final"],
                vals["distancia_horizontal"],
                vals["velocidad_diseno"],
                vals["radio_curva"],
                vals["friccion_lateral"],
            )
            self._resultado.setText(
                f"PENDIENTE: {pendiente:.2f}% | PERALTE: {peralte:.4f}",
            )
        except ErrorValidacion as e:
            self._error.setText(f"Error: {e}")
        except Exception as e:
            self._error.setText(f"Error: {e}")

    def _limpiar(self) -> None:
        self._error.setText("")
        self._resultado.clear()
        for c in self._campos.values():
            if c.placeholderText() != "Ej: 0.15":
                c.clear()


def herramienta_diseno_vial(
    elevacion_inicial: float,
    elevacion_final: float,
    distancia_horizontal: float,
    velocidad_diseno: float,
    radio_curva: float,
    friccion_lateral: float = 0.15,
) -> str:
    """Devuelve pendiente y peralte formateados para datos válidos.

    Las elevaciones pueden ser negativas. Distancia, velocidad y radio deben
    ser positivos, y la fricción no negativa. Todas las entradas deben ser
    int o float finitos; los booleanos y los textos no son entradas numéricas.

    Raises:
        ErrorValidacion: Si una entrada no cumple su dominio o el cálculo
            no produce resultados finitos representables.
    """
    pendiente, peralte = _calcular_diseno_vial(
        elevacion_inicial,
        elevacion_final,
        distancia_horizontal,
        velocidad_diseno,
        radio_curva,
        friccion_lateral,
    )
    return f"PENDIENTE: {pendiente:.2f}%\nPERALTE: {peralte:.4f}"
