"""
Módulo CLI de ChuspaCalc.
Punto de entrada principal con subcomandos para las herramientas.
"""

import argparse
import json
import platform
import sys
from collections.abc import Callable
from typing import NamedTuple

import argcomplete

from chuspacalc import __version__
from chuspacalc.core.herramienta import Herramienta
from chuspacalc.core.registry import (
    buscar_por_nombre,
    descubrir_herramientas,
    herramientas_por_carrera,
)
from chuspacalc.modulos.electrica.herramienta_ley_ohm import HerramientaLeyOhm
from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm
from chuspacalc.modulos.matematicas.herramienta_calculadora_cientifica import (
    HerramientaCalculadoraCientifica,
)
from chuspacalc.modulos.sistemas.conversor_bases import BASES_SOPORTADAS
from chuspacalc.modulos.sistemas.herramienta_conversion_bases import (
    HerramientaConversionBases,
    convertir_desde_decimal,
    parsear_valor,
)


class ArgumentoCalculo(NamedTuple):
    nombre: str
    tipo: type[str] | type[int] | type[float]
    ayuda: str
    requerido: bool = False
    opciones: tuple[str, ...] | tuple[int, ...] = ()

    @property
    def indicador(self) -> str:
        return f"--{self.nombre.replace('_', '-')}"


class CalculoCLI(NamedTuple):
    ejecutar: Callable[..., object]
    argumentos: tuple[ArgumentoCalculo, ...]


def _evaluar_expresion(expresion: str, modo_angular: str = "Radianes") -> float:
    return HerramientaCalculadoraCientifica().evaluar_expresion(expresion, modo_angular)


def _convertir_bases(numero: str, base_origen: int) -> dict[str, str]:
    return convertir_desde_decimal(parsear_valor(numero, base_origen))


_CALCULOS_CLI: dict[type[Herramienta], CalculoCLI] = {
    HerramientaCalculadoraCientifica: CalculoCLI(
        _evaluar_expresion,
        (
            ArgumentoCalculo("expresion", str, "Expresión matemática", requerido=True),
            ArgumentoCalculo(
                "modo_angular",
                str,
                "Unidad para funciones trigonométricas (predeterminado: Radianes)",
                opciones=("Radianes", "Grados"),
            ),
        ),
    ),
    HerramientaLeyOhm: CalculoCLI(
        calcular_ohm,
        (
            ArgumentoCalculo("voltaje", float, "Voltaje en V (indica dos magnitudes)"),
            ArgumentoCalculo("corriente", float, "Corriente en A"),
            ArgumentoCalculo("resistencia", float, "Resistencia en ohmios"),
        ),
    ),
    HerramientaConversionBases: CalculoCLI(
        _convertir_bases,
        (
            ArgumentoCalculo(
                "numero",
                str,
                "Número que deseas convertir (por ejemplo --numero=-FF)",
                requerido=True,
            ),
            ArgumentoCalculo(
                "base_origen",
                int,
                "Base en la que está escrito el número",
                requerido=True,
                opciones=tuple(sorted(BASES_SOPORTADAS)),
            ),
        ),
    ),
}


def verificar_entorno() -> None:
    """
    Verifica que el entorno cumpla los requisitos mínimos.

    Comprueba que la versión de Python sea 3.10 o superior y que PySide6
    esté instalado. Si alguna comprobación falla, muestre un mensaje de
    error y termina el programa.

    Raises:
        SystemExit: Con código 1 si Python es anterior a 3.10 o si PySide6
            no está instalado.

    """
    if sys.version_info < (3, 10):
        print("Error: ChuspaCalc requiere Python 3.10 o superior.")
        sys.exit(1)

    try:
        import importlib.util

        if importlib.util.find_spec("PySide6") is None:
            raise ImportError
    except ImportError:
        print(
            "Error: PySide6 no está instalado.\n"
            "Instálelo ejecutando:\n"
            "    pip install PySide6"
        )
        sys.exit(1)


def ejecutar_herramienta(args: argparse.Namespace) -> None:
    """
    Resuelve el subcomando en el registro y calcula con los argumentos dados.

    Sin opciones de cálculo se describe la herramienta en texto o se devuelve
    un resultado nulo en JSON. Los errores se escriben en stderr.
    """
    herramienta = buscar_por_nombre(args.herramienta)
    if herramienta is None:
        print(f"Error: herramienta desconocida '{args.herramienta}'.", file=sys.stderr)
        sys.exit(1)

    parametros = {
        nombre: valor
        for nombre, valor in vars(args).items()
        if nombre not in {"herramienta", "json"}
    }
    calculo = _CALCULOS_CLI.get(herramienta)
    resultado = None

    try:
        if calculo is not None and parametros:
            faltantes = [
                argumento.indicador
                for argumento in calculo.argumentos
                if argumento.requerido and argumento.nombre not in parametros
            ]
            if faltantes:
                print(
                    f"Error: faltan opciones de cálculo: {', '.join(faltantes)}.",
                    file=sys.stderr,
                )
                sys.exit(2)
            resultado = calculo.ejecutar(**parametros)

        if args.json:
            salida = json.dumps(
                {
                    "herramienta": herramienta.nombre,
                    "parametros": parametros,
                    "resultado": resultado,
                },
                allow_nan=False,
                indent=2,
            )
        elif resultado is not None:
            salida = str(resultado)
        else:
            salida = f"{herramienta.nombre}: {herramienta.descripcion}"
            if calculo is not None:
                salida += "\nUsa --help para consultar las opciones de cálculo."
    except (ArithmeticError, SyntaxError, ValueError) as error:
        print(f"Error en {herramienta.nombre}: {error}", file=sys.stderr)
        sys.exit(1)

    print(salida)


def cmd_version(args: argparse.Namespace) -> None:
    """
    Muestra la versión del proyecto y datos de diagnóstico del entorno.

    Args:
        args: Argumentos parseados de la línea de comandos. No se usan,
            pero la firma es la que espera ``set_defaults(func=...)``.
    """
    from PySide6 import __version__ as pyside6_version

    print(f"ChuspaCalc:      {__version__}")
    print(f"Python:        {platform.python_version()}")
    print(f"PySide6:       {pyside6_version}")
    print(f"Plataforma:    {platform.platform()}")


def cmd_listar(args: argparse.Namespace) -> None:
    """
    Muestra las herramientas disponibles agrupadas por carrera.

    Args:
        args: Argumentos parseados de cada línea de comandos. El atributo
            ``carrera`` filtra por código de carrera; si es None, se
            muestran todas.
    """
    agrupadas = herramientas_por_carrera()
    filtro = args.carrera.lower() if args.carrera else None

    encontradas = False

    for carrera, herramientas in agrupadas.items():
        if filtro and carrera.codigo != filtro:
            continue

        encontradas = True
        print(f"\n{carrera.etiqueta}")
        print("─" * len(carrera.etiqueta))

        for h in herramientas:
            print(f"  {h.nombre:<30} {h.descripcion}")

    if not encontradas:
        carreras_validas = ", ".join(c.codigo for c in agrupadas)
        print(
            f"No se encontraron herramientas para la carrera '{filtro}'.\n"
            f"Carreras disponibles: {carreras_validas}"
        )


def main() -> None:
    """
    Punto de entrada principal del CLI de ChuspaCalc.

    Verificar el entorno, contruye el parser con los subcomandos y ejecuta
    el solicitado. Sin subcomando, muestra la ayuda.

    Raises:
        SystemExit: Con código 1 si el entorno no es válido, 0 al mostrar
            la ayuda y 130 si el usuario cancela con Crtl+C.
    """
    try:
        verificar_entorno()

        parser = argparse.ArgumentParser(
            prog="chuspacalc",
            description="Herramientas de cálculo de ingeniería civil y eléctrica.",
        )

        parser.add_argument(
            "--version", "-v", action="version", version=f"%(prog)s {__version__}"
        )

        parser.add_argument(
            "--json", action="store_true", help="Muestra la salida en formato JSON"
        )

        subparsers = parser.add_subparsers(
            title="herramientas", dest="herramienta", help="Herramienta a ejecutar"
        )

        subparsers.add_parser("interactivo", help="Modo interactivo paso a paso (REPL)")

        # Subcomando: version
        version_parser = subparsers.add_parser(
            "version",
            help="Muestra la versión del proyecto y datos de diagnóstico del entorno",
        )
        version_parser.set_defaults(func=cmd_version)

        # Subcomando: listar
        agrupadas = herramientas_por_carrera()
        codigos_carrera = ", ".join(c.codigo for c in agrupadas)

        listar_parser = subparsers.add_parser(
            "listar",
            help="Lista todas las herramientas disponibles agrupadas por carrera",
        )
        listar_parser.add_argument(
            "--carrera",
            metavar="CARRERA",
            help=f"Filtra por carrera. Valores posibles: {codigos_carrera}",
            default=None,
        )
        listar_parser.set_defaults(func=cmd_listar)

        for herramienta in descubrir_herramientas():
            subcomando = subparsers.add_parser(
                herramienta.nombre,
                help=herramienta.descripcion,
                description=herramienta.descripcion,
            )
            calculo = _CALCULOS_CLI.get(herramienta)
            if calculo is not None:
                for argumento in calculo.argumentos:
                    subcomando.add_argument(
                        argumento.indicador,
                        type=argumento.tipo,
                        help=argumento.ayuda,
                        choices=argumento.opciones or None,
                        default=argparse.SUPPRESS,
                    )

        argcomplete.autocomplete(parser)
        args = parser.parse_args()

        if args.herramienta is None:
            parser.print_help()
            sys.exit(0)

        if args.herramienta == "interactivo":
            from chuspacalc.cli_interactivo import ejecutar_interactivo

            ejecutar_interactivo()
            return

        if hasattr(args, "func"):
            args.func(args)
            return

        ejecutar_herramienta(args)

    except KeyboardInterrupt:
        print("\nOperación cancelada por el usuario.")
        sys.exit(130)


if __name__ == "__main__":
    main()
