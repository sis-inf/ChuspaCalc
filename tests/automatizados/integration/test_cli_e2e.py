"""Pruebas de integración extremo a extremo de la CLI de ChuspaCalc.

Cada prueba invoca ``python -m chuspacalc`` en un subproceso real, usando
``sys.executable`` para no depender del ``python`` del PATH.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ_REPO = Path(__file__).resolve().parents[3]
TIMEOUT_SEGUNDOS = 60
AVISO_EN_CONSTRUCCION = "en construcción"

# Defecto preexistente de la CLI, documentado en un issue independiente:
# https://github.com/sis-inf/ChuspaCalc/issues/2480
# Las herramientas se registran como subcomandos con su nombre legible
# (p. ej. "Ley de Ohm"), pero ejecutar_herramienta intenta importar
# chuspacalc.modulos.<nombre>; el import falla y la CLI imprime que la
# herramienta está "en construcción" en lugar de ejecutarla o emitir JSON.
# Con strict=True, cuando se corrija el defecto estas pruebas pasarán
# (XPASS) y fallarán hasta que se retire este marcador.
XFAIL_DEFECTO_2480 = pytest.mark.xfail(
    reason="Defecto de la CLI, ver issue #2480: no ejecuta herramientas ni emite JSON.",
    strict=True,
)


def ejecutar_cli(*argumentos: str) -> subprocess.CompletedProcess:
    """Ejecuta ``python -m chuspacalc`` con los argumentos dados.

    Args:
        *argumentos: Argumentos de línea de comandos para la CLI.

    Returns:
        Resultado del subproceso con stdout y stderr como texto.
    """
    entorno = {
        **os.environ,
        "QT_QPA_PLATFORM": "offscreen",
        "PYTHONIOENCODING": "utf-8",
        "NO_COLOR": "1",
        "PYTHONPATH": os.pathsep.join(
            [str(RAIZ_REPO / "src"), os.environ.get("PYTHONPATH", "")]
        ).rstrip(os.pathsep),
    }
    return subprocess.run(
        [sys.executable, "-m", "chuspacalc", *argumentos],
        capture_output=True,
        encoding="utf-8",
        env=entorno,
        timeout=TIMEOUT_SEGUNDOS,
        check=False,
    )


def nombres_de_herramientas(cantidad: int) -> list[str]:
    """Obtiene nombres de herramientas reales a partir de ``listar``.

    Args:
        cantidad: Cantidad mínima de nombres requeridos.

    Returns:
        Lista con los primeros ``cantidad`` nombres de herramientas.
    """
    resultado = ejecutar_cli("listar")
    assert resultado.returncode == 0, resultado.stderr
    patron = re.compile(r"^  (\S.*?)\s{2,}\S", re.MULTILINE)
    nombres = patron.findall(resultado.stdout)
    assert len(nombres) >= cantidad, resultado.stdout
    return nombres[:cantidad]


def test_help_termina_con_exito() -> None:
    """``--help`` termina con código 0 y muestra el uso del programa."""
    resultado = ejecutar_cli("--help")

    assert resultado.returncode == 0, resultado.stderr
    assert "chuspacalc" in resultado.stdout
    assert "--json" in resultado.stdout


def test_version_como_opcion() -> None:
    """``--version`` imprime el nombre y la versión del programa."""
    resultado = ejecutar_cli("--version")

    assert resultado.returncode == 0, resultado.stderr
    assert re.search(r"chuspacalc \d+\.\d+\.\d+", resultado.stdout)


def test_subcomando_version_muestra_diagnostico() -> None:
    """El subcomando ``version`` imprime versión y datos del entorno."""
    resultado = ejecutar_cli("version")

    assert resultado.returncode == 0, resultado.stderr
    assert "ChuspaCalc" in resultado.stdout
    assert "Python" in resultado.stdout
    assert "PySide6" in resultado.stdout


def test_listar_muestra_herramientas_agrupadas() -> None:
    """``listar`` imprime las carreras y sus herramientas."""
    resultado = ejecutar_cli("listar")

    assert resultado.returncode == 0, resultado.stderr
    assert "─" in resultado.stdout
    assert len(nombres_de_herramientas(1)) >= 1


def test_listar_con_filtro_de_carrera_valida() -> None:
    """``listar --carrera civil`` muestra solo la carrera pedida."""
    resultado = ejecutar_cli("listar", "--carrera", "civil")

    assert resultado.returncode == 0, resultado.stderr
    assert "No se encontraron herramientas" not in resultado.stdout
    assert resultado.stdout.strip() != ""


def test_listar_con_carrera_inexistente_informa_las_validas() -> None:
    """Una carrera desconocida muestra un mensaje con las carreras disponibles."""
    resultado = ejecutar_cli("listar", "--carrera", "carrera_que_no_existe")

    assert "No se encontraron herramientas" in resultado.stdout
    assert "Carreras disponibles" in resultado.stdout


@XFAIL_DEFECTO_2480
def test_tres_herramientas_reales_en_texto() -> None:
    """Ejecuta al menos tres herramientas reales y verifica salida de texto.

    Una ejecución real no debe terminar en el aviso de herramienta
    "en construcción", que la CLI imprime cuando no logra cargar el módulo.
    """
    for nombre in nombres_de_herramientas(3):
        resultado = ejecutar_cli(nombre)

        assert resultado.returncode == 0, f"{nombre}: {resultado.stderr}"
        assert resultado.stdout.strip() != "", nombre
        assert AVISO_EN_CONSTRUCCION not in resultado.stdout, nombre


@XFAIL_DEFECTO_2480
def test_tres_herramientas_reales_con_json_valido() -> None:
    """Con ``--json`` la salida de cada herramienta es JSON parseable."""
    for nombre in nombres_de_herramientas(3):
        resultado = ejecutar_cli("--json", nombre)

        assert resultado.returncode == 0, f"{nombre}: {resultado.stderr}"
        datos = json.loads(resultado.stdout)
        assert datos["herramienta"] == nombre
        assert "resultado" in datos


def test_subcomando_inexistente_falla() -> None:
    """Un subcomando desconocido termina con código distinto de 0."""
    resultado = ejecutar_cli("subcomando_que_no_existe")

    assert resultado.returncode != 0
    assert "invalid choice" in resultado.stderr


def test_parametro_invalido_falla() -> None:
    """Una opción inexistente en un subcomando termina con código distinto de 0."""
    resultado = ejecutar_cli("listar", "--opcion-que-no-existe")

    assert resultado.returncode != 0
    assert "unrecognized arguments" in resultado.stderr


def test_parametro_sin_valor_falla() -> None:
    """``listar --carrera`` sin valor es un error de uso de argparse."""
    resultado = ejecutar_cli("listar", "--carrera")

    assert resultado.returncode != 0
    assert "expected one argument" in resultado.stderr
