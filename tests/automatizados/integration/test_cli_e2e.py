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


def ejecutar_cli(
    *argumentos: str, codificacion: str = "utf-8"
) -> subprocess.CompletedProcess[str]:
    """Ejecuta ``python -m chuspacalc`` con los argumentos dados.

    Args:
        *argumentos: Argumentos de línea de comandos para la CLI.
        codificacion: Codificación de las entradas y salidas redirigidas.

    Returns:
        Resultado del subproceso con stdout y stderr como texto.
    """
    entorno = {
        **os.environ,
        "QT_QPA_PLATFORM": "offscreen",
        "PYTHONIOENCODING": codificacion,
        "NO_COLOR": "1",
        "PYTHONPATH": os.pathsep.join(
            [str(RAIZ_REPO / "src"), os.environ.get("PYTHONPATH", "")]
        ).rstrip(os.pathsep),
    }
    return subprocess.run(
        [sys.executable, "-m", "chuspacalc", *argumentos],
        capture_output=True,
        encoding=codificacion,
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


def test_tres_herramientas_del_registro_se_describen_en_texto() -> None:
    """Sin datos, se describe cada herramienta del registro en texto."""
    for nombre in nombres_de_herramientas(3):
        resultado = ejecutar_cli(nombre)

        assert resultado.returncode == 0, f"{nombre}: {resultado.stderr}"
        assert resultado.stderr == ""
        assert resultado.stdout.startswith(f"{nombre}: ")


def test_herramientas_sin_parametros_devuelven_json_con_resultado_nulo() -> None:
    """La invocación sin datos emite un solo JSON y no calcula con datos ficticios."""
    for nombre in ["Calculadora científica", *nombres_de_herramientas(3)]:
        resultado = ejecutar_cli("--json", nombre)

        assert resultado.returncode == 0, f"{nombre}: {resultado.stderr}"
        assert resultado.stderr == ""
        assert json.loads(resultado.stdout) == {
            "herramienta": nombre,
            "parametros": {},
            "resultado": None,
        }


@pytest.mark.parametrize(
    ("herramienta", "opciones", "parametros", "esperado", "codificacion"),
    [
        pytest.param(
            "Calculadora científica",
            ("--expresion", "sin(30)", "--modo-angular", "Grados"),
            {"expresion": "sin(30)", "modo_angular": "Grados"},
            pytest.approx(0.5),
            "utf-8",
            id="cientifica",
        ),
        pytest.param(
            "Ley de Ohm",
            ("--voltaje", "12", "--resistencia", "4"),
            {"voltaje": 12.0, "resistencia": 4.0},
            {
                "voltaje": 12.0,
                "corriente": 3.0,
                "resistencia": 4.0,
                "unidad_v": "V",
                "unidad_i": "A",
                "unidad_r": "Ω",
            },
            "cp1252",
            id="ohm-con-salida-redirigida",
        ),
        pytest.param(
            "Conversión de bases",
            ("--numero=-FF", "--base-origen", "16"),
            {"numero": "-FF", "base_origen": 16},
            {
                "decimal": "-255",
                "binario": "-11111111",
                "octal": "-377",
                "hexadecimal": "-FF",
            },
            "utf-8",
            id="bases",
        ),
    ],
)
def test_calculos_reales_emiten_un_unico_json(
    herramienta: str,
    opciones: tuple[str, ...],
    parametros: dict[str, object],
    esperado: object,
    codificacion: str,
) -> None:
    resultado = ejecutar_cli(
        "--json", herramienta, *opciones, codificacion=codificacion
    )

    assert resultado.returncode == 0, resultado.stderr
    assert resultado.stderr == ""
    assert json.loads(resultado.stdout) == {
        "herramienta": herramienta,
        "parametros": parametros,
        "resultado": esperado,
    }


def test_calculo_real_en_texto() -> None:
    resultado = ejecutar_cli("Calculadora científica", "--expresion", "sqrt(81)+2")

    assert resultado.returncode == 0, resultado.stderr
    assert resultado.stderr == ""
    assert resultado.stdout.strip() == "11.0"


@pytest.mark.parametrize(
    ("herramienta", "opciones", "codigo", "mensaje"),
    [
        ("Calculadora científica", ("--modo-angular", "Grados"), 2, "--expresion"),
        ("Calculadora científica", ("--expresion", "1/0"), 1, "División por cero"),
        ("Ley de Ohm", ("--voltaje", "inf", "--resistencia", "4"), 1, "finito"),
        ("Conversión de bases", ("--base-origen", "3"), 2, "--base-origen"),
    ],
)
def test_errores_no_emiten_json_parcial(
    herramienta: str, opciones: tuple[str, ...], codigo: int, mensaje: str
) -> None:
    resultado = ejecutar_cli("--json", herramienta, *opciones)

    assert resultado.returncode == codigo, resultado.stderr
    assert resultado.stdout == ""
    assert mensaje in resultado.stderr
    assert "Traceback" not in resultado.stderr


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
