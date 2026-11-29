import math
from numbers import Real

from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def _como_real(nombre: str, valor: object) -> float:
    """Valida que el valor sea un número real y lo convierte a float.

    Args:
        nombre: Nombre del parámetro, usado en el mensaje de error.
        valor: Valor recibido.

    Returns:
        El valor convertido a float.

    Raises:
        ErrorValidacion: Si el valor es booleano, no es un número real o
            es demasiado grande para representarse como float.
    """
    if isinstance(valor, bool) or not isinstance(valor, Real):
        mensaje = f"{nombre} debe ser un número real, se recibió: {valor!r}"
        raise ErrorValidacion(mensaje)

    try:
        return float(valor)
    except OverflowError as error:
        raise ErrorValidacion(f"{nombre} excede el rango numérico") from error


def calcular_potencia_trifasica(
    voltaje_linea: float,
    corriente_linea: float,
    factor_potencia: float,
    conexion: str = "estrella",
) -> dict[str, float]:
    """
    Calcula la potencia trifásica activa, reactiva y aparente.

    Fórmulas:
        P = √3 · V_linea · I_linea · cos(φ)
        Q = √3 · V_linea · I_linea · sin(φ)
        S = √3 · V_linea · I_linea

    Unidades:
        - V_linea: voltaje de línea en Volts (V)
        - I_linea: corriente de línea en Amperes (A)
        - cos(φ): factor de potencia (adimensional, entre 0 y 1)
        - P: potencia activa en Watts (W)
        - Q: potencia reactiva en Volt-Amperes reactivos (VAR)
        - S: potencia aparente en Volt-Amperes (VA)

    Args:
        voltaje_linea: Voltaje de línea en Volts
        corriente_linea: Corriente de línea en Amperes
        factor_potencia: Factor de potencia (cos φ), entre 0 y 1
        conexion: Tipo de conexión, 'estrella' o 'triangulo' (default: 'estrella')

    Returns:
        Diccionario con las potencias calculadas:
        {
            'potencia_activa': P en Watts,
            'potencia_reactiva': Q en VAR,
            'potencia_aparente': S en VA
        }

    Raises:
        ErrorValidacion: Si algún parámetro numérico no es un número real,
            es NaN, infinito o está fuera de dominio, o si la conexión no es
            válida, o si alguna potencia calculada no es finita (por
            desbordamiento).
            ErrorValidacion hereda de ValueError.
    """
    voltaje_linea = _como_real("voltaje_linea", voltaje_linea)
    corriente_linea = _como_real("corriente_linea", corriente_linea)
    factor_potencia = _como_real("factor_potencia", factor_potencia)

    if not math.isfinite(voltaje_linea) or voltaje_linea <= 0:
        raise ErrorValidacion("voltaje_linea debe ser mayor que 0 y finito")

    if not math.isfinite(corriente_linea) or corriente_linea <= 0:
        raise ErrorValidacion("corriente_linea debe ser mayor que 0 y finita")

    if not math.isfinite(factor_potencia) or not 0 <= factor_potencia <= 1:
        raise ErrorValidacion("factor_potencia debe estar entre 0 y 1 y ser finito")

    if conexion not in ("estrella", "triangulo"):
        raise ErrorValidacion("conexion debe ser 'estrella' o 'triangulo'")

    # Calcular el ángulo de fase φ a partir del factor de potencia
    angulo_fase = math.acos(factor_potencia)

    # Calcular potencias trifásicas
    # La fórmula es la misma para estrella y triángulo usando valores de línea
    raiz_3 = math.sqrt(3)
    potencia_aparente = raiz_3 * voltaje_linea * corriente_linea
    potencia_activa = potencia_aparente * factor_potencia
    potencia_reactiva = potencia_aparente * math.sin(angulo_fase)

    potencias = (potencia_activa, potencia_reactiva, potencia_aparente)
    if not all(math.isfinite(valor) for valor in potencias):
        mensaje = "el resultado debe ser finito: los valores exceden el rango numérico"
        raise ErrorValidacion(mensaje)

    return {
        "potencia_activa": float(potencia_activa),
        "potencia_reactiva": float(potencia_reactiva),
        "potencia_aparente": float(potencia_aparente),
    }
