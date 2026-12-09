"""Pruebas del modo interactivo con el registro instalado."""

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.integration

RAIZ_REPO = Path(__file__).resolve().parents[3]
TITULO_MENU = "ChuspaCalc MODO INTERACTIVO"


def ejecutar_interactivo(entrada: str) -> str:
    """Ejecuta el comando real y devuelve su salida tras verificar el cierre."""
    rutas_python = [str(RAIZ_REPO / "src")]
    if pythonpath := os.environ.get("PYTHONPATH"):
        rutas_python.append(pythonpath)

    proceso = subprocess.run(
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
        timeout=30,
        check=False,
    )
    assert proceso.returncode == 0, proceso.stderr
    assert "Traceback" not in proceso.stderr
    assert "Saliendo..." in proceso.stdout
    return proceso.stdout


def test_menu_reaparece_despues_de_opciones_invalidas() -> None:
    salida = ejecutar_interactivo("abc\n999\n0\n")

    assert re.search(r"^\d+\. Figuras Compuestas$", salida, re.MULTILINE)
    assert "❌ Debes ingresar un número" in salida
    assert "❌ Opción inválida" in salida
    assert salida.count(TITULO_MENU) == 3


def test_calcula_area_con_una_herramienta_del_registro() -> None:
    menu = ejecutar_interactivo("0\n")
    opcion = re.search(r"^(\d+)\. Figuras Compuestas$", menu, re.MULTILINE)
    assert opcion is not None, menu

    figuras = '[{"tipo":"rectangulo","parametros":{"base":5,"altura":3}}]'
    salida = ejecutar_interactivo(f"{opcion[1]}\n{figuras}\n0\n")

    _, encabezado, resultado = salida.partition("=== RESULTADO ===")
    assert encabezado
    assert float(resultado.split()[0]) == 15
