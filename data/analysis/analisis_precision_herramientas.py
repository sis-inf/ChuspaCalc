
"""Analiza la precisión y los tiempos de ejecución de ChuspaCalc."""

import argparse
import importlib
import json
import math
import statistics
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
ENTRADA = RAIZ / "data" / "processed" / "casos_benchmark_calculo.json"

sys.path.insert(0, str(RAIZ / "src"))


def es_numero(valor):
    """Comprueba si un valor es numérico, excluyendo booleanos."""
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def comparar(obtenido, esperado, tolerancia):
    """Compara resultados y devuelve el estado y el error relativo."""
    if es_numero(esperado):
        if not es_numero(obtenido) or not math.isfinite(obtenido):
            return False, None

        diferencia = abs(obtenido - esperado)
        tolerancia = tolerancia or {}

        absoluta = tolerancia.get("absoluta", 0)
        relativa = tolerancia.get("relativa", 0)

        limite = max(absoluta, relativa * abs(esperado))
        error = diferencia / abs(esperado) if esperado != 0 else None

        return diferencia <= limite, error

    if isinstance(esperado, dict):
        if not isinstance(obtenido, dict):
            return False, None

        estados = []
        errores = []

        for clave, valor in esperado.items():
            if clave not in obtenido:
                return False, None

            correcto, error = comparar(obtenido[clave], valor, tolerancia)
            estados.append(correcto)

            if error is not None:
                errores.append(error)

        return all(estados), max(errores, default=None)

    if isinstance(esperado, (list, tuple)):
        if not isinstance(obtenido, (list, tuple)):
            return False, None

        if len(obtenido) != len(esperado):
            return False, None

        comparaciones = [
            comparar(a, b, tolerancia)
            for a, b in zip(obtenido, esperado, strict=True)
        ]

        errores = [
            error for _, error in comparaciones if error is not None
        ]

        return (
            all(estado for estado, _ in comparaciones),
            max(errores, default=None),
        )

    return type(obtenido) is type(esperado) and obtenido == esperado, None


def ejecutar_caso(caso):
    """Ejecuta un caso y mide su tiempo de ejecución en microsegundos."""
    resultado = {
        "id": caso["id"],
        "carrera": caso["carrera"],
        "herramienta": caso["herramienta"],
        "funcion": caso["funcion"],
        "estado": "FALLO",
        "tiempo_us": None,
        "error_relativo": None,
        "detalle": "",
    }

    esperado = caso["esperado"]
    espera_error = isinstance(esperado, dict) and set(esperado) == {"error"}

    try:
        modulo = caso["modulo"]
        nombre_funcion = caso["funcion"]

        if not modulo.startswith("chuspacalc.modulos."):
            raise ValueError("Módulo fuera de ChuspaCalc")

        if not nombre_funcion.isidentifier() or nombre_funcion.startswith("_"):
            raise ValueError("La función debe ser pública")

        funcion = getattr(importlib.import_module(modulo), nombre_funcion)

        if not callable(funcion):
            raise TypeError("El atributo no es una función")

    except Exception as error:
        resultado["detalle"] = f"Error de importación: {error}"
        return resultado

    inicio = time.perf_counter()

    try:
        obtenido = funcion(**caso["entradas"])
    except Exception as error:
        resultado["tiempo_us"] = (time.perf_counter() - inicio) * 1_000_000

        tipos = {clase.__name__ for clase in type(error).__mro__}

        if espera_error and esperado["error"] in tipos:
            resultado["estado"] = "OK"
            resultado["detalle"] = "Excepción esperada"
        else:
            resultado["detalle"] = f"{type(error).__name__}: {error}"

        return resultado

    resultado["tiempo_us"] = (time.perf_counter() - inicio) * 1_000_000

    if espera_error:
        resultado["detalle"] = f"Se esperaba la excepción {esperado['error']}"
        return resultado

    correcto, error = comparar(
        obtenido,
        esperado,
        caso.get("tolerancia"),
    )

    resultado["estado"] = "OK" if correcto else "FALLO"
    resultado["error_relativo"] = error

    if not correcto:
        resultado["detalle"] = "Resultado diferente o fuera de tolerancia"

    return resultado


def generar_resumen(resultados):
    """Agrupa los resultados y calcula métricas por herramienta."""
    grupos = {}

    for resultado in resultados:
        clave = (resultado["carrera"], resultado["herramienta"])
        grupos.setdefault(clave, []).append(resultado)

    resumen = []

    for (carrera, herramienta), casos in sorted(grupos.items()):
        tiempos = [
            caso["tiempo_us"]
            for caso in casos
            if caso["tiempo_us"] is not None
        ]

        errores = [
            caso["error_relativo"]
            for caso in casos
            if caso["error_relativo"] is not None
        ]

        aprobados = sum(caso["estado"] == "OK" for caso in casos)

        resumen.append({
            "carrera": carrera,
            "herramienta": herramienta,
            "casos": len(casos),
            "aprobados": aprobados,
            "fallidos": len(casos) - aprobados,
            "tiempo_promedio_us": statistics.mean(tiempos) if tiempos else None,
            "error_relativo_maximo": max(errores, default=None),
            "estado": "OK" if aprobados == len(casos) else "FALLO",
        })

    return resumen


def formatear(valor):
    """Formatea una métrica numérica para el reporte Markdown."""
    return f"{valor:.6g}" if valor is not None else "N/A"


def generar_markdown(reporte):
    """Genera una tabla Markdown con las métricas obtenidas."""
    lineas = [
        "# Análisis de precisión de ChuspaCalc",
        "",
        f"- Total de casos: {reporte['total']}",
        f"- Aprobados: {reporte['aprobados']}",
        f"- Fallidos: {reporte['fallidos']}",
        "",
        "| Carrera | Herramienta | Casos | Tiempo medio (us) "
        "| Error relativo máximo | Estado |",
        "|---|---|---:|---:|---:|---|",
    ]

    for fila in reporte["herramientas"]:
        tiempo = formatear(fila["tiempo_promedio_us"])
        error = formatear(fila["error_relativo_maximo"])

        lineas.append(
            f"| {fila['carrera']} | {fila['herramienta']} "
            f"| {fila['casos']} | {tiempo} | {error} | {fila['estado']} |"
        )

    fallidos = [
        caso for caso in reporte["resultados"]
        if caso["estado"] == "FALLO"
    ]

    if fallidos:
        lineas.extend(["", "## Casos fallidos", ""])

        for caso in fallidos:
            lineas.append(f"- {caso['id']}: {caso['detalle']}")

    return "\n".join(lineas) + "\n"


def main():
    """Procesa argumentos, ejecuta los casos y genera el reporte."""
    parser = argparse.ArgumentParser(
        description="Analiza la precisión y tiempos de ChuspaCalc.",
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=ENTRADA,
        help="Ruta del dataset de benchmark JSON.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        help="Ruta del reporte de salida (.json o .md).",
    )

    args = parser.parse_args()

    try:
        if args.output and args.output.suffix.lower() not in {".json", ".md"}:
            raise ValueError("La salida debe tener extensión .json o .md")

        if args.output and args.output.resolve() == args.input.resolve():
            raise ValueError("La salida no puede sobrescribir el dataset")

        with args.input.open(encoding="utf-8") as archivo:
            datos = json.load(archivo)

        casos = datos["casos"]

        if not isinstance(casos, list) or not casos:
            raise ValueError("El dataset no contiene casos válidos")

        resultados = [ejecutar_caso(caso) for caso in casos]
        aprobados = sum(caso["estado"] == "OK" for caso in resultados)

        reporte = {
            "total": len(resultados),
            "aprobados": aprobados,
            "fallidos": len(resultados) - aprobados,
            "herramientas": generar_resumen(resultados),
            "resultados": resultados,
        }

        if args.output:
            if args.output.suffix.lower() == ".json":
                contenido = json.dumps(
                    reporte, indent=2, ensure_ascii=False, allow_nan=False
                ) + "\n"
            else:
                contenido = generar_markdown(reporte)

            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(contenido, encoding="utf-8")
            print(f"Reporte generado: {args.output}")

        print(generar_markdown(reporte))

        return 0 if reporte["fallidos"] == 0 else 1

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
