import math
from collections.abc import Callable, Iterable, Mapping
from numbers import Real
from typing import Any

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

from .calculo_area import (
    area_circulo,
    area_rectangulo,
    area_triangulo,
)
from .volumen import (
    volumen_cilindro,
    volumen_cono,
    volumen_cubo,
    volumen_esfera,
    volumen_paralelepipedo,
)

FUNCIONES_AREA: dict[str, Callable[..., float]] = {
    "triangulo": area_triangulo,
    "circulo": area_circulo,
    "rectangulo": area_rectangulo,
}

FUNCIONES_VOLUMEN: dict[str, Callable[..., float]] = {
    "cubo": volumen_cubo,
    "esfera": volumen_esfera,
    "cilindro": volumen_cilindro,
    "cono": volumen_cono,
    "paralelepipedo": volumen_paralelepipedo,
}

_OPERACIONES_VALIDAS = ("sumar", "restar")


def _validar_numero_real_finito(valor: Any, contexto: str) -> float:
    """Valida que un valor sea numérico real y finito (excluyendo bool)."""
    if isinstance(valor, bool) or not isinstance(valor, Real):
        raise ErrorValidacion(f"{contexto} debe ser un número real válido")

    numero = float(valor)
    if not math.isfinite(numero):
        raise ErrorValidacion(f"{contexto} debe ser un número finito")

    return numero


def _validar_parametros_numericos(
    parametros: Mapping[str, Any],
    indice: int,
) -> dict[str, float]:
    """Valida que todos los parámetros de la figura sean numéricos reales y finitos."""
    parametros_validados: dict[str, float] = {}
    for clave, valor in parametros.items():
        if not isinstance(clave, str) or not clave.strip():
            raise ErrorValidacion(
                f"Figura {indice}: cada nombre de parámetro debe ser un texto no vacío"
            )
        parametros_validados[clave] = _validar_numero_real_finito(
            valor,
            f"Figura {indice}: el parámetro '{clave}'",
        )
    return parametros_validados


def _validar_figura(
    indice: int,
    figura: Any,
) -> tuple[str, dict[str, float], str]:
    """Valida la estructura, operación y parámetros de un descriptor de figura."""
    if not isinstance(figura, Mapping):
        raise ErrorValidacion(f"Figura {indice}: el descriptor debe ser un mapeo")

    for clave in ("tipo", "parametros"):
        if clave not in figura:
            raise ErrorValidacion(f"Figura {indice}: falta la clave '{clave}'")

    tipo = figura["tipo"]
    parametros = figura["parametros"]
    operacion = figura.get("operacion", "sumar")

    if not isinstance(tipo, str) or not tipo.strip():
        raise ErrorValidacion(f"Figura {indice}: 'tipo' debe ser un texto no vacío")

    if not isinstance(parametros, Mapping):
        raise ErrorValidacion(f"Figura {indice}: 'parametros' debe ser un mapeo")

    if not isinstance(operacion, str) or operacion not in _OPERACIONES_VALIDAS:
        raise ErrorValidacion(f"Operación no válida: {operacion}")

    parametros_limpios = _validar_parametros_numericos(parametros, indice)
    return tipo, parametros_limpios, operacion


def _validar_coleccion_figuras(figuras: Iterable[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """Valida que la colección de figuras sea iterable y no una cadena o mapeo único."""
    if isinstance(figuras, (str, bytes, Mapping)) or not isinstance(figuras, Iterable):
        raise ErrorValidacion("'figuras' debe ser una colección iterable de descriptores")
    return list(figuras)


def _calcular_compuesto(
    figuras: Iterable[Mapping[str, Any]],
    funciones: Mapping[str, Callable[..., float]],
    categoria: str,
) -> float:
    """Calcula el acumulado de área o volumen para una colección de figuras."""
    lista_figuras = _validar_coleccion_figuras(figuras)
    total = 0.0

    for indice, figura in enumerate(lista_figuras):
        tipo, parametros, operacion = _validar_figura(indice, figura)

        if tipo not in funciones:
            raise ErrorValidacion(f"Figura de {categoria} no soportada: {tipo}")

        try:
            resultado_raw = funciones[tipo](**parametros)
        except ErrorValidacion:
            raise
        except (TypeError, ValueError, ZeroDivisionError, ArithmeticError) as exc:
            raise ErrorValidacion(
                f"Figura {indice} ('{tipo}'): error al calcular {categoria}: {exc}"
            ) from exc

        resultado = _validar_numero_real_finito(
            resultado_raw,
            f"Figura {indice} ('{tipo}'): el resultado de {categoria}",
        )

        if operacion == "sumar":
            total += resultado
        else:
            total -= resultado

        if not math.isfinite(total):
            raise ErrorValidacion(
                f"Figura {indice} ('{tipo}'): el total acumulado de {categoria} no es finito"
            )

    return _validar_numero_real_finito(total, f"El total de {categoria}")


def calcular_area_compuesta(figuras: Iterable[Mapping[str, Any]]) -> float:
    """
    Calcula el área total de una figura compuesta.

    Cada figura debe tener el siguiente formato:

    {
        "tipo": "rectangulo",
        "parametros": {
            "base": 10,
            "altura": 5
        },
        "operacion": "sumar"
    }
    """
    return _calcular_compuesto(figuras, FUNCIONES_AREA, "área")


def calcular_volumen_compuesto(figuras: Iterable[Mapping[str, Any]]) -> float:
    """
    Calcula el volumen total de una figura compuesta.

    Cada figura debe tener el siguiente formato:

    {
        "tipo": "cilindro",
        "parametros": {
            "radio": 2,
            "altura": 5
        },
        "operacion": "sumar"
    }
    """
    return _calcular_compuesto(figuras, FUNCIONES_VOLUMEN, "volumen")