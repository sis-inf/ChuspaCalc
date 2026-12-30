import ast
import math
import operator
from collections.abc import Callable, Mapping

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
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

MAX_EXPRESSION_LENGTH = 512
MAX_AST_NODES = 128
MAX_AST_DEPTH = 24
MAX_ABS_RESULT = 1e100
MAX_ABS_EXPONENT = 100


class _EvaluadorMatematico:
    """Interpreta una expresión matemática sobre una lista blanca de nodos AST."""

    _operadores_binarios: dict[type[ast.operator], Callable[[float, float], float]] = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
    }
    _operadores_unarios: dict[type[ast.unaryop], Callable[[float], float]] = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def __init__(
        self,
        funciones: Mapping[str, Callable[[float], float]],
        constantes: Mapping[str, float],
    ) -> None:
        self._funciones = funciones
        self._constantes = constantes

    def evaluar(self, expresion: str) -> float:
        arbol = ast.parse(expresion, mode="eval")
        nodos = list(ast.walk(arbol))
        if len(nodos) > MAX_AST_NODES:
            raise ErrorValidacion("La expresión es demasiado compleja.")
        return self._evaluar_nodo(arbol.body, profundidad=1)

    def _evaluar_nodo(self, nodo: ast.AST, profundidad: int) -> float:
        if profundidad > MAX_AST_DEPTH:
            raise ErrorValidacion("La expresión excede la profundidad permitida.")

        if isinstance(nodo, ast.Constant):
            if isinstance(nodo.value, bool) or not isinstance(nodo.value, (int, float)):
                raise ErrorValidacion("Solo se permiten constantes numéricas.")
            return self._validar_resultado(float(nodo.value))

        if isinstance(nodo, ast.Name):
            if nodo.id not in self._constantes:
                raise ErrorValidacion(f"Nombre no permitido: {nodo.id}")
            return self._constantes[nodo.id]

        if isinstance(nodo, ast.UnaryOp) and type(nodo.op) in self._operadores_unarios:
            valor = self._evaluar_nodo(nodo.operand, profundidad + 1)
            return self._validar_resultado(
                self._operadores_unarios[type(nodo.op)](valor)
            )

        if isinstance(nodo, ast.BinOp):
            izquierda = self._evaluar_nodo(nodo.left, profundidad + 1)
            derecha = self._evaluar_nodo(nodo.right, profundidad + 1)
            if isinstance(nodo.op, ast.Pow):
                if abs(derecha) > MAX_ABS_EXPONENT:
                    raise ErrorValidacion("El exponente excede el límite permitido.")
                try:
                    resultado = izquierda**derecha
                except OverflowError as error:
                    raise ErrorValidacion(
                        "El resultado excede el límite permitido."
                    ) from error
            elif type(nodo.op) in self._operadores_binarios:
                resultado = self._operadores_binarios[type(nodo.op)](izquierda, derecha)
            else:
                raise ErrorValidacion("Operador no permitido.")
            if isinstance(resultado, complex):
                raise ErrorValidacion("El resultado debe ser un número real.")
            return self._validar_resultado(float(resultado))

        if isinstance(nodo, ast.Call):
            if (
                not isinstance(nodo.func, ast.Name)
                or nodo.func.id not in self._funciones
            ):
                raise ErrorValidacion("Función no permitida.")
            if len(nodo.args) != 1 or nodo.keywords:
                raise ErrorValidacion("La función requiere exactamente un argumento.")
            argumento = self._evaluar_nodo(nodo.args[0], profundidad + 1)
            nombre_funcion = nodo.func.id
            try:
                resultado_funcion = self._funciones[nombre_funcion](argumento)
            except (ValueError, OverflowError) as error:
                raise ErrorValidacion(
                    f"Argumento fuera del dominio de {nombre_funcion}({argumento:g})."
                ) from error
            return self._validar_resultado(float(resultado_funcion))

        raise ErrorValidacion(f"Construcción no permitida: {type(nodo).__name__}")

    @staticmethod
    def _validar_resultado(resultado: float) -> float:
        if not math.isfinite(resultado):
            raise ErrorValidacion("El resultado debe ser finito.")
        if abs(resultado) > MAX_ABS_RESULT:
            raise ErrorValidacion("El resultado excede el límite permitido.")
        return resultado


class HerramientaCalculadoraCientifica(Herramienta):
    nombre = "Calculadora científica"
    carrera = Carrera.MATEMATICAS
    descripcion = (
        "Calculadora con operaciones aritméticas, trigonométricas, "
        "logarítmicas y constantes."
    )

    _expresion_input: QLineEdit
    _modo_angular: QComboBox
    _resultado_output: QLineEdit
    _error_label: QLabel

    def __init__(self) -> None:
        super().__init__()

    def evaluar_expresion(
        self, expresion: str, modo_angular: str = "Radianes"
    ) -> float:
        if not isinstance(expresion, str):
            raise ErrorValidacion("La expresión debe ser una cadena de texto válida.")
        if not expresion.strip():
            raise ErrorValidacion("La expresión no puede estar vacía.")
        if len(expresion) > MAX_EXPRESSION_LENGTH:
            raise ErrorValidacion("La expresión excede la longitud permitida.")
        if modo_angular not in ("Radianes", "Grados"):
            raise ErrorValidacion("El modo angular debe ser 'Radianes' o 'Grados'.")

        expresion_limpia = expresion.replace("^", "**").replace("π", "pi")

        funciones: dict[str, Callable[[float], float]] = {
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log10,
            "ln": math.log,
            "sqrt": math.sqrt,
        }
        constantes: dict[str, float] = {
            "pi": math.pi,
            "e": math.e,
        }

        if modo_angular == "Grados":
            funciones["sin"] = lambda x: math.sin(math.radians(x))
            funciones["cos"] = lambda x: math.cos(math.radians(x))
            funciones["tan"] = lambda x: math.tan(math.radians(x))

        try:
            return _EvaluadorMatematico(funciones, constantes).evaluar(expresion_limpia)

        except ZeroDivisionError:
            raise ZeroDivisionError("Error: División por cero.")
        except ValueError as ve:
            raise ErrorValidacion(f"Error de dominio o sintaxis: {str(ve)}")
        except SyntaxError:
            raise SyntaxError("Error de sintaxis: La expresión está mal formada.")

    def crear_widget(self) -> QWidget:
        widget = QWidget()
        root = QVBoxLayout()
        root.setSpacing(10)

        ayuda = QLabel(
            "Escribe una expresión y pulsa Calcular. Operadores: + - * / // % ^. "
            "Funciones: sin, cos, tan, log, ln, sqrt. Constantes: pi, e."
        )
        ayuda.setWordWrap(True)
        root.addWidget(ayuda)

        fila_expresion = QHBoxLayout()
        fila_expresion.addWidget(QLabel("Expresión:"))

        self._expresion_input = QLineEdit()
        self._expresion_input.setPlaceholderText("Ejemplo: 2 * sin(pi / 4) + sqrt(9)")
        self._expresion_input.setMaxLength(MAX_EXPRESSION_LENGTH)
        self._expresion_input.returnPressed.connect(self._calcular)

        fila_expresion.addWidget(self._expresion_input)
        root.addLayout(fila_expresion)

        fila_modo = QHBoxLayout()
        fila_modo.addWidget(QLabel("Modo angular:"))

        self._modo_angular = QComboBox()
        self._modo_angular.addItems(["Radianes", "Grados"])

        fila_modo.addWidget(self._modo_angular)
        root.addLayout(fila_modo)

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

        root.addStretch()
        widget.setLayout(root)

        return widget

    def _calcular(self) -> None:
        """Evalúa la expresión ingresada y muestra el resultado o el error."""
        self._error_label.clear()
        self._resultado_output.clear()

        try:
            resultado = self.evaluar_expresion(
                self._expresion_input.text(), self._modo_angular.currentText()
            )
        except (ErrorValidacion, ZeroDivisionError, SyntaxError) as error:
            self._error_label.setText(str(error))
            return

        # Sumar 0.0 convierte -0.0 en 0.0.
        self._resultado_output.setText(f"{resultado + 0.0:.10g}")

    def _limpiar(self) -> None:
        """Limpia la expresión, el resultado y los errores."""
        self._expresion_input.clear()
        self._resultado_output.clear()
        self._error_label.clear()
