# Capítulo 03 — Modo CLI y comandos

## 1. Propósito y qué aprenderás

En este capítulo usarás ChuspaCalc desde la terminal, sin abrir la ventana gráfica. Es útil para obtener un resultado rápido, repetir un cálculo o guardar la salida en formato JSON para otros programas.

**Al terminar sabrás:**

- Escribir un comando de ChuspaCalc con la sintaxis correcta.
- Ver la ayuda y la versión del programa.
- Listar las herramientas disponibles y filtrarlas por carrera.
- Calcular con una herramienta indicando sus datos como opciones.
- Obtener el resultado en formato JSON.
- Entender los mensajes de error y los códigos de salida.

**Requisitos previos:**

- Haber completado el [Capítulo 01](../01-instalacion-y-primer-inicio/README.md): ChuspaCalc instalado y entorno virtual activo.
- Tener una terminal abierta en la carpeta del proyecto.

> **Nota:** en Windows PowerShell, si ves letras raras como `├¡` en lugar de tildes, escribe `$env:PYTHONIOENCODING = "utf-8"` antes de ejecutar los comandos. Vale solo para esa ventana.

## 2. Explicación paso a paso

### 2.1 Sintaxis general

Todos los comandos empiezan igual:

```text
python -m chuspacalc [--json] <comando o herramienta> [opciones]
```

- **Comandos propios:** `listar`, `version` e `interactivo`.
- **Herramientas:** se escriben por su nombre exacto, por ejemplo `Ley de Ohm`.
- **Nombres con espacios:** escríbelos entre comillas (`"Ley de Ohm"`). Sin comillas, la terminal los toma como varias palabras y el comando falla.
- **Tildes y mayúsculas:** cuentan. Escribe `Calculadora científica`, no `calculadora cientifica`.

### 2.2 Ver la ayuda

```text
python -m chuspacalc --help
```

Muestra la descripción general, las opciones disponibles (`--help`, `--version`, `--json`) y una línea por cada comando y herramienta.

Para ver las opciones de una herramienta, añade `--help` después de su nombre:

```text
python -m chuspacalc "Ley de Ohm" --help
```

Verás las tres opciones de esa herramienta: `--voltaje`, `--corriente` y `--resistencia`.

### 2.3 Ver la versión

```text
python -m chuspacalc --version
```

Resultado:

```text
chuspacalc 0.1.0
```

También puedes escribir `-v` en lugar de `--version`.

Para un informe más completo (versiones de ChuspaCalc, Python y PySide6, y el sistema operativo) usa:

```text
python -m chuspacalc version
```

### 2.4 Listar las herramientas

```text
python -m chuspacalc listar
```

Muestra todas las herramientas agrupadas por carrera, con su nombre y una descripción breve. Para ver una sola carrera, añade `--carrera` con su código: `civil`, `electrica`, `geometria`, `matematicas` o `sistemas`.

```text
python -m chuspacalc listar --carrera electrica
```

![Terminal con la salida del comando listar filtrado por la carrera eléctrica](./captura-01-listar.png)

*Captura 1: la salida de `listar --carrera electrica`.*

**Qué ves en pantalla:**

- Una línea en blanco y luego el título **Ingeniería Eléctrica**, subrayado con una línea de guiones.
- Cuatro filas, una por herramienta: `Conversión de unidades eléctricas`, `Divisor de tensión`, `Ley de Ohm` y `Potencia Trifásica`. Cada una lleva su descripción a la derecha.
- Los nombres de la primera columna son los que debes copiar en tus comandos.

El código de carrera no distingue mayúsculas (`ELECTRICA` funciona igual). Si escribes un código que no existe, el programa muestra los disponibles:

```text
No se encontraron herramientas para la carrera 'xyz'.
Carreras disponibles: civil, electrica, geometria, matematicas, sistemas
```

### 2.5 Calcular con una herramienta

Escribe el nombre de la herramienta y, después, sus datos como opciones. Hoy el modo CLI **calcula** con tres herramientas:

| Herramienta | Opciones |
|---|---|
| `Ley de Ohm` | `--voltaje`, `--corriente`, `--resistencia` (indica exactamente dos) |
| `Conversión de bases` | `--numero` y `--base-origen` (obligatorias) |
| `Calculadora científica` | `--expresion` (obligatoria) y `--modo-angular` (`Radianes` o `Grados`) |

Con las demás herramientas, el comando solo muestra su nombre y su descripción. Por ejemplo:

```text
python -m chuspacalc "Divisor de tensión"
```

```text
Divisor de tensión: Calcula el voltaje de salida o las resistencias necesarias en un divisor de tensión.
```

Si escribes una herramienta con cálculo sin ninguna opción, recibes su descripción y un recordatorio:

```text
Ley de Ohm: Calcula voltaje, corriente o resistencia a partir de las otras dos magnitudes.
Usa --help para consultar las opciones de cálculo.
```

> **Nota:** para dar un número que empieza con signo menos, escribe el signo pegado con `=`: `--numero=-FF`.

### 2.6 Salida en formato JSON

Añade `--json` **antes** del nombre de la herramienta para recibir el resultado como un documento JSON, fácil de leer por otros programas:

```text
python -m chuspacalc --json "Ley de Ohm" --voltaje 12 --resistencia 4
```

El documento tiene tres partes: `herramienta` (cuál se usó), `parametros` (los datos que diste) y `resultado`. Los símbolos especiales aparecen codificados; por ejemplo, la letra Ω se muestra como `Ω`. Es normal y los programas que leen JSON la convierten solos.

### 2.7 Errores y códigos de salida

Al terminar, cada comando deja un **código de salida** que indica cómo le fue. Para verlo, escribe `echo $LASTEXITCODE` en PowerShell o `echo $?` en Bash.

| Código | Significa | Ejemplo |
|---|---|---|
| `0` | Todo salió bien. | Un cálculo correcto o `listar`. |
| `1` | Los datos no son válidos para el cálculo. | `Error en Ley de Ohm: La resistencia no puede ser cero` |
| `2` | El comando está mal escrito o faltan opciones. | `Error: faltan opciones de cálculo: --base-origen.` |
| `130` | Cancelaste con `Ctrl+C`. | `Operación cancelada por el usuario.` |

Los mensajes de error aparecen en pantalla y, si rediriges la salida a un archivo, no se mezclan con el resultado.

## 3. Ejemplos completos de principio a fin

### Ejemplo 1: calcular la corriente con la Ley de Ohm

**Datos:** voltaje de `12` V y resistencia de `4` Ω. Se quiere la corriente.

1. Abre la terminal en la carpeta del proyecto y activa el entorno virtual.
2. Escribe el comando, sin la opción `--corriente`, porque es la que se calcula:

   ```text
   python -m chuspacalc "Ley de Ohm" --voltaje 12 --resistencia 4
   ```

3. Pulsa Enter.

**Resultado exacto:**

```text
{'voltaje': 12.0, 'unidad_v': 'V', 'corriente': 3.0, 'unidad_i': 'A', 'resistencia': 4.0, 'unidad_r': 'Ω'}
```

![Terminal con el cálculo de la Ley de Ohm con voltaje 12 y resistencia 4 en formato texto](./captura-02-ley-de-ohm-texto.png)

*Captura 2: cálculo de la Ley de Ohm en formato texto.*

**Qué ves en pantalla:** el comando que escribiste y, debajo, una sola línea entre llaves con las tres magnitudes y su unidad. La corriente es `3.0` A. El valor `12.0` y `4.0` son tus mismos datos.

4. Para obtener lo mismo en JSON, añade `--json` antes del nombre:

   ```text
   python -m chuspacalc --json "Ley de Ohm" --voltaje 12 --resistencia 4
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

![Terminal con la salida JSON de la Ley de Ohm con las partes herramienta, parametros y resultado](./captura-03-json.png)

*Captura 3: la misma operación con `--json`.*

**Qué ves en pantalla:** un bloque con sangría que empieza con `{` y termina con `}`. Dentro están `herramienta`, `parametros` (solo los dos datos que escribiste) y `resultado` (las tres magnitudes con sus unidades).

### Ejemplo 2: convertir un número hexadecimal negativo

**Datos:** el número `-FF`, escrito en base `16`.

1. Escribe el comando. El signo va pegado con `=`:

   ```text
   python -m chuspacalc "Conversión de bases" --numero=-FF --base-origen 16
   ```

2. Pulsa Enter.

**Resultado exacto:**

```text
{'decimal': '-255', 'binario': '-11111111', 'octal': '-377', 'hexadecimal': '-FF'}
```

El número se muestra en las cuatro bases.

### Ejemplo 3: una expresión en la calculadora científica

**Datos:** la expresión `2+3*4`.

```text
python -m chuspacalc "Calculadora científica" --expresion "2+3*4"
```

**Resultado exacto:**

```text
14.0
```

La multiplicación se resuelve antes que la suma. Escribe la expresión entre comillas.

### Ejemplo 4: leer un error de validación

**Datos:** solo el voltaje, sin segundo dato.

1. Escribe:

   ```text
   python -m chuspacalc "Ley de Ohm" --voltaje 12
   ```

2. Consulta el código de salida con `echo $LASTEXITCODE`.

**Resultado exacto:**

```text
Error en Ley de Ohm: Debe proporcionar exactamente dos parámetros
```

El código de salida es `1`.

![Terminal con el mensaje de error de la Ley de Ohm cuando se indica un solo dato](./captura-04-error-validacion.png)

*Captura 4: el error cuando se indica un solo dato.*

**Qué ves en pantalla:** una sola línea que empieza con `Error en`, seguida del nombre de la herramienta y la causa. No aparece ningún resultado.

**Cómo corregirlo:** añade un segundo dato, por ejemplo `--resistencia 4`.

## 4. Errores frecuentes y consejos prácticos

| Problema | Causa | Solución |
|---|---|---|
| `invalid choice: 'Ley'` o un error de argumentos al escribir `Ley de Ohm` | El nombre tiene espacios y no lo escribiste entre comillas. | Escribe `"Ley de Ohm"` entre comillas. |
| `invalid choice: 'noexiste'` seguido de la lista de herramientas (código `2`) | El nombre está mal escrito o le faltan tildes. | Copia el nombre tal como aparece en `listar`. |
| `Error en Ley de Ohm: Debe proporcionar exactamente dos parámetros` | Indicaste uno o los tres datos. | Indica exactamente dos; el que falta es el que se calcula. |
| `Error en Ley de Ohm: La resistencia no puede ser cero` | Dividir entre una resistencia de cero no tiene resultado. | Usa una resistencia distinta de cero. |
| `argument --voltaje: invalid float value: 'abc'` | Escribiste texto donde se espera un número. | Escribe solo números, con punto para los decimales. |
| `Error: faltan opciones de cálculo: --base-origen.` | A `Conversión de bases` le falta una opción obligatoria. | Añade `--base-origen` con la base del número (por ejemplo `16`). |
| El comando solo muestra el nombre y la descripción de la herramienta | Esa herramienta aún no calcula desde la terminal. | Usa la ventana gráfica (Capítulo 02). |
| Aparecen letras raras en lugar de tildes | Tu terminal de Windows no usa UTF-8. | Escribe `$env:PYTHONIOENCODING = "utf-8"` y repite el comando. |
| `python` no se reconoce o falta `chuspacalc` | El entorno virtual no está activo. | Actívalo como se explica en el Capítulo 01. |

**Consejos:**

- Escribe `--help` después del nombre de una herramienta para ver sus opciones exactas.
- Usa `listar` para copiar el nombre exacto en lugar de escribirlo de memoria.
- Usa `--json` cuando otro programa vaya a leer el resultado.

## 5. Navegación del manual

- Índice del manual: [../README.md](../README.md)
- Capítulo anterior: [02 — Interfaz gráfica principal](../02-interfaz-grafica-principal/README.md)
- Capítulo siguiente: [04 — Modo interactivo (REPL)](../04-modo-interactivo-repl/README.md)
