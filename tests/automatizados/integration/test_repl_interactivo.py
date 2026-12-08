"""
Pruebas de integración del modo interactivo (REPL) de la CLI.

``cli_interactivo`` importa ``chuspacalc.registry``, que todavía no existe
(bug #2479). Para ejercitar el flujo del REPL sin tocar ``src/``, estas
pruebas sustituyen ese módulo por un registro simulado.
"""

import importlib
import importlib.util
import os
import subprocess
import sys
import textwrap
from types import ModuleType

import pytest

pytestmark = pytest.mark.integration

TIEMPO_MAXIMO_SEGUNDOS = 30


def _sumar(a: float, b: float) -> float:
    return a + b


HERRAMIENTA_SUMA = {
    "nombre": "Suma",
    "parametros": [
        {"nombre": "a", "tipo": "float"},
        {"nombre": "b", "tipo": "float"},
    ],
    "funcion": _sumar,
}


@pytest.fixture
def repl(monkeypatch):
    """Carga una copia aislada del REPL conectada a un registro simulado."""
    registro = ModuleType("chuspacalc.registry")
    registro.obtener_herramientas = lambda: [HERRAMIENTA_SUMA]
    monkeypatch.setitem(sys.modules, "chuspacalc.registry", registro)

    # No se agrega a sys.modules para no afectar a otras pruebas.
    spec = importlib.util.find_spec("chuspacalc.cli_interactivo")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _simular_entradas(monkeypatch, entradas):
    """Reemplaza input() y falla, en vez de bloquear, si faltan entradas."""
    pendientes = list(entradas)

    def entrada_falsa(mensaje=""):
        print(mensaje, end="")
        if not pendientes:
            pytest.fail(f"El REPL pidió más entradas de las previstas: {mensaje!r}")
        return pendientes.pop(0)

    monkeypatch.setattr("builtins.input", entrada_falsa)
    return pendientes


def test_menu_inicial_y_salida_limpia(repl, monkeypatch, capsys):
    pendientes = _simular_entradas(monkeypatch, ["0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert "ChuspaCalc MODO INTERACTIVO" in salida
    assert "1. Suma" in salida
    assert "0. Salir" in salida
    assert "Saliendo..." in salida
    assert pendientes == []


def test_seleccion_y_calculo_valido(repl, monkeypatch, capsys):
    pendientes = _simular_entradas(monkeypatch, ["1", "2.5", "4", "0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert "--- Suma ---" in salida
    assert "=== RESULTADO ===" in salida
    assert "6.5" in salida
    assert pendientes == []


def test_reintenta_parametro_no_numerico(repl, monkeypatch, capsys):
    pendientes = _simular_entradas(monkeypatch, ["1", "abc", "2", "3", "0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert salida.count("Debe ser decimal") == 1
    assert salida.count("Ingrese a:") == 2
    assert "5.0" in salida
    assert pendientes == []


@pytest.mark.parametrize(
    ("opcion", "mensaje"),
    [
        ("abc", "Debes ingresar un número"),
        ("9", "Opción inválida"),
        ("-1", "Opción inválida"),
    ],
)
def test_recupera_opcion_de_menu_invalida(repl, monkeypatch, capsys, opcion, mensaje):
    pendientes = _simular_entradas(monkeypatch, [opcion, "0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert mensaje in salida
    assert "Saliendo..." in salida
    assert pendientes == []


def test_sesion_completa_en_subproceso_termina_sin_rastreo():
    """Recorre una sesión con stdin real y un límite de tiempo."""
    programa = textwrap.dedent("""
        import sys
        from types import ModuleType

        registro = ModuleType("chuspacalc.registry")
        registro.obtener_herramientas = lambda: [
            {
                "nombre": "Suma",
                "parametros": [
                    {"nombre": "a", "tipo": "float"},
                    {"nombre": "b", "tipo": "float"},
                ],
                "funcion": lambda a, b: a + b,
            }
        ]
        sys.modules["chuspacalc.registry"] = registro

        from chuspacalc.cli_interactivo import ejecutar_interactivo

        ejecutar_interactivo()
        """)

    proceso = subprocess.run(
        [sys.executable, "-c", programa],
        input="1\nabc\n2\n3\n0\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        # En Windows, sin esto los emojis del REPL fallan al escribirse en una tubería.
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        timeout=TIEMPO_MAXIMO_SEGUNDOS,
        check=False,
    )

    assert proceso.returncode == 0, proceso.stderr
    assert "Debe ser decimal" in proceso.stdout
    assert "5.0" in proceso.stdout
    assert "Saliendo..." in proceso.stdout
    assert "Traceback" not in proceso.stdout + proceso.stderr


@pytest.mark.xfail(
    raises=ModuleNotFoundError,
    reason="Bug #2479: chuspacalc.registry no existe",
)
def test_repl_importa_sin_registro_simulado():
    importlib.import_module("chuspacalc.cli_interactivo")
