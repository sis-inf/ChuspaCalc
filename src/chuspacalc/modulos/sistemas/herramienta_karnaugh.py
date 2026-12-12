from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from chuspacalc.core.carrera import Carrera
from chuspacalc.core.herramienta import Herramienta
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion
from chuspacalc.modulos.sistemas.karnaugh import (
    generar_mapa_karnaugh,
    simplificar_expresion,
)

MIN_VARIABLES = 2
MAX_VARIABLES = 4


def validar_num_variables(num_vars: int) -> int:
    """Valida que el número de variables sea un entero dentro del rango permitido."""
    if isinstance(num_vars, bool) or not isinstance(num_vars, int):
        raise ErrorValidacion(
            f"El número de variables debe ser un entero, se recibió {type(num_vars).__name__}."
        )
    if not MIN_VARIABLES <= num_vars <= MAX_VARIABLES:
        raise ErrorValidacion(
            f"El número de variables debe estar entre {MIN_VARIABLES} y "
            f"{MAX_VARIABLES}, se recibió {num_vars}."
        )
    return num_vars


def parsear_minterms(texto: str, num_vars: int) -> list[int]:
    """Convierte '0,1,3' en una lista de enteros validando el dominio."""
    validar_num_variables(num_vars)
    if not isinstance(texto, str):
        raise ErrorValidacion(
            "Los minterms deben ingresarse como texto separado por comas."
        )

    total = 2**num_vars
    minterms: list[int] = []
    for parte in texto.split(","):
        parte = parte.strip()
        if not parte:
            continue
        try:
            valor = int(parte)
        except ValueError:
            raise ErrorValidacion(f"'{parte}' no es un entero válido.") from None
        if not 0 <= valor < total:
            raise ErrorValidacion(
                f"El minterm {valor} está fuera de rango para {num_vars} "
                f"variables (0 a {total - 1})."
            )
        minterms.append(valor)

    if not minterms:
        raise ErrorValidacion("Ingresa al menos un minterm, ej: 0,1,3.")
    return minterms


class HerramientaKarnaugh(Herramienta):
    nombre = "Mapas de Karnaugh"

    carrera = Carrera.SISTEMAS

    descripcion = (
        "Genera mapas de Karnaugh y realiza simplificaciones básicas de "
        "expresiones booleanas."
    )

    def crear_widget(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)

        titulo = QLabel("Mapas de Karnaugh - Simplificación")
        layout.addWidget(titulo)

        fila = QHBoxLayout()
        fila.addWidget(QLabel("N° variables (2-4):"))
        spin_vars = QSpinBox()
        spin_vars.setRange(MIN_VARIABLES, MAX_VARIABLES)
        spin_vars.setValue(3)
        fila.addWidget(spin_vars)

        fila.addWidget(QLabel("Minterms ej: 0,1,3:"))
        input_minterms = QLineEdit()
        input_minterms.setPlaceholderText("Ej: 0,1,2,5,6,7")
        fila.addWidget(input_minterms)
        layout.addLayout(fila)

        btn = QPushButton("Generar Mapa")
        layout.addWidget(btn)

        tabla = QTableWidget()
        layout.addWidget(tabla)

        resultado = QLabel("Expresión simplificada: -")
        layout.addWidget(resultado)

        def on_generar() -> None:
            try:
                num_vars = validar_num_variables(spin_vars.value())
                minterms = parsear_minterms(input_minterms.text(), num_vars)

                total = 2**num_vars
                tabla_verdad = [0] * total
                for m in minterms:
                    tabla_verdad[m] = 1

                mapa = generar_mapa_karnaugh(tabla_verdad, num_vars)
                expr = simplificar_expresion(mapa)

                # Visualizar mapa
                if isinstance(mapa, list) and mapa and isinstance(mapa[0], list):
                    tabla.setRowCount(len(mapa))
                    tabla.setColumnCount(len(mapa[0]))
                    for i, row in enumerate(mapa):
                        for j, val in enumerate(row):
                            tabla.setItem(i, j, QTableWidgetItem(str(val)))
                else:
                    tabla.setRowCount(1)
                    tabla.setColumnCount(len(mapa) if isinstance(mapa, list) else 1)
                    if isinstance(mapa, list):
                        for j, val in enumerate(mapa):
                            tabla.setItem(0, j, QTableWidgetItem(str(val)))
                    else:
                        tabla.setItem(0, 0, QTableWidgetItem(str(mapa)))

                resultado.setText(f"Expresión simplificada: {expr}")
            except ErrorValidacion as e:
                resultado.setText(f"Error de validación: {e}")
            except Exception as e:
                resultado.setText(f"Error: {e}")

        btn.clicked.connect(on_generar)

        return widget
