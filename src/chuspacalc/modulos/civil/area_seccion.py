import math

from chuspacalc.modulos.matematicas.error_validacion import (
    ErrorValidacion,
    validar_numero,
)


def _validar_positivo(valor: object, nombre: str) -> float:
    """Valida que un parámetro sea numérico, finito y positivo."""
    numero = validar_numero(valor, nombre)

    if numero <= 0:
        raise ErrorValidacion(f"El valor de '{nombre}' debe ser mayor que 0")

    return numero


def _validar_resultado(resultado: float) -> float:
    """Valida que el resultado del cálculo sea finito."""
    return validar_numero(resultado, "resultado")


def _potencia(base: float, exponente: int) -> float:
    """Calcula una potencia controlando desbordamientos."""
    try:
        return _validar_resultado(base**exponente)
    except OverflowError as exc:
        raise ErrorValidacion("El cálculo supera el rango numérico permitido") from exc


def area_rectangular(base: float, altura: float) -> float:
    """Calcula el área de una sección rectangular."""
    base = _validar_positivo(base, "base")
    altura = _validar_positivo(altura, "altura")

    return _validar_resultado(base * altura)


def area_circular(radio: float) -> float:
    """Calcula el área de una sección circular maciza."""
    radio = _validar_positivo(radio, "radio")

    return _validar_resultado(math.pi * _potencia(radio, 2))


def area_circular_hueca(
    radio_ext: float,
    radio_int: float,
) -> float:
    """Calcula el área de una sección circular hueca."""
    radio_ext = _validar_positivo(radio_ext, "radio_ext")
    radio_int = _validar_positivo(radio_int, "radio_int")

    if radio_int >= radio_ext:
        raise ErrorValidacion("El radio interior debe ser menor que el radio exterior")

    return _validar_resultado(
        math.pi * (_potencia(radio_ext, 2) - _potencia(radio_int, 2))
    )


def area_perfil_i(
    ancho_ala: float,
    espesor_ala: float,
    altura_alma: float,
    espesor_alma: float,
) -> float:
    """Calcula el área de una sección tipo I."""
    ancho_ala = _validar_positivo(ancho_ala, "ancho_ala")
    espesor_ala = _validar_positivo(espesor_ala, "espesor_ala")
    altura_alma = _validar_positivo(altura_alma, "altura_alma")
    espesor_alma = _validar_positivo(espesor_alma, "espesor_alma")

    return _validar_resultado(2 * ancho_ala * espesor_ala + altura_alma * espesor_alma)


def area_perfil_t(
    ancho_ala: float,
    espesor_ala: float,
    altura_alma: float,
    espesor_alma: float,
) -> float:
    """Calcula el área de una sección tipo T."""
    ancho_ala = _validar_positivo(ancho_ala, "ancho_ala")
    espesor_ala = _validar_positivo(espesor_ala, "espesor_ala")
    altura_alma = _validar_positivo(altura_alma, "altura_alma")
    espesor_alma = _validar_positivo(espesor_alma, "espesor_alma")

    return _validar_resultado(ancho_ala * espesor_ala + altura_alma * espesor_alma)


def momento_inercia_rectangular(
    base: float,
    altura: float,
) -> float:
    """Calcula la inercia centroidal respecto al eje horizontal de un rectángulo."""
    base = _validar_positivo(base, "base")
    altura = _validar_positivo(altura, "altura")

    return _validar_resultado(base * _potencia(altura, 3) / 12)


def momento_inercia_perfil_i(
    ancho_ala: float,
    espesor_ala: float,
    altura_alma: float,
    espesor_alma: float,
) -> float:
    """Calcula la inercia centroidal respecto al eje horizontal de un perfil I.

    La altura del alma es la distancia libre entre las alas. A la inercia
    propia de cada ala se le suma el término de ejes paralelos A * d**2,
    donde d es la distancia del centroide del ala al eje neutro.
    """
    ancho_ala = _validar_positivo(ancho_ala, "ancho_ala")
    espesor_ala = _validar_positivo(espesor_ala, "espesor_ala")
    altura_alma = _validar_positivo(altura_alma, "altura_alma")
    espesor_alma = _validar_positivo(espesor_alma, "espesor_alma")

    inercia_alma = espesor_alma * _potencia(altura_alma, 3) / 12
    inercia_propia_ala = ancho_ala * _potencia(espesor_ala, 3) / 12
    area_ala = ancho_ala * espesor_ala
    distancia_ala = (altura_alma + espesor_ala) / 2

    return _validar_resultado(
        inercia_alma + 2 * (inercia_propia_ala + area_ala * _potencia(distancia_ala, 2))
    )


def radio_giro(inercia: float, area: float) -> float:
    """Calcula el radio de giro como sqrt(I / A)."""
    inercia = _validar_positivo(inercia, "inercia")
    area = _validar_positivo(area, "area")

    return _validar_resultado(math.sqrt(inercia / area))
