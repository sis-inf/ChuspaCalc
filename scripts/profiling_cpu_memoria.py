"""
Mide el tiempo de CPU y la memoria pico de las operaciones más pesadas de ChuspaCalc.

Analiza tres grupos de casos:

1. El descubrimiento de herramientas con ``descubrir_herramientas()``.
2. La resolución de sistemas lineales NxN de tamaño creciente.
3. La generación de tablas de verdad de 2, 3 y 4 variables.

El tiempo, la memoria y el perfil se miden por separado, cada uno en un proceso
nuevo, porque ``cProfile`` y ``tracemalloc`` hacen más lento el código que
observan. Así también se mide el descubrimiento sin módulos ya importados.

Uso:
    python scripts/profiling_cpu_memoria.py
    python scripts/profiling_cpu_memoria.py --output reporte.txt

Requiere Python 3.10 o superior y las dependencias del proyecto instaladas.

Códigos de salida:
    0: el reporte se generó correctamente.
    2: no se pudo generar o guardar el reporte.
"""

import argparse
import cProfile
import io
import multiprocessing
import platform
import pstats
import sys
import time
import tracemalloc
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from statistics import median
from typing import Any

DIRECTORIO_SRC = Path(__file__).resolve().parent.parent / "src"

SALIDA_OK = 0
SALIDA_ERROR = 2

FUNCIONES_MOSTRADAS = 15
BYTES_POR_KB = 1024
BYTES_POR_MB = 1024 * 1024


@dataclass(frozen=True)
class Caso:
    """
    Describe una operación a medir.

    Attributes:
        nombre: Texto que identifica el caso en el reporte.
        preparar: Función que importa lo necesario y devuelve la operación.
            Lo que ocurre dentro de ella no se mide.
        argumento: Valor que recibe ``preparar``.
        repeticiones: Veces que se ejecuta la operación. Con 1 se mide la
            primera ejecución, sin calentamiento previo.
    """

    nombre: str
    preparar: Callable[[Any], Callable[[], object]]
    argumento: Any
    repeticiones: int


def preparar_descubrimiento(_: None) -> Callable[[], object]:
    """Prepara el descubrimiento de herramientas sin ejecutarlo."""
    from chuspacalc.core.registry import descubrir_herramientas

    return lambda: descubrir_herramientas()


def preparar_sistema(n: int) -> Callable[[], object]:
    """
    Prepara la resolución de un sistema lineal determinista de n x n.

    Args:
        n: Dimensión del sistema.

    Returns:
        Función que resuelve el sistema, de diagonal dominante.
    """
    from chuspacalc.math.sistemas_lineales_nxn import resolver_sistema

    matriz = [
        [n + 1.0 if i == j else 1.0 / (i + j + 1) for j in range(n)] for i in range(n)
    ]
    vector = [float(i + 1) for i in range(n)]

    return lambda: resolver_sistema(matriz, vector)


def preparar_tabla(expresion: str) -> Callable[[], object]:
    """
    Prepara la generación de la tabla de verdad de una expresión.

    Args:
        expresion: Expresión booleana a evaluar.

    Returns:
        Función que genera la tabla, sin crear elementos de la interfaz.
    """
    from chuspacalc.modulos.sistemas.herramienta_tablas_verdad import (
        HerramientaTablasVerdad,
    )

    herramienta = HerramientaTablasVerdad()

    return lambda: herramienta.generar_tabla(expresion)


GRUPOS: dict[str, list[Caso]] = {
    "Descubrimiento de herramientas": [
        Caso("descubrir_herramientas()", preparar_descubrimiento, None, 1),
    ],
    "Sistemas lineales NxN": [
        Caso(f"{n}x{n}", preparar_sistema, n, 5) for n in (10, 25, 50, 100)
    ],
    "Tablas de verdad": [
        Caso("2 variables", preparar_tabla, "A AND B", 200),
        Caso("3 variables", preparar_tabla, "A AND (B OR C)", 200),
        Caso("4 variables", preparar_tabla, "(A AND B) OR (C AND NOT D)", 200),
    ],
}


def preparar_caso(grupo: str, indice: int) -> tuple[Callable[[], object], int]:
    """
    Deja listo un caso para medirlo en el proceso actual.

    Args:
        grupo: Clave de ``GRUPOS``.
        indice: Posición del caso dentro del grupo.

    Returns:
        La operación a medir y la cantidad de repeticiones.
    """
    if str(DIRECTORIO_SRC) not in sys.path:
        sys.path.insert(0, str(DIRECTORIO_SRC))

    caso = GRUPOS[grupo][indice]
    operacion = caso.preparar(caso.argumento)
    if caso.repeticiones > 1:
        operacion()

    return operacion, caso.repeticiones


def medir_tiempo(grupo: str, indice: int) -> float:
    """Devuelve la mediana del tiempo de ejecución del caso, en segundos."""
    operacion, repeticiones = preparar_caso(grupo, indice)
    tiempos = []

    for _ in range(repeticiones):
        inicio = time.perf_counter()
        operacion()
        tiempos.append(time.perf_counter() - inicio)

    return median(tiempos)


def medir_memoria(grupo: str, indice: int) -> int:
    """Devuelve la memoria pico que reserva Python en una ejecución, en bytes."""
    operacion, _ = preparar_caso(grupo, indice)

    tracemalloc.start()
    try:
        operacion()
        _, pico = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    return pico


def perfilar_grupo(grupo: str) -> str:
    """
    Perfila todos los casos de un grupo con ``cProfile``.

    Args:
        grupo: Clave de ``GRUPOS``.

    Returns:
        Tabla de ``pstats`` con las funciones de mayor tiempo propio.
    """
    perfil = cProfile.Profile()

    for indice in range(len(GRUPOS[grupo])):
        operacion, repeticiones = preparar_caso(grupo, indice)
        perfil.enable()
        for _ in range(repeticiones):
            operacion()
        perfil.disable()

    salida = io.StringIO()
    estadisticas = pstats.Stats(perfil, stream=salida)
    estadisticas.strip_dirs().sort_stats("tottime").print_stats(FUNCIONES_MOSTRADAS)

    return salida.getvalue().strip()


def formatear_memoria(cantidad: int) -> str:
    """Convierte una cantidad de bytes en un texto en KB o MB."""
    if cantidad >= BYTES_POR_MB:
        return f"{cantidad / BYTES_POR_MB:.2f} MB"
    return f"{cantidad / BYTES_POR_KB:.2f} KB"


def generar_reporte() -> str:
    """
    Mide todos los casos y arma el reporte.

    Returns:
        Texto con el resumen de tiempo y memoria y el perfil de cada grupo.
    """
    resumen = [
        f"Profiling de CPU y memoria de ChuspaCalc (Python {platform.python_version()})",
        "=" * 72,
        f"{'Caso':<42}{'Tiempo (ms)':>14}{'Memoria pico':>16}",
        "-" * 72,
    ]
    perfiles = []

    # Con maxtasksperchild=1 cada medición se ejecuta en un proceso nuevo.
    contexto = multiprocessing.get_context("spawn")
    with contexto.Pool(processes=1, maxtasksperchild=1) as procesos:
        for grupo, casos in GRUPOS.items():
            resumen.append(grupo)
            for indice, caso in enumerate(casos):
                tiempo = procesos.apply(medir_tiempo, (grupo, indice))
                memoria = formatear_memoria(
                    procesos.apply(medir_memoria, (grupo, indice))
                )
                resumen.append(
                    f"{'  ' + caso.nombre:<42}{tiempo * 1000:>14.3f}{memoria:>16}"
                )

            titulo = f"Top {FUNCIONES_MOSTRADAS} por tiempo propio: {grupo}"
            perfil = procesos.apply(perfilar_grupo, (grupo,))
            perfiles.append(f"{titulo}\n{'-' * 72}\n{perfil}")

    return "\n".join(resumen) + "\n\n" + "\n\n".join(perfiles) + "\n"


def main(argv: list[str] | None = None) -> int:
    """
    Punto de entrada del script.

    Args:
        argv: Argumentos de línea de comandos. Por defecto, ``sys.argv[1:]``.

    Returns:
        Código de salida: 0 si se generó el reporte y 2 si hubo un error.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Mide tiempo, memoria pico y funciones más costosas del "
            "descubrimiento de herramientas, los sistemas lineales NxN y las "
            "tablas de verdad."
        )
    )
    parser.add_argument(
        "--output",
        type=Path,
        metavar="ARCHIVO",
        help="guarda también el reporte en un archivo de texto",
    )
    args = parser.parse_args(argv)

    reconfigurar = getattr(sys.stdout, "reconfigure", None)
    if reconfigurar is not None:
        reconfigurar(errors="replace")

    try:
        reporte = generar_reporte()
    except ImportError as exc:
        print(f"ERROR: no se pudo importar ChuspaCalc: {exc}", file=sys.stderr)
        return SALIDA_ERROR

    print(reporte, end="")

    if args.output is not None:
        try:
            args.output.write_text(reporte, encoding="utf-8")
        except OSError as exc:
            print(f"ERROR: no se pudo guardar el reporte: {exc}", file=sys.stderr)
            return SALIDA_ERROR
        print(f"\nReporte guardado en {args.output}")

    return SALIDA_OK


if __name__ == "__main__":
    sys.exit(main())
