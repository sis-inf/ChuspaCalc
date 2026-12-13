# Plan de pruebas manuales: modo interactivo (REPL) de la CLI

## Objetivo y alcance

Verificar a mano el comportamiento de la sesión paso a paso que se inicia con `python -m chuspacalc interactivo`: menú, selección de herramientas, ingreso de parámetros, reintentos, errores, salida y cancelación.

Código cubierto (comportamiento vigente en `dev`):

- `src/chuspacalc/cli_interactivo.py`: bucle del REPL, menú, validación de entradas y resultado.
- `src/chuspacalc/cli.py`: subcomando `interactivo` y manejo de `Ctrl+C` (mensaje `Operación cancelada por el usuario.` y código de salida 130).

Cómo funciona hoy el REPL, y por eso cómo se planifican los casos:

- El menú es **una lista única y numerada** con todas las herramientas registradas; no hay selección por carrera. La agrupación por carrera está en `python -m chuspacalc listar`, que se usa como referencia.
- Solo las herramientas con método `ejecutar` piden parámetros. Hoy es **Figuras Compuestas** (parámetro `figuras`, en JSON). Las demás responden que están disponibles en la interfaz gráfica y vuelven al menú.
- Los números del menú pueden cambiar cuando se agregan herramientas: usar siempre el número que muestre el menú junto al nombre.

Queda fuera de alcance: la exactitud de las fórmulas de cada herramienta, la GUI, los subcomandos de herramientas (`python -m chuspacalc "Ley de Ohm" ...`), el rendimiento y las pruebas automatizadas.

**Nota de comportamiento observado en `dev`:** al terminar la entrada con fin de archivo (`Ctrl+D`, o `Ctrl+Z` y Enter en Windows) el REPL termina con un `EOFError` y un traceback (código 1). El caso `CALC-REPL-14` verifica una salida sin traceback; si ocurre el traceback, registrar **Falla**, guardar la salida real y no sustituirla por un resultado supuesto.

## Entorno y condiciones previas

- Rama `dev` actualizada, con este plan ya fusionado.
- Python 3.10 o superior y PySide6 instalado.
- Terminal integrada de VS Code abierta en la raíz del repositorio. Si se usa Git Bash en Windows y las líneas de entrada no se muestran, anteponer `winpty` al comando.
- Arranque GUI (no se usa en esta suite): `python -m chuspacalc.app`.
- Comando CLI: `python -m chuspacalc`. Comando del REPL: `python -m chuspacalc interactivo`.

Preparación con un entorno virtual activado:

```bash
python -m pip install -e .
git rev-parse HEAD
python --version
python -m chuspacalc listar
```

El resultado de `listar` sirve para comparar en `CALC-REPL-02`.

### Datos de apoyo

Valores que se escriben en el REPL cuando el caso los pide. `<FC>` es el número que el menú asigna a **Figuras Compuestas** (hoy 9) y `<SG>` el de **Ley de Ohm** (hoy 6).

| Nombre | Valor para el parámetro `figuras` | Resultado esperado |
|---|---|---|
| `J1` | `[{"tipo":"rectangulo","parametros":{"base":5,"altura":3}}]` | `15` |
| `J2` | `[{"tipo":"rectangulo","parametros":{"base":10,"altura":2},"operacion":"restar"}]` | `-20` |
| `J3` | `[{"tipo":"circulo","parametros":{"radio":1}}]` | `3.1416` |
| `J4` | `[{"tipo":"hexagono","parametros":{}}]` | `❌ Figura de área no soportada: hexagono` |
| `J5` | `{"a":1}` | `❌ Figura 0: el descriptor debe ser un mapeo` |
| `J6` | `5` | una línea que empieza por `❌` |
| `J7` | `[{"tipo":"rectangulo","parametros":{"base":1,"altura":1},"operacion":"x"}]` | `❌ Operación no válida: x` |

Evidencia de cada caso: copiar el texto de la terminal a `CALC-REPL-XX.txt` (o una captura `CALC-REPL-XX.png`) e incluir el código de salida cuando el caso lo pida. Para consultar el código de salida: `echo $?` (bash), `echo $LASTEXITCODE` (PowerShell) o `echo %ERRORLEVEL%` (cmd).

## Casos de prueba

### CALC-REPL-01 — Inicio del REPL y salida con `0`

- **Tipo:** Válido
- **Escenario:** Iniciar el modo interactivo y salir de inmediato.
- **Datos de entrada concretos:** comando `python -m chuspacalc interactivo`; entrada `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Observar el encabezado y el menú.
  3. Escribir `0` y pulsar Enter.
  4. Consultar el código de salida.
- **Resultado esperado verificable:** aparece `=== ChuspaCalc MODO INTERACTIVO ===`, una lista numerada de herramientas que termina con `0. Salir` y el prompt `Selecciona una herramienta:`. Al escribir `0` se imprime `Saliendo...`, el programa termina sin traceback y el código de salida es `0`.

### CALC-REPL-02 — Menú con todas las herramientas, sin agrupar por carrera

- **Tipo:** Válido
- **Escenario:** Comprobar que el menú ofrece las herramientas de todas las carreras en una lista única y compararlo con `listar`.
- **Datos de entrada concretos:** comandos `python -m chuspacalc listar` y `python -m chuspacalc interactivo`; entrada `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc listar` y contar las herramientas de las 5 carreras.
  2. Ejecutar `python -m chuspacalc interactivo` y revisar el menú.
  3. Escribir `0` para salir.
- **Resultado esperado verificable:** el menú muestra la misma cantidad de herramientas que `listar` (hoy 21), numeradas desde `1` sin saltos, incluyendo al menos una de cada carrera (por ejemplo Carga Crítica de Euler, Ley de Ohm, Cálculo de áreas, Calculadora científica y Complemento a 2). No aparecen encabezados de carrera ni submenús.

### CALC-REPL-03 — Cálculo válido con Figuras Compuestas

- **Tipo:** Válido
- **Escenario:** Seleccionar la herramienta con cálculo disponible, ingresar un parámetro válido y ver el resultado.
- **Datos de entrada concretos:** `<FC>`, luego `J1`, luego `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir `<FC>` (el número de Figuras Compuestas) y pulsar Enter.
  3. Escribir `J1` cuando aparezca `Ingrese figuras (JSON):`.
  4. Observar el resultado y el menú.
  5. Escribir `0`.
- **Resultado esperado verificable:** se imprime `--- Figuras Compuestas ---`, el prompt `Ingrese figuras (JSON):`, la sección `=== RESULTADO ===` con el valor `15` y el menú vuelve a mostrarse. Al escribir `0` se imprime `Saliendo...`.

### CALC-REPL-04 — Herramienta disponible solo en la GUI

- **Tipo:** Válido
- **Escenario:** Seleccionar una herramienta que no ofrece cálculo desde el REPL.
- **Datos de entrada concretos:** `<SG>` (Ley de Ohm), luego `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir `<SG>` y pulsar Enter.
  3. Observar el mensaje y el menú.
  4. Escribir `0`.
- **Resultado esperado verificable:** se imprime `'Ley de Ohm' está disponible en la interfaz gráfica.`, no se pide ningún parámetro, el menú reaparece y la sesión sigue activa. Al escribir `0` termina con `Saliendo...`.

### CALC-REPL-05 — Varios cálculos encadenados en una sesión

- **Tipo:** Válido
- **Escenario:** Ejecutar dos cálculos seguidos sin reiniciar el REPL.
- **Datos de entrada concretos:** `<FC>`, `J1`, `<FC>`, `J2`, `<FC>`, `J3`, `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir, en este orden y pulsando Enter tras cada uno: `<FC>`, `J1`, `<FC>`, `J2`, `<FC>`, `J3`.
  3. Escribir `0`.
- **Resultado esperado verificable:** se muestran tres bloques `=== RESULTADO ===` con `15`, `-20` y `3.1416`, en ese orden; el menú reaparece después de cada resultado y la sesión termina con `Saliendo...`.

### CALC-REPL-06 — Reintento tras un parámetro que no es JSON

- **Tipo:** Inválido
- **Escenario:** Escribir texto que no es JSON en el parámetro y recuperarse sin salir de la herramienta.
- **Datos de entrada concretos:** `<FC>`, `abc`, `J1`, `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir `<FC>` y pulsar Enter.
  3. Escribir `abc` cuando se pida `figuras`.
  4. Escribir `J1` en el nuevo prompt.
  5. Escribir `0`.
- **Resultado esperado verificable:** tras `abc` aparece `❌ Debe ser JSON válido` y se vuelve a pedir `Ingrese figuras (JSON):` sin regresar al menú; con `J1` se muestra el resultado `15`. No hay traceback.

### CALC-REPL-07 — Parámetro vacío o solo espacios

- **Tipo:** Borde
- **Escenario:** Pulsar Enter sin escribir nada, y escribir solo espacios, cuando se pide un parámetro.
- **Datos de entrada concretos:** `<FC>`, (Enter vacío), `   ` (tres espacios), `J1`, `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir `<FC>` y pulsar Enter.
  3. Pulsar Enter sin escribir nada.
  4. Escribir tres espacios y pulsar Enter.
  5. Escribir `J1` y pulsar Enter.
  6. Escribir `0`.
- **Resultado esperado verificable:** cada una de las dos entradas vacías produce `❌ Debe ser JSON válido` y vuelve a pedir `Ingrese figuras (JSON):` (3 prompts en total); con `J1` se muestra `15`.

### CALC-REPL-08 — Opción de menú vacía o no numérica

- **Tipo:** Inválido
- **Escenario:** Escribir en el menú entradas que no son un entero.
- **Datos de entrada concretos:** (Enter vacío), `abc`, `1.5`, `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Pulsar Enter sin escribir nada.
  3. Escribir `abc` y pulsar Enter.
  4. Escribir `1.5` y pulsar Enter.
  5. Escribir `0`.
- **Resultado esperado verificable:** cada una de las tres entradas produce `❌ Debes ingresar un número` y el menú vuelve a mostrarse completo; la sesión continúa. Con `0` termina con `Saliendo...` y sin traceback.

### CALC-REPL-09 — Opción de menú fuera de rango

- **Tipo:** Inválido
- **Escenario:** Escribir números que no corresponden a ninguna herramienta.
- **Datos de entrada concretos:** `22` (un número mayor que la cantidad de herramientas del menú; hoy hay 21), `-1`, `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir un número mayor que el último del menú (hoy `22`) y pulsar Enter.
  3. Escribir `-1` y pulsar Enter.
  4. Escribir `0`.
- **Resultado esperado verificable:** ambas entradas producen `❌ Opción inválida` y el menú reaparece; con `0` termina con `Saliendo...`.

### CALC-REPL-10 — Errores de cálculo informados sin cerrar la sesión

- **Tipo:** Inválido
- **Escenario:** Ingresar JSON válido pero con datos que la herramienta rechaza.
- **Datos de entrada concretos:** `<FC>` y `J4`; `<FC>` y `J5`; `<FC>` y `J6`; `<FC>` y `J7`; luego `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir `<FC>` y, cuando se pida `figuras`, `J4`.
  3. Repetir el paso 2 con `J5`, después con `J6` y después con `J7`.
  4. Escribir `0`.
- **Resultado esperado verificable:** cada payload produce una línea que empieza por `❌` (los mensajes de `J4`, `J5` y `J7` están en la tabla de **Datos de apoyo**; `J6` muestra un mensaje del lenguaje, hoy `'int' object is not iterable`), no aparece `=== RESULTADO ===`, el menú reaparece después de cada error y no hay traceback. Registrar en **Resultado real** el texto exacto de cada mensaje.

### CALC-REPL-11 — Salida con espacios alrededor del cero

- **Tipo:** Borde
- **Escenario:** Salir escribiendo el cero con espacios.
- **Datos de entrada concretos:** ` 0 ` (cero con un espacio antes y otro después).
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir un espacio, el `0` y otro espacio, y pulsar Enter.
  3. Consultar el código de salida.
- **Resultado esperado verificable:** se imprime `Saliendo...`, el programa termina sin traceback y el código de salida es `0`.

### CALC-REPL-12 — `Ctrl+C` en el menú

- **Tipo:** Borde
- **Escenario:** Cancelar el REPL con `Ctrl+C` mientras espera una opción.
- **Datos de entrada concretos:** tecla `Ctrl+C` en el prompt `Selecciona una herramienta:`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Con el prompt `Selecciona una herramienta:` visible, pulsar `Ctrl+C`.
  3. Consultar el código de salida.
- **Resultado esperado verificable:** se imprime `Operación cancelada por el usuario.`, el programa termina sin traceback y el código de salida es `130`.

### CALC-REPL-13 — `Ctrl+C` al pedir un parámetro

- **Tipo:** Borde
- **Escenario:** Cancelar con `Ctrl+C` en medio del ingreso de un parámetro.
- **Datos de entrada concretos:** `<FC>`; tecla `Ctrl+C` en el prompt `Ingrese figuras (JSON):`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Escribir `<FC>` y pulsar Enter.
  3. Con el prompt `Ingrese figuras (JSON):` visible, pulsar `Ctrl+C`.
  4. Consultar el código de salida.
- **Resultado esperado verificable:** se imprime `Operación cancelada por el usuario.`, no se muestra resultado ni traceback y el código de salida es `130`.

### CALC-REPL-14 — Fin de entrada (`Ctrl+D` o `Ctrl+Z`)

- **Tipo:** Borde
- **Escenario:** Cerrar la entrada estándar mientras el REPL espera una opción.
- **Datos de entrada concretos:** `Ctrl+D` (Linux, macOS o Git Bash con `winpty`) o `Ctrl+Z` y Enter (PowerShell o cmd) en el prompt `Selecciona una herramienta:`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Con el prompt `Selecciona una herramienta:` visible, enviar el fin de entrada indicado.
  3. Consultar el código de salida.
- **Resultado esperado verificable:** el programa termina sin mostrar un traceback de Python. Ver la **nota de comportamiento observado** del alcance: si aparece `EOFError`, registrar **Falla**, guardar la salida y el código de salida, y abrir un bug si se confirma.

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-REPL-01 |  |  |  |  |
| CALC-REPL-02 |  |  |  |  |
| CALC-REPL-03 |  |  |  |  |
| CALC-REPL-04 |  |  |  |  |
| CALC-REPL-05 |  |  |  |  |
| CALC-REPL-06 |  |  |  |  |
| CALC-REPL-07 |  |  |  |  |
| CALC-REPL-08 |  |  |  |  |
| CALC-REPL-09 |  |  |  |  |
| CALC-REPL-10 |  |  |  |  |
| CALC-REPL-11 |  |  |  |  |
| CALC-REPL-12 |  |  |  |  |
| CALC-REPL-13 |  |  |  |  |
| CALC-REPL-14 |  |  |  |  |
