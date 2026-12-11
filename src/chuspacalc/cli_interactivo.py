"""Modo interactivo (REPL) para ChuspaCalc CLI."""

import json
from inspect import signature

from chuspacalc.core.registry import descubrir_herramientas


def ejecutar_interactivo() -> None:
    """Muestra las herramientas registradas hasta que el usuario elige salir.

    Si la entrada estándar se agota (EOF, por ejemplo ``Ctrl+D`` o una
    redirección vacía), el modo interactivo se cierra igual que con la
    opción "0. Salir", sin traceback.
    """
    try:
        _bucle_interactivo()
    except EOFError:
        print("\nSaliendo...")


def _bucle_interactivo() -> None:
    """Ciclo principal del menú; propaga ``EOFError`` si se agota la entrada."""
    herramientas = descubrir_herramientas()
    while True:
        print("\n=== ChuspaCalc MODO INTERACTIVO ===\n")

        if not herramientas:
            print("No hay herramientas registradas.")
            return

        for indice, herramienta in enumerate(herramientas, start=1):
            print(f"{indice}. {herramienta.nombre}")
        print("0. Salir")

        try:
            opcion = int(input("\nSelecciona una herramienta: "))
        except ValueError:
            print("❌ Debes ingresar un número")
            continue

        if opcion == 0:
            print("Saliendo...")
            return

        if not 1 <= opcion <= len(herramientas):
            print("❌ Opción inválida")
            continue

        herramienta = herramientas[opcion - 1]
        if not callable(getattr(herramienta, "ejecutar", None)):
            print(f"'{herramienta.nombre}' está disponible en la interfaz gráfica.")
            continue

        ejecutar = getattr(herramienta(), "ejecutar")
        parametros: dict[str, object] = {}
        print(f"\n--- {herramienta.nombre} ---\n")

        for parametro in signature(ejecutar).parameters.values():
            conversor, error = {
                int: (int, "Debe ser entero"),
                float: (float, "Debe ser decimal"),
                str: (str, "No puede estar vacío"),
            }.get(parametro.annotation, (json.loads, "Debe ser JSON válido"))
            formato = " (JSON)" if conversor is json.loads else ""
            while True:
                entrada = input(f"Ingrese {parametro.name}{formato}: ")
                try:
                    if not entrada.strip():
                        raise ValueError
                    parametros[parametro.name] = conversor(entrada)
                except ValueError:
                    print(f"❌ {error}")
                    continue
                break

        try:
            resultado = ejecutar(**parametros)
        except (TypeError, ValueError) as error_calculo:
            print(f"❌ {error_calculo}")
            continue

        print("\n=== RESULTADO ===\n")
        print(resultado)
