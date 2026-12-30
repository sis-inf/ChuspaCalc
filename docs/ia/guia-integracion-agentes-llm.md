# Guía de integración de ChuspaCalc con agentes LLM y MCP

Un modelo de lenguaje (LLM) entiende bien un enunciado, pero puede equivocarse al operar con números. ChuspaCalc hace lo contrario: no interpreta texto libre, pero con los mismos datos siempre devuelve el mismo resultado. Esta guía explica cómo combinarlos para que **el modelo nunca haga la cuenta**.

**Requisitos:** Python 3.10 o superior, ChuspaCalc instalado y una terminal en la raíz del repositorio. Los ejemplos solo usan la librería estándar y no necesitan una cuenta en ningún proveedor.

## 1. Qué se puede usar hoy

| Vía | Estado | Uso recomendado |
|---|---|---|
| CLI con `--json` | Calcula con tres herramientas: `Ley de Ohm`, `Conversión de bases` y `Calculadora científica` | **Vía recomendada** en esta guía |
| API local (`src/chuspacalc/api/servidor_local.py`) | Recibe los parámetros, pero aún no calcula: `resultado` siempre es `null` | No usarla todavía para obtener resultados |
| MCP | El repositorio no incluye un servidor MCP | Se puede construir sobre la CLI (sección 8) |

> **Importante:** con las demás herramientas, la CLI devuelve `"resultado": null` y código de salida `0`. Un agente debe tratar ese caso como un error, no como un cálculo correcto.

## 2. Arquitectura de delegación segura

```mermaid
sequenceDiagram
    actor U as Usuario
    participant M as LLM
    participant A as Adaptador
    participant C as ChuspaCalc (CLI)
    U->>M: Pregunta en lenguaje natural
    M->>A: Herramienta y parámetros
    A->>A: Valida nombre, tipos y dominio
    A->>C: chuspacalc --json ...
    C-->>A: JSON o error
    A-->>M: Resultado o motivo del rechazo
    M-->>U: Explicación con el valor calculado
```

| Componente | Qué hace | Qué no debe hacer |
|---|---|---|
| LLM | Elige la herramienta, extrae los parámetros y explica el resultado | Calcular, completar datos que faltan o corregir el resultado |
| Adaptador | Valida la petición, ejecuta la CLI e interpreta la respuesta | Confiar en lo que envía el modelo |
| ChuspaCalc | Valida los datos y calcula | Interpretar lenguaje natural |

El adaptador es código propio de la integración. Es la pieza que hace segura la delegación, porque sus controles se cumplen aunque el modelo ignore las instrucciones.

## 3. Qué esquema entregar al modelo

Para usar *tool calling*, el modelo necesita una lista de herramientas con sus parámetros. ChuspaCalc ofrece dos fuentes, con los mismos 21 nombres:

| Fuente | Contenido | Para qué sirve |
|---|---|---|
| [`esquema-tool-calling-llm.json`](./esquema-tool-calling-llm.json) | Parámetros de cálculo con unidades, rangos y valores admitidos | Definir las herramientas que ve el modelo |
| `src/chuspacalc/core/esquema_llm.py` | Esquema generado a partir de los métodos públicos de cada clase | Saber qué herramientas existen en la versión instalada |

El esquema generado describe métodos, no magnitudes: en `ley_de_ohm` no aparecen `voltaje`, `corriente` ni `resistencia`. Por eso conviene entregar al modelo el catálogo JSON y usar `esquema_llm.py` para comprobar que ambos siguen coincidiendo:

```python
import json
from pathlib import Path

from chuspacalc.core.esquema_llm import exportar_esquema_llm

catalogo = json.loads(
    Path("docs/ia/esquema-tool-calling-llm.json").read_text(encoding="utf-8")
)
en_catalogo = {herramienta["name"] for herramienta in catalogo}
instaladas = {herramienta["name"] for herramienta in exportar_esquema_llm()}

print("Herramientas instaladas:", len(instaladas))
print("Diferencias:", sorted(en_catalogo ^ instaladas))
```

```text
Herramientas instaladas: 21
Diferencias: []
```

Al registrar las herramientas en un proveedor, ten en cuenta que:

- El nombre del campo del esquema cambia: algunos usan `parameters` y otros `input_schema`. El contenido es el mismo.
- El catálogo incluye la clave `unit` y, en algunas herramientas, `anyOf`, `allOf` o `not`. Si el proveedor no las acepta, quítalas de la copia que envías y mantén esas reglas en el adaptador.

## 4. La salida `--json` de la CLI

La opción `--json` es global y va **antes** del nombre de la herramienta:

```bash
python -m chuspacalc --json "Ley de Ohm" --voltaje=12 --resistencia=4
```

```json
{
  "herramienta": "Ley de Ohm",
  "parametros": {
    "voltaje": 12.0,
    "resistencia": 4.0
  },
  "resultado": {
    "voltaje": 12.0,
    "unidad_v": "V",
    "corriente": 3.0,
    "unidad_i": "A",
    "resistencia": 4.0,
    "unidad_r": "Ω"
  }
}
```

`Ω` es el símbolo `Ω`; cualquier lector de JSON lo convierte. Usa la forma `--opcion=valor` para que los valores negativos no se confundan con otra opción.

| Código de salida | Significado | Dónde está el detalle |
|---|---|---|
| `0` | Terminó sin errores. Comprueba que `resultado` no sea `null` | `stdout`, en JSON |
| `1` | Los datos no son válidos para el cálculo | `stderr`, en texto |
| `2` | Opciones mal escritas, incompletas o de tipo incorrecto | `stderr`, en texto |

Los errores **no** se devuelven en JSON, incluso con `--json`. Revisa el código de salida antes de leer `stdout`.

## 5. Adaptador de ejemplo

Guarda este código como `adaptador_chuspacalc.py` en la raíz del repositorio. Es un ejemplo para adaptar a tu integración y no forma parte de ChuspaCalc.

```python
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

CATALOGO = Path("docs/ia/esquema-tool-calling-llm.json")

# Solo las herramientas que la CLI puede calcular.
PERMITIDAS = {
    "ley_de_ohm": "Ley de Ohm",
    "conversion_de_bases": "Conversión de bases",
    "calculadora_cientifica": "Calculadora científica",
}

# La CLI convierte a todas las bases a la vez y no acepta una base de destino.
NO_DISPONIBLES_EN_CLI = {"conversion_de_bases": {"base_destino"}}

TIPOS = {"number": (int, float), "integer": int, "string": str}


def cargar_herramientas():
    """Devuelve las definiciones del catálogo que se entregan al modelo."""
    herramientas = {}
    for definicion in json.loads(CATALOGO.read_text(encoding="utf-8")):
        nombre = definicion["name"]
        if nombre not in PERMITIDAS:
            continue
        esquema = definicion["parameters"]
        for sobrante in NO_DISPONIBLES_EN_CLI.get(nombre, ()):
            esquema["properties"].pop(sobrante)
            esquema["required"].remove(sobrante)
        herramientas[nombre] = definicion
    return herramientas


def validar(nombre, argumentos, herramientas):
    """Devuelve el motivo del rechazo, o None si la petición es aceptable."""
    if nombre not in herramientas:
        return f"Herramienta no permitida: {nombre}"
    if not isinstance(argumentos, dict):
        return "Los argumentos deben ser un objeto JSON."

    esquema = herramientas[nombre]["parameters"]
    faltantes = [p for p in esquema["required"] if p not in argumentos]
    if faltantes:
        return f"Faltan parámetros: {', '.join(faltantes)}"

    for parametro, valor in argumentos.items():
        regla = esquema["properties"].get(parametro)
        if regla is None:
            return f"Parámetro desconocido: {parametro}"
        if isinstance(valor, bool) or not isinstance(valor, TIPOS[regla["type"]]):
            return f"'{parametro}' debe ser de tipo {regla['type']}."
        if isinstance(valor, float) and not math.isfinite(valor):
            return f"'{parametro}' debe ser un número finito."
        if "enum" in regla and valor not in regla["enum"]:
            return f"'{parametro}' debe ser uno de {regla['enum']}."
        if len(str(valor)) > regla.get("maxLength", 512):
            return f"'{parametro}' es demasiado largo."

    # Regla propia de la integración: ChuspaCalc acepta resistencias negativas.
    if nombre == "ley_de_ohm" and argumentos.get("resistencia", 1) <= 0:
        return "La resistencia debe ser mayor que cero."

    return None


def ejecutar(nombre, argumentos, herramientas):
    """Valida la petición del modelo y la calcula con la CLI."""
    motivo = validar(nombre, argumentos, herramientas)
    if motivo:
        return {"ok": False, "error": motivo}

    comando = [sys.executable, "-m", "chuspacalc", "--json", PERMITIDAS[nombre]]
    for parametro, valor in argumentos.items():
        comando.append(f"--{parametro.replace('_', '-')}={valor}")

    try:
        proceso = subprocess.run(
            comando,
            capture_output=True,
            encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "El cálculo superó el tiempo máximo."}

    if proceso.returncode != 0:
        lineas = proceso.stderr.strip().splitlines() or ["Error desconocido."]
        return {"ok": False, "error": lineas[-1]}

    resultado = json.loads(proceso.stdout)["resultado"]
    if resultado is None:
        return {"ok": False, "error": "La herramienta no devolvió un resultado."}
    return {"ok": True, "resultado": resultado}


def numeros_sin_origen(argumentos, mensaje):
    """Devuelve los parámetros numéricos que no aparecen en el mensaje."""
    encontrados = re.findall(r"-?\d+(?:[.,]\d+)?", mensaje)
    citados = {float(numero.replace(",", ".")) for numero in encontrados}
    return [
        parametro
        for parametro, valor in argumentos.items()
        if isinstance(valor, (int, float)) and float(valor) not in citados
    ]


if __name__ == "__main__":
    herramientas = cargar_herramientas()
    peticiones = [
        ("ley_de_ohm", {"voltaje": 12, "resistencia": 4}),
        ("conversion_de_bases", {"numero": "FF", "base_origen": 16}),
        ("calculadora_cientifica", {"expresion": "sqrt(2)*3"}),
        ("ley_de_ohm", {"voltaje": 12}),
        ("ley_de_ohm", {"voltaje": "doce", "resistencia": 4}),
        ("ley_de_ohm", {"voltaje": 12, "resistencia": -4}),
        ("ley_de_ohm", {"voltaje": 12, "potencia": 36}),
        ("conversion_de_bases", {"numero": "9", "base_origen": 7}),
        ("calculadora_cientifica", {"expresion": "1/0"}),
        ("potencia_trifasica", {"voltaje_linea": 400}),
    ]
    for nombre, argumentos in peticiones:
        print(nombre, argumentos)
        respuesta = ejecutar(nombre, argumentos, herramientas)
        print("  ->", json.dumps(respuesta, ensure_ascii=False))

    mensaje = "¿Qué corriente circula con 12 V?"
    print(numeros_sin_origen({"voltaje": 12, "resistencia": 4}, mensaje))
```

Ejecútalo con `python adaptador_chuspacalc.py`:

```text
ley_de_ohm {'voltaje': 12, 'resistencia': 4}
  -> {"ok": true, "resultado": {"voltaje": 12.0, "unidad_v": "V", "corriente": 3.0, "unidad_i": "A", "resistencia": 4.0, "unidad_r": "Ω"}}
conversion_de_bases {'numero': 'FF', 'base_origen': 16}
  -> {"ok": true, "resultado": {"decimal": "255", "binario": "11111111", "octal": "377", "hexadecimal": "FF"}}
calculadora_cientifica {'expresion': 'sqrt(2)*3'}
  -> {"ok": true, "resultado": 4.242640687119286}
ley_de_ohm {'voltaje': 12}
  -> {"ok": false, "error": "Error en Ley de Ohm: Debe proporcionar exactamente dos parámetros"}
ley_de_ohm {'voltaje': 'doce', 'resistencia': 4}
  -> {"ok": false, "error": "'voltaje' debe ser de tipo number."}
ley_de_ohm {'voltaje': 12, 'resistencia': -4}
  -> {"ok": false, "error": "La resistencia debe ser mayor que cero."}
ley_de_ohm {'voltaje': 12, 'potencia': 36}
  -> {"ok": false, "error": "Parámetro desconocido: potencia"}
conversion_de_bases {'numero': '9', 'base_origen': 7}
  -> {"ok": false, "error": "'base_origen' debe ser uno de [2, 8, 10, 16]."}
calculadora_cientifica {'expresion': '1/0'}
  -> {"ok": false, "error": "Error en Calculadora científica: Error: División por cero."}
potencia_trifasica {'voltaje_linea': 400}
  -> {"ok": false, "error": "Herramienta no permitida: potencia_trifasica"}
['resistencia']
```

### Recorrido completo

Los textos del modelo son ilustrativos, porque cambian según el proveedor. Los valores son los que devuelve ChuspaCalc.

1. **Usuario:** «Tengo una fuente de 12 V y una resistencia de 4 Ω. ¿Qué corriente circula?»
2. **El modelo extrae:** `ley_de_ohm` con `{"voltaje": 12, "resistencia": 4}`.
3. **El adaptador valida y ChuspaCalc calcula:** `"corriente": 3.0`, `"unidad_i": "A"`.
4. **El modelo explica:** «Circula una corriente de 3 A, calculada con I = V / R».

## 6. Guardrails

### 6.1 Parámetros inventados

Si falta un dato, un modelo puede suponerlo. Un valor inventado pero válido pasa todas las validaciones de tipo, así que hacen falta controles específicos:

- **Comparar con el mensaje.** `numeros_sin_origen` señala los números que el usuario no escribió. En el ejemplo, detecta que la resistencia no estaba en la pregunta.
- **Pedir confirmación, no rechazar.** Un valor puede faltar por un motivo legítimo: «4 kΩ» se envía como `4000`. Muestra el dato al usuario y calcula solo si lo confirma.
- **No completar valores por defecto en silencio.** Si el catálogo define un `default`, como `modo_angular` en la calculadora científica, indica en la respuesta cuál se usó.

Esta comparación solo mira números. No detecta un valor asignado a la magnitud equivocada, por lo que conviene mostrar siempre los parámetros usados junto al resultado.

### 6.2 Datos fuera de dominio

- **Lista cerrada de herramientas.** El adaptador solo acepta las de `PERMITIDAS`, aunque el modelo pida otra.
- **Reglas físicas propias.** ChuspaCalc rechaza una resistencia igual a cero, pero acepta una negativa. Si tu caso de uso no la admite, añade la regla al adaptador, como en el ejemplo.
- **Unidades.** La CLI no convierte: espera voltios, amperios y ohmios. Indica la unidad en la descripción de cada parámetro, como hace el catálogo.

### 6.3 Ejecución segura

- Pasa los argumentos como lista y nunca uses `shell=True`: el texto del modelo no debe llegar a una terminal.
- Define un tiempo máximo y un tamaño máximo para los textos.
- No expongas la API local fuera de `localhost`. Sus riesgos conocidos están en la [revisión de seguridad](../../security/revisiones/api-local.md).

### 6.4 Instrucciones para el modelo

Completan los controles anteriores, pero no los sustituyen:

```text
Usa las herramientas de ChuspaCalc para cualquier cálculo. No calcules por tu cuenta.
Usa solo datos que haya dado el usuario. Si falta alguno, pregúntalo.
Si la herramienta devuelve un error, explícalo y no propongas un resultado.
Presenta el valor y la unidad tal como los devuelve la herramienta.
```

## 7. Errores de validación

Devuelve el error al modelo como resultado de la herramienta, para que pueda corregirse o preguntar:

| Situación | Quién la detecta | Qué debe hacer el agente |
|---|---|---|
| Herramienta no permitida | Adaptador | Decir que ese cálculo no está disponible |
| Parámetro desconocido o tipo incorrecto | Adaptador | Corregir la llamada y reintentar |
| Falta una magnitud | Adaptador o ChuspaCalc | Pedir el dato al usuario |
| Valor fuera de dominio | Adaptador o ChuspaCalc | Explicar el motivo y pedir otro valor |
| `resultado` es `null` | Adaptador | Informar de que no hubo cálculo |
| Tiempo agotado | Adaptador | Informar del fallo sin estimar un resultado |

Limita los reintentos, por ejemplo a dos. Si el error continúa, muéstralo al usuario. **Nunca permitas que el modelo responda con un número propio cuando la herramienta falla.**

## 8. Integración mediante MCP

El *Model Context Protocol* (MCP) es un protocolo abierto para que una aplicación con LLM descubra y llame herramientas externas. ChuspaCalc no incluye un servidor MCP, pero las funciones del adaptador cubren lo que necesitaría:

| Operación MCP | Función del adaptador |
|---|---|
| `tools/list` | `cargar_herramientas()`, con cada esquema en el campo `inputSchema` |
| `tools/call` | `ejecutar(nombre, argumentos, herramientas)` |
| Error de la herramienta | Respuesta con `isError: true` y el texto de `error` |

Al construirlo, mantén los controles de la sección 6 dentro del servidor: distintos clientes pueden conectarse a él y no todos aplicarán los suyos. Si usas el transporte por `stdio`, no escribas mensajes propios en `stdout`, porque ese canal está reservado para el protocolo.

## 9. Lista de comprobación

- [ ] El modelo recibe solo las herramientas que la CLI puede calcular.
- [ ] Cada petición se valida fuera del modelo.
- [ ] Los datos que no aparecen en el mensaje se confirman con el usuario.
- [ ] Se revisan el código de salida y que `resultado` no sea `null`.
- [ ] Ante un error no se muestra ningún número estimado.
- [ ] La respuesta final incluye los parámetros, el valor y la unidad.

## Referencias

- [Catálogo JSON Schema de herramientas](./esquema-tool-calling-llm.json)
- [Modo CLI y comandos](../usuario/03-modo-cli-y-comandos/README.md)
- [Especificación de la API local](../api/openapi-servidor-local.yaml)
- `src/chuspacalc/core/esquema_llm.py`: generación del esquema desde el registro de herramientas.
- `src/chuspacalc/cli.py`: herramientas y opciones que admite la CLI.
