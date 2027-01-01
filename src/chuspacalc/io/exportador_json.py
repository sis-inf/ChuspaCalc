"""Módulo para exportar resultados de cálculo a archivos JSON."""

import json
from pathlib import Path
from typing import Any

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


class ErrorTipoExportacion(ErrorValidacion, TypeError):
    """Error de validación por tipo de dato incorrecto.

    Hereda de `ErrorValidacion` y `TypeError` para conservar
    la compatibilidad con código que ya capturaba `TypeError`.
    """


def _validar_ruta(ruta_archivo: object) -> str:
    """Valida que la ruta esté dentro del directorio autorizado.

    El directorio de trabajo actual se considera la raíz autorizada.
    Se rechazan rutas absolutas externas, traversal y enlaces
    simbólicos que permitan escapar de dicha raíz.

    Args:
        ruta_archivo: Ruta del archivo a validar.

    Returns:
        Ruta absoluta y resuelta dentro del directorio autorizado.

    Raises:
        ErrorTipoExportacion: Si la ruta no es texto.
        ErrorValidacion: Si está vacía, no puede resolverse
            o escapa del directorio autorizado.
    """
    if not isinstance(ruta_archivo, str):
        raise ErrorTipoExportacion(
            f"La ruta debe ser texto, se recibió {type(ruta_archivo).__name__}"
        )

    if not ruta_archivo.strip():
        raise ErrorValidacion("La ruta del archivo no puede estar vacía")

    try:
        directorio_autorizado = Path.cwd().resolve()
        ruta_resuelta = Path(ruta_archivo).resolve(strict=False)
        ruta_resuelta.relative_to(directorio_autorizado)
    except ValueError as error:
        raise ErrorValidacion(
            "La ruta del archivo está fuera del directorio autorizado"
        ) from error
    except (OSError, RuntimeError) as error:
        raise ErrorValidacion(
            f"No se pudo validar la ruta del archivo: {error}"
        ) from error

    return str(ruta_resuelta)


def _escribir_json(datos: Any, ruta_archivo: str, sobreescribir: bool) -> None:
    """Escribe datos como JSON con indentación de 2 espacios.

    Args:
        datos: Objeto serializable a JSON.
        ruta_archivo: Ruta de destino previamente validada.
        sobreescribir: Si es False y el archivo existe, falla.

    Raises:
        FileExistsError: Si el archivo existe y no se permite sobrescribir.
        ErrorValidacion: Si los datos no son serializables a JSON.
    """
    ruta = Path(ruta_archivo)

    if ruta.exists() and not sobreescribir:
        raise FileExistsError(ruta_archivo)

    try:
        contenido = json.dumps(datos, indent=2, ensure_ascii=False)
    except (TypeError, ValueError) as error:
        raise ErrorValidacion(
            f"Los datos no se pueden serializar a JSON: {error}"
        ) from error

    ruta.parent.mkdir(parents=True, exist_ok=True)

    with ruta.open("w", encoding="utf-8") as archivo:
        archivo.write(contenido)


def exportar_resultado(
    resultado: dict[str, Any], ruta_archivo: str, sobreescribir: bool = False
) -> None:
    """Exporta un diccionario a un archivo JSON.

    Args:
        resultado: Diccionario a exportar.
        ruta_archivo: Ruta del archivo JSON de destino.
        sobreescribir: Si es True, reemplaza un archivo existente.

    Raises:
        ErrorTipoExportacion: Si resultado no es dict o la ruta no es texto.
        ErrorValidacion: Si la ruta no está autorizada o los datos no son serializables.
        FileExistsError: Si el archivo existe y no se permite sobrescribir.
    """
    if not isinstance(resultado, dict):
        raise ErrorTipoExportacion(
            f"Se esperaba un dict, se recibió {type(resultado).__name__}"
        )

    ruta = _validar_ruta(ruta_archivo)
    _escribir_json(resultado, ruta, sobreescribir)


def exportar_lista(
    resultados: list[Any], ruta_archivo: str, sobreescribir: bool = False
) -> None:
    """Exporta una lista de resultados a un archivo JSON.

    Args:
        resultados: Lista a exportar.
        ruta_archivo: Ruta del archivo JSON de destino.
        sobreescribir: Si es True, reemplaza un archivo existente.

    Raises:
        ErrorTipoExportacion: Si resultados no es list o la ruta no es texto.
        ErrorValidacion: Si la ruta no está autorizada o los datos no son serializables.
        FileExistsError: Si el archivo existe y no se permite sobrescribir.
    """
    if not isinstance(resultados, list):
        raise ErrorTipoExportacion(
            f"Se esperaba una list, se recibió {type(resultados).__name__}"
        )

    ruta = _validar_ruta(ruta_archivo)
    _escribir_json(resultados, ruta, sobreescribir)
