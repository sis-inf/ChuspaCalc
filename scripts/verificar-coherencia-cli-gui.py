"""
Verifica la coherencia entre las herramientas de la GUI y los subcomandos del CLI.

Compara cuatro fuentes y reporta cualquier herramienta huérfana o duplicada:

1. Las clases que descubre ``descubrir_herramientas()`` en el registry.
2. Los archivos ``herramienta_*.py`` de ``src/chuspacalc/modulos/``.
3. Los subcomandos que construye ``main()`` en ``cli.py``.
4. El menú de la GUI, que se arma con ``herramientas_por_carrera()``.

Para conocer los subcomandos reales no se reimplementa la lógica de ``cli.py``:
se ejecuta ``main()`` con ``parse_args`` interceptado y se lee el parser que
construyó.

Uso:
    python scripts/verificar-coherencia-cli-gui.py

Requiere Python 3.10 o superior y las dependencias del proyecto instaladas
(entre ellas PySide6 y argcomplete).

Códigos de salida:
    0: todo es coherente.
    1: se encontraron herramientas huérfanas o duplicadas.
    2: no se pudo completar la verificación (por ejemplo, falta PySide6).
"""

import argparse
import ast
import importlib
import logging
import os
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import NoReturn
from unittest import mock

RAIZ_REPOSITORIO = Path(__file__).resolve().parent.parent
DIRECTORIO_SRC = RAIZ_REPOSITORIO / "src"
DIRECTORIO_MODULOS = DIRECTORIO_SRC / "chuspacalc" / "modulos"
ARCHIVO_CLI = DIRECTORIO_SRC / "chuspacalc" / "cli.py"
PREFIJO_ARCHIVO = "herramienta_"
NOMBRE_CLASE_BASE = "Herramienta"

SALIDA_OK = 0
SALIDA_INCOHERENCIAS = 1
SALIDA_ERROR = 2

TIPO_HUERFANA = "huérfana"
TIPO_DUPLICADA = "duplicada"


class ErrorVerificacion(Exception):
    """No se pudo completar la verificación por un problema del entorno."""


class _ParserCapturado(Exception):
    """Interrupción controlada que transporta el parser construido por el CLI."""

    def __init__(self, parser: argparse.ArgumentParser) -> None:
        super().__init__("parser capturado")
        self.parser = parser


@dataclass(frozen=True)
class ClaseHerramienta:
    """
    Describe una clase que hereda de ``Herramienta``.

    Attributes:
        nombre: Valor del atributo ``nombre``, o None si no se pudo leer.
        clase: Nombre de la clase.
        archivo: Ruta del archivo que la define, relativa a la raíz del repo.
    """

    nombre: str | None
    clase: str
    archivo: str


@dataclass
class Seccion:
    """
    Resultado de una comprobación del reporte.

    Attributes:
        titulo: Descripción de lo que se comprueba.
        tipo: ``TIPO_HUERFANA`` o ``TIPO_DUPLICADA``.
        detalles: Un texto por cada problema encontrado. Vacío si todo está bien.
    """

    titulo: str
    tipo: str
    detalles: list[str]


def ruta_relativa(ruta: Path) -> str:
    """
    Devuelve la ruta relativa a la raíz del repositorio con separadores ``/``.

    Args:
        ruta: Ruta absoluta dentro del repositorio.

    Returns:
        Ruta relativa en formato POSIX.
    """
    return ruta.resolve().relative_to(RAIZ_REPOSITORIO).as_posix()


def nombre_modulo(ruta: Path) -> str:
    """
    Convierte la ruta de un archivo de ``src/`` en su nombre de módulo.

    Args:
        ruta: Ruta absoluta de un archivo ``.py`` dentro de ``src/``.

    Returns:
        Nombre importable, por ejemplo ``chuspacalc.modulos.civil.herramienta_x``.
    """
    return ".".join(ruta.relative_to(DIRECTORIO_SRC).with_suffix("").parts)


def listar_archivos_python(patron: str) -> list[Path]:
    """
    Busca archivos bajo ``src/chuspacalc/modulos/`` ignorando ``__pycache__``.

    Args:
        patron: Patrón glob, por ejemplo ``"herramienta_*.py"``.

    Returns:
        Rutas ordenadas de los archivos encontrados.
    """
    rutas = DIRECTORIO_MODULOS.rglob(patron)
    return sorted(ruta for ruta in rutas if "__pycache__" not in ruta.parts)


def _es_base_herramienta(base: ast.expr) -> bool:
    """Indica si una base de clase se llama ``Herramienta`` (directa o con módulo)."""
    if isinstance(base, ast.Name):
        return base.id == NOMBRE_CLASE_BASE
    if isinstance(base, ast.Attribute):
        return base.attr == NOMBRE_CLASE_BASE
    return False


def _nombre_literal(definicion: ast.ClassDef) -> str | None:
    """Lee el atributo ``nombre`` de una clase cuando es un literal de texto."""
    for sentencia in definicion.body:
        if isinstance(sentencia, ast.Assign):
            objetivos = sentencia.targets
            valor = sentencia.value
        elif isinstance(sentencia, ast.AnnAssign):
            objetivos = [sentencia.target]
            valor = sentencia.value
        else:
            continue
        for objetivo in objetivos:
            es_nombre = isinstance(objetivo, ast.Name) and objetivo.id == "nombre"
            if es_nombre and isinstance(valor, ast.Constant):
                return valor.value if isinstance(valor.value, str) else None
    return None


def analizar_clases_estaticas() -> tuple[list[ClaseHerramienta], dict[str, str]]:
    """
    Busca, sin importar nada, las clases que heredan directamente de Herramienta.

    Recorre todos los ``.py`` de ``modulos/``, no solo los ``herramienta_*.py``,
    para encontrar clases que el registry nunca descubriría. No detecta
    herencia indirecta (una subclase de otra subclase de Herramienta).

    Returns:
        Una tupla con la lista de clases encontradas y un diccionario
        ``{archivo: mensaje}`` con los archivos que no se pudieron analizar.
    """
    clases: list[ClaseHerramienta] = []
    errores: dict[str, str] = {}

    for ruta in listar_archivos_python("*.py"):
        archivo = ruta_relativa(ruta)
        try:
            arbol = ast.parse(ruta.read_text(encoding="utf-8"), filename=archivo)
        except (SyntaxError, UnicodeDecodeError) as exc:
            errores[archivo] = f"{type(exc).__name__}: {exc}"
            continue

        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.ClassDef) and any(
                _es_base_herramienta(base) for base in nodo.bases
            ):
                nombre = _nombre_literal(nodo)
                clases.append(ClaseHerramienta(nombre, nodo.name, archivo))

    return clases, errores


def cargar_registry() -> tuple[list[type], set[type]]:
    """
    Ejecuta el descubrimiento real del registry.

    Se limpia la caché para forzar un escaneo nuevo. Los errores de importación
    que el registry solo escribe en el log se diagnostican más adelante, archivo
    por archivo, así que se silencia su logger para no duplicar el mensaje.

    Returns:
        Una tupla con las clases descubiertas y el conjunto de clases que
        aparecen en el menú de la GUI (``herramientas_por_carrera``).

    Raises:
        ErrorVerificacion: Si no se puede importar el registry (por ejemplo,
            porque PySide6 no está instalado).
    """
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    sys.path.insert(0, str(DIRECTORIO_SRC))
    logging.getLogger("chuspacalc.core.registry").disabled = True

    try:
        from chuspacalc.core import registry
    except ImportError as exc:
        raise ErrorVerificacion(
            f"No se pudo importar chuspacalc.core.registry ({exc}). "
            "Instala las dependencias: pip install -r requirements.txt"
        ) from exc

    registry.limpiar_cache()
    descubiertas = list(registry.descubrir_herramientas())
    en_menu = {
        clase
        for herramientas in registry.herramientas_por_carrera().values()
        for clase in herramientas
    }
    return descubiertas, en_menu


def describir_clase(clase: type) -> ClaseHerramienta:
    """
    Convierte una clase descubierta en un registro con su archivo de origen.

    Args:
        clase: Clase que hereda de Herramienta.

    Returns:
        Registro con nombre, clase y ruta relativa del archivo.
    """
    modulo = sys.modules[clase.__module__]
    archivo = getattr(modulo, "__file__", None) or clase.__module__
    ruta = ruta_relativa(Path(archivo)) if Path(archivo).is_absolute() else archivo
    return ClaseHerramienta(clase.nombre, clase.__qualname__, ruta)


def subcomandos_propios_cli() -> set[str]:
    """
    Obtiene los subcomandos fijos de ``cli.py`` (los que no son herramientas).

    Son los ``add_parser("texto", ...)`` con un literal como primer argumento.
    Los subcomandos de herramientas se agregan en un bucle con el nombre de la
    clase, por lo que no son literales.

    Returns:
        Conjunto con los nombres de los subcomandos propios del CLI.
    """
    arbol = ast.parse(ARCHIVO_CLI.read_text(encoding="utf-8"))
    propios: set[str] = set()
    for nodo in ast.walk(arbol):
        if (
            isinstance(nodo, ast.Call)
            and isinstance(nodo.func, ast.Attribute)
            and nodo.func.attr == "add_parser"
            and nodo.args
            and isinstance(nodo.args[0], ast.Constant)
            and isinstance(nodo.args[0].value, str)
        ):
            propios.add(nodo.args[0].value)
    return propios


def capturar_subcomandos_cli() -> list[str]:
    """
    Obtiene los subcomandos que ``cli.main()`` registra realmente.

    Ejecuta ``main()`` con ``parse_args`` interceptado: en cuanto el CLI
    termina de construir su parser, se aborta y se leen sus subcomandos.

    Returns:
        Nombres de todos los subcomandos del parser, en orden de registro.

    Raises:
        argparse.ArgumentError: Si el parser no se puede construir porque dos
            subcomandos tienen el mismo nombre (Python 3.11 o superior).
        ErrorVerificacion: Si el CLI no construye un parser con subcomandos.
    """
    try:
        from chuspacalc import cli
    except ImportError as exc:
        raise ErrorVerificacion(f"No se pudo importar chuspacalc.cli ({exc}).") from exc

    def interceptar(parser: argparse.ArgumentParser, *args: object) -> NoReturn:
        raise _ParserCapturado(parser)

    parser: argparse.ArgumentParser | None = None
    with mock.patch.object(argparse.ArgumentParser, "parse_args", interceptar):
        with mock.patch.object(sys, "argv", ["chuspacalc"]):
            try:
                cli.main()
            except _ParserCapturado as capturado:
                parser = capturado.parser
            except SystemExit as exc:
                raise ErrorVerificacion(
                    f"cli.main() terminó antes de construir el parser (código {exc.code})."
                ) from exc

    if parser is None:
        raise ErrorVerificacion("cli.main() terminó sin construir el parser.")

    # _actions y _SubParsersAction son internos de argparse, pero son la única
    # forma de leer los subcomandos sin ejecutarlos.
    for accion in parser._actions:
        if isinstance(accion, argparse._SubParsersAction):
            return list(accion.choices)
    raise ErrorVerificacion("El parser del CLI no define subcomandos.")


def diagnosticar_archivo(
    ruta: Path,
    estaticas: list[ClaseHerramienta],
    errores_sintaxis: dict[str, str],
) -> str:
    """
    Explica por qué un archivo ``herramienta_*.py`` no aporta ninguna herramienta.

    Args:
        ruta: Ruta absoluta del archivo.
        estaticas: Clases Herramienta halladas por análisis estático.
        errores_sintaxis: Archivos que no se pudieron analizar y su error.

    Returns:
        Motivo en una frase.
    """
    archivo = ruta_relativa(ruta)
    if archivo in errores_sintaxis:
        return f"no se pudo analizar ({errores_sintaxis[archivo]})"

    try:
        importlib.import_module(nombre_modulo(ruta))
    except Exception as exc:  # noqa: BLE001 - se informa cualquier fallo de import
        return f"no se pudo importar ({type(exc).__name__}: {exc})"

    if any(clase.archivo == archivo for clase in estaticas):
        return "define una clase Herramienta, pero el registry no la descubrió"
    return "no define ninguna subclase de Herramienta (solo funciones)"


def comprobar_archivos_sin_herramienta(
    descubiertas: list[ClaseHerramienta],
    estaticas: list[ClaseHerramienta],
    errores_sintaxis: dict[str, str],
) -> Seccion:
    """Archivos ``herramienta_*.py`` de los que el registry no descubre nada."""
    con_herramienta = {clase.archivo for clase in descubiertas}
    detalles = []
    for ruta in listar_archivos_python(f"{PREFIJO_ARCHIVO}*.py"):
        if ruta_relativa(ruta) in con_herramienta:
            continue
        motivo = diagnosticar_archivo(ruta, estaticas, errores_sintaxis)
        detalles.append(f"{ruta_relativa(ruta)}\n    motivo: {motivo}")
    return Seccion(
        "Archivos herramienta_*.py sin herramienta descubierta",
        TIPO_HUERFANA,
        detalles,
    )


def comprobar_clases_fuera_de_archivos(
    estaticas: list[ClaseHerramienta],
) -> Seccion:
    """Clases Herramienta definidas en archivos que el registry nunca recorre."""
    detalles = [
        f"{clase.archivo}\n    clase: {clase.clase} (nombre: {clase.nombre!r})"
        for clase in estaticas
        if not Path(clase.archivo).name.startswith(PREFIJO_ARCHIVO)
    ]
    return Seccion(
        "Clases Herramienta fuera de archivos herramienta_*.py",
        TIPO_HUERFANA,
        detalles,
    )


def comprobar_menu_gui(
    clases: list[type],
    en_menu: set[type],
) -> Seccion:
    """Herramientas descubiertas que no aparecen en el menú de la GUI."""
    detalles = []
    for clase in clases:
        if clase in en_menu:
            continue
        info = describir_clase(clase)
        detalles.append(
            f"{info.nombre!r} ({info.archivo})\n    motivo: no figura en herramientas_por_carrera()"
        )
    return Seccion(
        "Herramientas descubiertas ausentes del menú de la GUI",
        TIPO_HUERFANA,
        detalles,
    )


def comprobar_cli(
    descubiertas: list[ClaseHerramienta],
    subcomandos_cli: set[str],
    propios: set[str],
) -> tuple[Seccion, Seccion]:
    """
    Compara los nombres descubiertos con los subcomandos de herramienta del CLI.

    Returns:
        Una sección con las herramientas sin subcomando y otra con los
        subcomandos sin herramienta.
    """
    nombres = {clase.nombre for clase in descubiertas}
    sin_subcomando = [
        f"{clase.nombre!r} ({clase.archivo})"
        for clase in descubiertas
        if clase.nombre not in subcomandos_cli and clase.nombre not in propios
    ]
    fantasmas = sorted(subcomandos_cli - nombres)
    sin_herramienta = [f"subcomando {nombre!r}" for nombre in fantasmas]
    return (
        Seccion(
            "Herramientas descubiertas sin subcomando en el CLI",
            TIPO_HUERFANA,
            sin_subcomando,
        ),
        Seccion(
            "Subcomandos del CLI sin herramienta descubierta",
            TIPO_HUERFANA,
            sin_herramienta,
        ),
    )


def comprobar_duplicados(
    descubiertas: list[ClaseHerramienta],
    propios: set[str],
) -> tuple[Seccion, Seccion]:
    """
    Busca nombres de herramienta repetidos y nombres que pisan subcomandos fijos.

    Returns:
        Una sección con los nombres repetidos y otra con los nombres que
        coinciden con un subcomando propio del CLI.
    """
    por_nombre: dict[str | None, list[ClaseHerramienta]] = defaultdict(list)
    for clase in descubiertas:
        por_nombre[clase.nombre].append(clase)

    repetidos = []
    colisiones = []
    for nombre, clases in sorted(por_nombre.items(), key=lambda par: str(par[0])):
        if len(clases) > 1:
            lineas = "\n".join(f"    {c.archivo} ({c.clase})" for c in clases)
            repetidos.append(f"{nombre!r} definido {len(clases)} veces:\n{lineas}")
        if nombre in propios:
            colisiones.append(
                f"{nombre!r} ({clases[0].archivo})\n"
                "    motivo: coincide con un subcomando propio del CLI"
            )

    return (
        Seccion("Nombres de herramienta duplicados", TIPO_DUPLICADA, repetidos),
        Seccion(
            "Nombres que coinciden con subcomandos propios del CLI",
            TIPO_DUPLICADA,
            colisiones,
        ),
    )


def imprimir_reporte(
    inventario: list[tuple[str, str]],
    secciones: list[Seccion],
    avisos: list[str],
) -> int:
    """
    Imprime el reporte completo y calcula el total de problemas.

    Args:
        inventario: Pares ``(etiqueta, valor)`` con lo que se encontró.
        secciones: Comprobaciones ejecutadas, en orden.
        avisos: Mensajes informativos que no cuentan como problemas.

    Returns:
        Cantidad total de problemas encontrados.
    """
    print("Verificación de coherencia entre herramientas GUI y CLI")
    print("=" * 56)
    ancho = max(len(etiqueta) for etiqueta, _ in inventario)
    for etiqueta, valor in inventario:
        print(f"{etiqueta:<{ancho}} : {valor}")
    for aviso in avisos:
        print(f"AVISO: {aviso}")
    print()

    for numero, seccion in enumerate(secciones, start=1):
        if seccion.detalles:
            print(f"[ERROR] {numero}. {seccion.titulo} ({len(seccion.detalles)})")
            for detalle in seccion.detalles:
                print("        - " + detalle.replace("\n", "\n          "))
        else:
            print(f"[OK]    {numero}. {seccion.titulo}")

    return sum(len(seccion.detalles) for seccion in secciones)


def verificar() -> int:
    """
    Ejecuta todas las comprobaciones e imprime el reporte.

    Returns:
        Código de salida del script.

    Raises:
        ErrorVerificacion: Si el entorno impide completar la verificación.
    """
    clases, en_menu = cargar_registry()
    descubiertas = [describir_clase(clase) for clase in clases]
    estaticas, errores_sintaxis = analizar_clases_estaticas()
    archivos = listar_archivos_python(f"{PREFIJO_ARCHIVO}*.py")
    propios = subcomandos_propios_cli()

    avisos: list[str] = []
    subcomandos_cli: set[str] | None = None
    try:
        subcomandos_cli = set(capturar_subcomandos_cli()) - propios
    except argparse.ArgumentError as exc:
        avisos.append(
            f"cli.main() no pudo construir el parser ({exc}); se omite la comparación con el CLI."
        )
    except SystemExit as exc:
        raise ErrorVerificacion(f"El CLI terminó con código {exc.code}.") from exc

    secciones = [
        comprobar_archivos_sin_herramienta(descubiertas, estaticas, errores_sintaxis),
        comprobar_clases_fuera_de_archivos(estaticas),
        comprobar_menu_gui(clases, en_menu),
    ]
    if subcomandos_cli is not None:
        secciones.extend(comprobar_cli(descubiertas, subcomandos_cli, propios))
    secciones.extend(comprobar_duplicados(descubiertas, propios))

    inventario = [
        ("Herramientas descubiertas (registry)", str(len(descubiertas))),
        ("Archivos herramienta_*.py", str(len(archivos))),
        (
            "Subcomandos de herramienta en el CLI",
            "no disponible" if subcomandos_cli is None else str(len(subcomandos_cli)),
        ),
        ("Subcomandos propios del CLI", ", ".join(sorted(propios)) or "ninguno"),
    ]
    total = imprimir_reporte(inventario, secciones, avisos)

    huerfanas = sum(len(s.detalles) for s in secciones if s.tipo == TIPO_HUERFANA)
    duplicadas = sum(len(s.detalles) for s in secciones if s.tipo == TIPO_DUPLICADA)
    print()
    if total:
        resumen = f"{huerfanas} huérfana(s), {duplicadas} duplicada(s)"
        print(f"RESULTADO: INCOHERENCIAS - {resumen}")
        return SALIDA_INCOHERENCIAS
    if avisos:
        print("RESULTADO: INCOMPLETO - no se pudo comparar con el CLI")
        return SALIDA_ERROR
    print("RESULTADO: OK - registry, archivos y CLI son coherentes")
    return SALIDA_OK


def main(argv: list[str] | None = None) -> int:
    """
    Punto de entrada del script.

    Args:
        argv: Argumentos de línea de comandos. Por defecto, ``sys.argv[1:]``.

    Returns:
        Código de salida: 0 si todo es coherente, 1 si hay herramientas
        huérfanas o duplicadas y 2 si no se pudo verificar.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Verifica que las herramientas descubiertas, los archivos "
            "herramienta_*.py y los subcomandos del CLI sean coherentes."
        )
    )
    parser.parse_args(argv)

    reconfigurar = getattr(sys.stdout, "reconfigure", None)
    if reconfigurar is not None:
        reconfigurar(errors="replace")

    try:
        return verificar()
    except ErrorVerificacion as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return SALIDA_ERROR


if __name__ == "__main__":
    sys.exit(main())
