"""
Pruebas de integración del modo interactivo (REPL) de la CLI.

El REPL toma las herramientas de ``chuspacalc.core.registry`` y pide los
parámetros según la firma de su método ``ejecutar``. Las pruebas usan el
registro real siempre que es posible (solo "Figuras Compuestas" expone
``ejecutar``) y una herramienta de prueba con parámetros ``float`` para
los casos que ninguna herramienta real permite cubrir.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

import chuspacalc.cli_interactivo as repl
from chuspacalc.core import registry

pytestmark = pytest.mark.integration

RAIZ_REPO = Path(__file__).resolve().parents[3]
TIEMPO_MAXIMO_SEGUNDOS = 30
FIGURAS = '[{"tipo":"rectangulo","parametros":{"base":5,"altura":3}}]'


class HerramientaSuma:
    """Herramienta de prueba con parámetros ``float`` anotados."""

    nombre = "Suma de prueba"

    def ejecutar(self, a: float, b: float) -> float:
        return a + b


class HerramientaConError:
    """Herramienta de prueba cuyo cálculo rechaza los datos recibidos."""

    nombre = "Cálculo con error"

    def ejecutar(self, valor: float) -> float:
        raise ValueError("el valor no es válido")


def _opcion_de(nombre: str) -> int:
    """Devuelve el número que el menú del REPL asigna a una herramienta."""
    nombres = [herramienta.nombre for herramienta in registry.descubrir_herramientas()]
    return nombres.index(nombre) + 1


def _simular_entradas(
    monkeypatch: pytest.MonkeyPatch, entradas: list[str]
) -> list[str]:
    """Reemplaza ``input`` y falla, en vez de bloquear, si faltan entradas."""
    pendientes = list(entradas)

    def entrada_falsa(mensaje: str = "") -> str:
        print(mensaje, end="")
        if not pendientes:
            pytest.fail(f"El REPL pidió más entradas de las previstas: {mensaje!r}")
        return pendientes.pop(0)

    monkeypatch.setattr("builtins.input", entrada_falsa)
    return pendientes


def _simular_entradas_hasta_eof(
    monkeypatch: pytest.MonkeyPatch, entradas: list[str]
) -> None:
    """Reemplaza ``input``: entrega ``entradas`` y luego lanza ``EOFError``."""
    pendientes = list(entradas)

    def entrada_falsa(mensaje: str = "") -> str:
        print(mensaje, end="")
        if not pendientes:
            raise EOFError
        return pendientes.pop(0)

    monkeypatch.setattr("builtins.input", entrada_falsa)


def _usar_herramientas(
    monkeypatch: pytest.MonkeyPatch, herramientas: list[type]
) -> None:
    """Sustituye el registro que consulta el REPL por herramientas de prueba."""
    monkeypatch.setattr(repl, "descubrir_herramientas", lambda: herramientas)


def _ejecutar_sesion_real(entrada: str) -> subprocess.CompletedProcess[str]:
    """Ejecuta ``python -m chuspacalc interactivo`` con stdin simulado."""
    rutas_python = [str(RAIZ_REPO / "src")]
    if pythonpath := os.environ.get("PYTHONPATH"):
        rutas_python.append(pythonpath)

    return subprocess.run(
        [sys.executable, "-m", "chuspacalc", "interactivo"],
        input=entrada,
        capture_output=True,
        encoding="utf-8",
        cwd=RAIZ_REPO,
        env={
            **os.environ,
            "PYTHONPATH": os.pathsep.join(rutas_python),
            "PYTHONIOENCODING": "utf-8",
            "QT_QPA_PLATFORM": "offscreen",
        },
        timeout=TIEMPO_MAXIMO_SEGUNDOS,
        check=False,
    )


def _resultado_numerico(salida: str) -> float:
    """Lee el número impreso después del encabezado de resultado."""
    _, encabezado, resultado = salida.partition("=== RESULTADO ===")
    assert encabezado, salida
    return float(resultado.split()[0])


def test_repl_usa_el_registro_actual() -> None:
    """El REPL se importa sin errores y consulta ``chuspacalc.core.registry``.

    Regresión de #2479: antes importaba un módulo ``chuspacalc.registry``
    inexistente y fallaba al cargarse.
    """
    assert repl.descubrir_herramientas is registry.descubrir_herramientas


def test_menu_inicial_y_salida_limpia(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    pendientes = _simular_entradas(monkeypatch, ["0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert "ChuspaCalc MODO INTERACTIVO" in salida
    assert re.search(r"^\d+\. Figuras Compuestas$", salida, re.MULTILINE)
    assert "0. Salir" in salida
    assert "Saliendo..." in salida
    assert pendientes == []


def test_seleccion_y_calculo_valido_con_herramienta_real(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    opcion = _opcion_de("Figuras Compuestas")
    pendientes = _simular_entradas(monkeypatch, [str(opcion), FIGURAS, "0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert "--- Figuras Compuestas ---" in salida
    assert _resultado_numerico(salida) == 15
    assert "Saliendo..." in salida
    assert pendientes == []


def test_reintenta_json_invalido_en_herramienta_real(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    opcion = _opcion_de("Figuras Compuestas")
    pendientes = _simular_entradas(
        monkeypatch, [str(opcion), "abc", "   ", FIGURAS, "0"]
    )

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert salida.count("❌ Debe ser JSON válido") == 2
    assert salida.count("Ingrese figuras (JSON):") == 3
    assert _resultado_numerico(salida) == 15
    assert pendientes == []


def test_reintenta_parametro_decimal_no_numerico(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _usar_herramientas(monkeypatch, [HerramientaSuma])
    pendientes = _simular_entradas(monkeypatch, ["1", "abc", "2", "3", "0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert "1. Suma de prueba" in salida
    assert salida.count("❌ Debe ser decimal") == 1
    assert salida.count("Ingrese a:") == 2
    assert _resultado_numerico(salida) == 5
    assert pendientes == []


def test_error_de_calculo_se_informa_y_vuelve_al_menu(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _usar_herramientas(monkeypatch, [HerramientaConError])
    pendientes = _simular_entradas(monkeypatch, ["1", "7", "0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert "❌ el valor no es válido" in salida
    assert "=== RESULTADO ===" not in salida
    assert salida.count("ChuspaCalc MODO INTERACTIVO") == 2
    assert "Saliendo..." in salida
    assert pendientes == []


def test_herramienta_solo_grafica_vuelve_al_menu(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    solo_grafica = next(
        herramienta
        for herramienta in registry.descubrir_herramientas()
        if not callable(getattr(herramienta, "ejecutar", None))
    )
    opcion = _opcion_de(solo_grafica.nombre)
    pendientes = _simular_entradas(monkeypatch, [str(opcion), "0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert f"'{solo_grafica.nombre}' está disponible en la interfaz gráfica." in salida
    assert salida.count("ChuspaCalc MODO INTERACTIVO") == 2
    assert pendientes == []


@pytest.mark.parametrize(
    ("entrada", "mensaje"),
    [
        ("abc", "❌ Debes ingresar un número"),
        ("-1", "❌ Opción inválida"),
        ("9999", "❌ Opción inválida"),
    ],
)
def test_recupera_opcion_de_menu_invalida(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    entrada: str,
    mensaje: str,
) -> None:
    pendientes = _simular_entradas(monkeypatch, [entrada, "0"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert mensaje in salida
    assert salida.count("ChuspaCalc MODO INTERACTIVO") == 2
    assert "Saliendo..." in salida
    assert pendientes == []


def test_sesion_completa_en_subproceso_termina_sin_rastreo() -> None:
    """Recorre una sesión con stdin real, el registro instalado y tiempo límite."""
    menu = _ejecutar_sesion_real("0\n")
    opcion = re.search(r"^(\d+)\. Figuras Compuestas$", menu.stdout, re.MULTILINE)
    assert opcion is not None, menu.stdout

    proceso = _ejecutar_sesion_real(f"{opcion[1]}\nabc\n{FIGURAS}\n0\n")

    assert proceso.returncode == 0, proceso.stderr
    assert "Traceback" not in proceso.stdout + proceso.stderr
    assert "❌ Debe ser JSON válido" in proceso.stdout
    assert _resultado_numerico(proceso.stdout) == 15
    assert "Saliendo..." in proceso.stdout


def test_fin_de_entrada_en_el_menu_sale_sin_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Regresión de #2563: EOF en el menú equivale a "0. Salir"."""
    _simular_entradas_hasta_eof(monkeypatch, [])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert "ChuspaCalc MODO INTERACTIVO" in salida
    assert "Saliendo..." in salida


def test_fin_de_entrada_al_pedir_un_parametro_sale_sin_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _usar_herramientas(monkeypatch, [HerramientaSuma])
    _simular_entradas_hasta_eof(monkeypatch, ["1", "2"])

    repl.ejecutar_interactivo()

    salida = capsys.readouterr().out
    assert salida.count("Ingrese a:") == 1
    assert salida.count("Ingrese b:") == 1
    assert "=== RESULTADO ===" not in salida
    assert "Saliendo..." in salida


def test_sesion_en_subproceso_con_entrada_agotada_termina_sin_rastreo() -> None:
    """Reproduce #2563: una línea vacía no válida y luego se agota stdin."""
    proceso = _ejecutar_sesion_real("\n")

    assert proceso.returncode == 0, proceso.stderr
    assert "Traceback" not in proceso.stdout + proceso.stderr
    assert "❌ Debes ingresar un número" in proceso.stdout
    assert "Saliendo..." in proceso.stdout
