#!/usr/bin/env python3
"""Validador de calidad de datos para los datasets de ChuspaCalc.

Revisa los archivos CSV y JSON de ``data/raw/`` y ``data/processed/`` y
comprueba, usando solo la librería estándar de Python:

* sintaxis válida (CSV y JSON legibles, en UTF-8);
* ausencia de filas o elementos vacíos;
* valores finitos (sin NaN ni Inf, incluidos los que están dentro de JSON);
* columnas y campos requeridos;
* unicidad de las claves;
* unidades no vacías.

Códigos de salida: 0 si todo está correcto, 1 si hay algún fallo.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterator

RAIZ_REPO = Path(__file__).resolve().parents[2]
DIRECTORIOS_POR_DEFECTO = (
    RAIZ_REPO / "data" / "raw",
    RAIZ_REPO / "data" / "processed",
)
EXTENSIONES = {".csv", ".json"}
NOMBRES_UNIDAD = {"unidad", "unidades"}

# Reglas específicas de los datasets conocidos. Un archivo con otro nombre
# solo pasa las comprobaciones generales (sintaxis, vacíos, finitud, unidades).
ESQUEMAS_CSV: dict[str, dict[str, tuple[str, ...]]] = {
    "tablas_ingenieria_referencia.csv": {
        "columnas": (
            "categoria",
            "submodulo",
            "caso",
            "parametros_json",
            "valor_esperado",
            "unidad",
            "fuente",
        ),
        "clave": ("submodulo", "caso"),
        "columnas_json": ("parametros_json",),
    },
}

ESQUEMAS_JSON: dict[str, dict[str, Any]] = {
    "casos_benchmark_calculo.json": {
        "claves_raiz": ("version", "nombre", "casos"),
        "lista": "casos",
        "campos_item": (
            "id",
            "carrera",
            "herramienta",
            "modulo",
            "funcion",
            "categoria",
            "descripcion",
            "entradas",
            "esperado",
            "tolerancia",
        ),
        # Campos que además no pueden ser nulos ni cadenas vacías.
        "campos_no_vacios": (
            "id",
            "carrera",
            "herramienta",
            "modulo",
            "funcion",
            "categoria",
            "descripcion",
        ),
        "clave": "id",
    },
}


@dataclass
class Resultado:
    """Resultado de validar un archivo."""

    ruta: Path
    filas: int = 0
    errores: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errores


# --------------------------------------------------------------------------
# Utilidades
# --------------------------------------------------------------------------


def es_no_finito(texto: str) -> bool:
    """Indica si un texto es un número NaN o infinito (p. ej. 'NaN', 'inf', '1e999')."""
    try:
        return not math.isfinite(float(texto))
    except ValueError:
        return False


def valores_no_finitos(valor: Any, ruta: str = "$") -> Iterator[str]:
    """Devuelve la ruta de cada número NaN o infinito dentro de un valor JSON."""
    if isinstance(valor, float):
        if not math.isfinite(valor):
            yield ruta
    elif isinstance(valor, dict):
        for clave, hijo in valor.items():
            yield from valores_no_finitos(hijo, f"{ruta}.{clave}")
    elif isinstance(valor, list):
        for posicion, hijo in enumerate(valor):
            yield from valores_no_finitos(hijo, f"{ruta}[{posicion}]")


def unidades_vacias(valor: Any, ruta: str = "$") -> Iterator[str]:
    """Devuelve la ruta de cada campo 'unidad'/'unidades' nulo o en blanco."""
    if isinstance(valor, dict):
        for clave, hijo in valor.items():
            subruta = f"{ruta}.{clave}"
            if str(clave).lower() in NOMBRES_UNIDAD and (
                hijo is None or (isinstance(hijo, str) and not hijo.strip())
            ):
                yield subruta
            else:
                yield from unidades_vacias(hijo, subruta)
    elif isinstance(valor, list):
        for posicion, hijo in enumerate(valor):
            yield from unidades_vacias(hijo, f"{ruta}[{posicion}]")


def leer_texto(ruta: Path, resultado: Resultado) -> str | None:
    """Lee el archivo como UTF-8 (tolera BOM). Registra el error si no se puede."""
    try:
        return ruta.read_bytes().decode("utf-8-sig")
    except UnicodeDecodeError as error:
        resultado.errores.append(f"no está codificado en UTF-8: {error}")
    except OSError as error:
        resultado.errores.append(f"no se pudo leer el archivo: {error}")
    return None


def _vacio(valor: Any) -> bool:
    return valor is None or (isinstance(valor, str) and not valor.strip())


# --------------------------------------------------------------------------
# CSV
# --------------------------------------------------------------------------


def _revisar_encabezados(
    encabezados: list[str], esquema: dict, resultado: Resultado
) -> dict[str, int]:
    posiciones: dict[str, int] = {}
    for indice, nombre in enumerate(encabezados):
        if not nombre:
            resultado.errores.append(f"encabezado vacío en la columna {indice + 1}")
        elif nombre in posiciones:
            resultado.errores.append(f"encabezado duplicado: '{nombre}'")
        else:
            posiciones[nombre] = indice
    for requerida in esquema.get("columnas", ()):
        if requerida not in posiciones:
            resultado.errores.append(f"falta la columna requerida '{requerida}'")
    return posiciones


def _revisar_fila_csv(
    fila: list[str],
    linea: int,
    encabezados: list[str],
    posiciones: dict[str, int],
    esquema: dict,
    vistos: dict[tuple[str, ...], int],
    resultado: Resultado,
) -> None:
    if len(fila) != len(encabezados):
        resultado.errores.append(
            f"línea {linea}: se esperaban {len(encabezados)} campos y hay {len(fila)}"
        )
        return

    requeridas = set(esquema.get("columnas", ()))
    columnas_json = set(esquema.get("columnas_json", ()))
    columnas_unidad = {h for h in encabezados if h.lower() in NOMBRES_UNIDAD}
    columnas_unidad |= {c for c in requeridas if c.lower() in NOMBRES_UNIDAD}

    for indice, celda in enumerate(fila):
        nombre = encabezados[indice]
        valor = celda.strip()
        if es_no_finito(valor):
            resultado.errores.append(
                f"línea {linea}: valor no finito '{valor}' en '{nombre}'"
            )
        if not valor:
            if nombre in columnas_unidad:
                resultado.errores.append(f"línea {linea}: unidad vacía en '{nombre}'")
            elif nombre in requeridas:
                resultado.errores.append(
                    f"línea {linea}: campo requerido vacío '{nombre}'"
                )
        elif nombre in columnas_json:
            try:
                dato = json.loads(valor, parse_constant=float)
            except ValueError as error:
                resultado.errores.append(
                    f"línea {linea}: '{nombre}' no es JSON válido ({error})"
                )
            else:
                for ruta in valores_no_finitos(dato):
                    resultado.errores.append(
                        f"línea {linea}: valor no finito en '{nombre}' ({ruta})"
                    )

    columnas_clave = esquema.get("clave", ())
    if columnas_clave and all(c in posiciones for c in columnas_clave):
        clave = tuple(fila[posiciones[c]].strip() for c in columnas_clave)
        if clave in vistos:
            resultado.errores.append(
                f"línea {linea}: clave duplicada {clave} "
                f"(ya aparece en la línea {vistos[clave]})"
            )
        else:
            vistos[clave] = linea


def validar_csv(ruta: Path, resultado: Resultado) -> None:
    esquema = ESQUEMAS_CSV.get(ruta.name, {})
    texto = leer_texto(ruta, resultado)
    if texto is None:
        return

    lector = csv.reader(io.StringIO(texto, newline=""))
    encabezados: list[str] | None = None
    posiciones: dict[str, int] = {}
    vistos: dict[tuple[str, ...], int] = {}

    try:
        for fila in lector:
            linea = lector.line_num
            vacia = not any(celda.strip() for celda in fila)
            if encabezados is None:
                if vacia:
                    resultado.errores.append(
                        f"línea {linea}: fila vacía antes del encabezado"
                    )
                    continue
                encabezados = [celda.strip() for celda in fila]
                posiciones = _revisar_encabezados(encabezados, esquema, resultado)
                continue
            if vacia:
                resultado.errores.append(f"línea {linea}: fila vacía")
                continue
            resultado.filas += 1
            _revisar_fila_csv(
                fila, linea, encabezados, posiciones, esquema, vistos, resultado
            )
    except csv.Error as error:
        resultado.errores.append(
            f"sintaxis CSV inválida cerca de la línea {lector.line_num}: {error}"
        )

    if encabezados is None:
        resultado.errores.append("el archivo está vacío")


# --------------------------------------------------------------------------
# JSON
# --------------------------------------------------------------------------


def _revisar_registros_json(
    registros: list[Any], esquema: dict, resultado: Resultado
) -> None:
    campos = esquema.get("campos_item", ())
    no_vacios = set(esquema.get("campos_no_vacios", ()))
    clave = esquema.get("clave")
    vistos: dict[Any, int] = {}

    for posicion, registro in enumerate(registros, start=1):
        etiqueta = f"casos[{posicion}]"
        if registro is None or registro == {} or registro == []:
            resultado.errores.append(f"{etiqueta}: elemento vacío")
            continue
        if not isinstance(registro, dict):
            resultado.errores.append(f"{etiqueta}: no es un objeto")
            continue
        for campo in campos:
            if campo not in registro:
                resultado.errores.append(f"{etiqueta}: falta el campo '{campo}'")
            elif campo in no_vacios and _vacio(registro[campo]):
                resultado.errores.append(f"{etiqueta}: campo '{campo}' vacío")
        if clave and not _vacio(registro.get(clave)):
            valor = registro[clave]
            if valor in vistos:
                resultado.errores.append(
                    f"{etiqueta}: {clave} duplicado '{valor}' "
                    f"(ya aparece en casos[{vistos[valor]}])"
                )
            else:
                vistos[valor] = posicion


def validar_json(ruta: Path, resultado: Resultado) -> None:
    esquema = ESQUEMAS_JSON.get(ruta.name, {})
    texto = leer_texto(ruta, resultado)
    if texto is None:
        return

    try:
        # parse_constant=float deja pasar NaN/Infinity para reportarlos con su ruta.
        datos = json.loads(texto, parse_constant=float)
    except ValueError as error:
        resultado.errores.append(f"sintaxis JSON inválida: {error}")
        return

    for ruta_valor in valores_no_finitos(datos):
        resultado.errores.append(f"valor no finito (NaN/Inf) en {ruta_valor}")
    for ruta_valor in unidades_vacias(datos):
        resultado.errores.append(f"unidad vacía en {ruta_valor}")

    if esquema:
        if not isinstance(datos, dict):
            resultado.errores.append("la raíz del JSON debe ser un objeto")
            return
        for requerida in esquema.get("claves_raiz", ()):
            if requerida not in datos:
                resultado.errores.append(f"falta la clave requerida '{requerida}'")
        registros = datos.get(esquema["lista"])
        if registros is None:
            return
        if not isinstance(registros, list):
            resultado.errores.append(f"'{esquema['lista']}' debe ser una lista")
            return
        resultado.filas = len(registros)
        if not registros:
            resultado.errores.append(f"'{esquema['lista']}' está vacía")
        _revisar_registros_json(registros, esquema, resultado)
    elif isinstance(datos, list):
        resultado.filas = len(datos)
        for posicion, elemento in enumerate(datos, start=1):
            if elemento is None or elemento == {} or elemento == []:
                resultado.errores.append(f"elemento {posicion}: vacío")
    elif datos in (None, {}, []):
        resultado.errores.append("el archivo JSON está vacío")


# --------------------------------------------------------------------------
# Programa principal
# --------------------------------------------------------------------------


def recopilar(rutas: list[Path]) -> list[Resultado]:
    """Convierte las rutas dadas en una lista de resultados por validar."""
    resultados: list[Resultado] = []
    for ruta in rutas:
        if not ruta.exists():
            resultados.append(Resultado(ruta, errores=["la ruta no existe"]))
        elif ruta.is_dir():
            archivos = sorted(
                p
                for p in ruta.rglob("*")
                if p.is_file() and p.suffix.lower() in EXTENSIONES
            )
            resultados.extend(Resultado(p) for p in archivos)
        elif ruta.suffix.lower() in EXTENSIONES:
            resultados.append(Resultado(ruta))
        else:
            resultados.append(
                Resultado(ruta, errores=["extensión no soportada (solo .csv y .json)"])
            )
    return resultados


def nombre_corto(ruta: Path) -> str:
    try:
        return ruta.resolve().relative_to(RAIZ_REPO).as_posix()
    except ValueError:
        return ruta.as_posix()


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="validador_calidad_datasets.py",
        description=(
            "Valida la calidad de los datasets CSV y JSON de ChuspaCalc: sintaxis, "
            "filas vacías, NaN/Inf, columnas requeridas, claves únicas y unidades."
        ),
        epilog="Códigos de salida: 0 = todo correcto; 1 = algún archivo con fallos.",
    )
    parser.add_argument(
        "rutas",
        nargs="*",
        type=Path,
        help="archivos o carpetas a validar (por defecto: data/raw y data/processed)",
    )
    parser.add_argument(
        "--max-errores",
        type=int,
        default=20,
        metavar="N",
        help="máximo de errores que se muestran por archivo (por defecto: 20)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = construir_parser().parse_args(argv)

    resultados = recopilar(args.rutas or list(DIRECTORIOS_POR_DEFECTO))

    print("Validación de calidad de datasets")
    print("=" * 33)

    if not resultados:
        print("No se encontraron archivos .csv ni .json para validar.")
        return 1

    for resultado in resultados:
        if not resultado.errores:
            if resultado.ruta.suffix.lower() == ".csv":
                validar_csv(resultado.ruta, resultado)
            else:
                validar_json(resultado.ruta, resultado)
        nombre = nombre_corto(resultado.ruta)
        if resultado.ok:
            print(f"[OK]    {nombre} ({resultado.filas} registros)")
            continue
        print(f"[FALLO] {nombre} ({len(resultado.errores)} errores)")
        for error in resultado.errores[: args.max_errores]:
            print(f"        - {error}")
        restantes = len(resultado.errores) - args.max_errores
        if restantes > 0:
            print(f"        ... y {restantes} errores más")

    con_fallos = sum(1 for r in resultados if not r.ok)
    print(
        f"Resumen: {len(resultados)} archivos | "
        f"{len(resultados) - con_fallos} OK | {con_fallos} con fallos"
    )
    return 1 if con_fallos else 0


if __name__ == "__main__":
    sys.exit(main())
