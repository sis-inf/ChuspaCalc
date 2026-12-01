"""
Calculadora de la media ponderada de un conjunto de valores.
"""

import math
import sys

def _producto_ponderado_seguro(valor, peso_escalado, suma_pesos_escalados):
    """
    Calcula (valor * peso_escalado) / suma_pesos_escalados evitando
    desbordamientos intermedios y pérdida innecesaria por subdesbordamiento.
    """
    valor_float = float(valor)
    if valor_float == 0.0 or peso_escalado == 0.0:
        return 0.0

    peso_normalizado = peso_escalado / suma_pesos_escalados

    # Si peso_normalizado no sufrió subdesbordamiento a 0 y el producto directo
    # no desborda, se usa la multiplicación directa normalizada.
    if peso_normalizado > 0.0:
        abs_valor = abs(valor_float)
        if abs_valor <= sys.float_info.max / peso_normalizado:
            producto = valor_float * peso_normalizado
            if math.isfinite(producto):
                return producto

    # Alternativa segura cuando peso_normalizado es subnormal o hay riesgo de overflow:
    # dividir primero el factor mayor por suma_pesos_escalados o escalar exponentes.
    if abs(valor_float) >= peso_escalado:
        return (valor_float / suma_pesos_escalados) * peso_escalado
    return valor_float * (peso_escalado / suma_pesos_escalados)

def calcular_media_ponderada(valores, pesos):
    """
    Calcula el promedio ponderado de una colección de valores.

    Args:
        valores: Lista de valores numéricos.
        pesos: Lista de pesos correspondientes a cada valor.

    Returns:
        La media ponderada calculada.

    Raises:
        TypeError: Si los argumentos no son listas o contienen
            valores no numéricos.
        ValueError: Si las listas están vacías, tienen distinta
            longitud, contienen valores no finitos o si los pesos
            son negativos o suman cero.
    """
    if not isinstance(valores, (list, tuple)):
        raise TypeError("Los valores deben ser una lista o tupla.")

    if not isinstance(pesos, (list, tuple)):
        raise TypeError("Los pesos deben ser una lista o tupla.")

    if not valores or not pesos:
        raise ValueError("Las listas no pueden estar vacías.")

    if len(valores) != len(pesos):
        raise ValueError("Las listas deben tener la misma longitud.")

    valores_float = []
    for valor in valores:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("Todos los valores deben ser numéricos.")

        try:
            valor_float = float(valor)
        except OverflowError as error:
            raise ValueError("Los valores deben ser finitos.") from error

        if not math.isfinite(valor_float):
            raise ValueError("Los valores deben ser finitos.")

        valores_float.append(valor_float)

    pesos_float = []
    for peso in pesos:
        if isinstance(peso, bool) or not isinstance(peso, (int, float)):
            raise TypeError("Todos los pesos deben ser numéricos.")

        try:
            peso_float = float(peso)
        except OverflowError as error:
            raise ValueError("Los pesos deben ser finitos.") from error

        if not math.isfinite(peso_float):
            raise ValueError("Los pesos deben ser finitos.")

        if peso_float < 0:
            raise ValueError("Los pesos no pueden ser negativos.")

        pesos_float.append(peso_float)

    try:
        peso_maximo = max(pesos_float)
        if not math.isfinite(peso_maximo) or peso_maximo <= 0.0:
            raise ValueError("La suma de los pesos debe ser mayor que cero.")

        # Escalar por el peso máximo garantiza que cada peso esté en [0.0, 1.0]
        # y evita desbordamientos al sumar pesos muy grandes (p. ej. [1e308, 1e308]).
        pesos_escalados = [peso / peso_maximo for peso in pesos_float]
        suma_pesos_escalados = math.fsum(pesos_escalados)

        if not math.isfinite(suma_pesos_escalados) or suma_pesos_escalados <= 0.0:
            raise ValueError("La suma de los pesos debe ser mayor que cero.")

        terminos_ponderados = [
            _producto_ponderado_seguro(valor, peso_esc, suma_pesos_escalados)
            for valor, peso_esc in zip(valores_float, pesos_escalados)
        ]
        resultado = math.fsum(terminos_ponderados)
        
    except OverflowError as error:
        raise ValueError("El resultado está fuera del rango permitido.") from error

    if not math.isfinite(resultado):
        raise ValueError("El resultado debe ser finito.")

    return resultado
