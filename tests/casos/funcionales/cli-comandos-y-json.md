# Plan de pruebas manuales: comandos CLI, flags y salida JSON

## 1. Objetivo y alcance

**Objetivo:** verificar manualmente el comportamiento de la CLI de ChuspaCalc
(`python -m chuspacalc`) en la rama `dev`: ayuda, versión, subcomandos
`version`, `listar` e `interactivo`, ejecución de herramientas, flag global
`--json` y códigos de salida.

**Archivos revisados para basar el plan:** `src/chuspacalc/cli.py`,
`src/chuspacalc/__main__.py` y `src/chuspacalc/core/dispatcher.py`.

**Cubierto:**
- `--help`/`-h`, `--version`/`-v` y ejecución sin argumentos.
- Subcomandos `version` y `listar` (con y sin `--carrera`).
- Ejecución de herramientas por nombre, en texto y con `--json`.
- Subcomando inexistente, argumentos faltantes y argumentos no reconocidos.
- Códigos de salida (0 frente a distinto de 0).

**Fuera de alcance:**
- Interfaz gráfica (GUI) y sus pantallas.
- Cálculos internos de cada herramienta (cubiertos por pruebas unitarias).
- Autocompletado de shell (`argcomplete`) y rendimiento.

**Nota sobre "tipos inválidos":** la CLI actual no tiene argumentos tipados.
`src/chuspacalc/cli.py` no usa `type=` en ningún `add_argument`, el único valor
(`--carrera`) se recibe siempre como texto, y los subcomandos de herramientas no
aceptan parámetros. Por eso un caso de "valor de tipo incorrecto" (por ejemplo
un número donde se espera texto) no es aplicable: cualquier valor llega como
cadena y repetiría CALC-CLI-09. El comportamiento equivalente (argumento
no admitido) se documenta en CALC-CLI-16 y CALC-CLI-23. La validación de tipos
de cada herramienta queda cubierta por sus pruebas unitarias.

**Convención:** el *Resultado esperado* describe el comportamiento observado en
`dev` al planificar. Si el ejecutor detecta una desviación, o si considera que
el comportamiento actual es un defecto, lo reporta como bug (ver sección 4).

## 2. Entorno y precondiciones

- Python 3.10 o superior (`python --version`).
- PySide6 instalado (`pip install -e ".[dev]"`).
- Repositorio en la rama `dev` actualizada; registrar el commit SHA probado
  (`git rev-parse HEAD`).
- Arranque de la CLI: `python -m chuspacalc`.
- Arranque de la GUI: `python -m chuspacalc.app` (solo como referencia; fuera
  del alcance).
- Variables recomendadas: `QT_QPA_PLATFORM=offscreen` y
  `PYTHONIOENCODING=utf-8`.
- Para ver el código de salida en Git Bash: `echo $?` inmediatamente después
  del comando.
- Nota: el flag `--json` es **global** y va **antes** del subcomando.

## 3. Casos de prueba

### CALC-CLI-01
- **Tipo:** Válido
- **Escenario:** Mostrar la ayuda general con `--help`.
- **Datos de entrada:** `python -m chuspacalc --help`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar el comando.
  3. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime `usage: chuspacalc [-h] [--version] [--json]`,
  la descripción "Herramientas de cálculo de ingeniería civil y eléctrica." y la
  lista de subcomandos (`interactivo`, `version`, `listar` y las herramientas).
  Código de salida **0**.

### CALC-CLI-02
- **Tipo:** Válido
- **Escenario:** Mostrar la ayuda con la forma corta `-h`.
- **Datos de entrada:** `python -m chuspacalc -h`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** misma ayuda que CALC-CLI-01. Código de salida **0**.

### CALC-CLI-03
- **Tipo:** Válido
- **Escenario:** Mostrar la versión con `--version`.
- **Datos de entrada:** `python -m chuspacalc --version`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime exactamente `chuspacalc 0.1.0`. Código de
  salida **0**.

### CALC-CLI-04
- **Tipo:** Válido
- **Escenario:** Mostrar la versión con la forma corta `-v`.
- **Datos de entrada:** `python -m chuspacalc -v`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime `chuspacalc 0.1.0`. Código de salida **0**.

### CALC-CLI-05
- **Tipo:** Válido
- **Escenario:** Subcomando `version` con datos de diagnóstico del entorno.
- **Datos de entrada:** `python -m chuspacalc version`
- **Pasos:**
  1. Ejecutar el comando.
  2. Comparar los valores con `python --version` y `pip show PySide6`.
  3. Ejecutar `echo $?`.
- **Resultado esperado:** cuatro líneas: `ChuspaCalc: 0.1.0`, `Python: <versión
  instalada>`, `PySide6: <versión instalada>` y `Plataforma: <sistema>`. Los
  valores coinciden con el entorno. Código de salida **0**.

### CALC-CLI-06
- **Tipo:** Válido
- **Escenario:** Listar todas las herramientas agrupadas por carrera.
- **Datos de entrada:** `python -m chuspacalc listar`
- **Pasos:**
  1. Ejecutar el comando.
  2. Verificar que aparecen las cinco carreras.
  3. Ejecutar `echo $?`.
- **Resultado esperado:** se imprimen los encabezados "Ingeniería Civil",
  "Ingeniería Eléctrica", "Geometría", "Matemáticas" e "Ingeniería de Sistemas e
  Informática", cada uno con sus herramientas (por ejemplo "Ley de Ohm" bajo
  Eléctrica). Código de salida **0**.

### CALC-CLI-07
- **Tipo:** Válido
- **Escenario:** Filtrar el listado por una carrera existente.
- **Datos de entrada:** `python -m chuspacalc listar --carrera civil`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** solo se muestra "Ingeniería Civil" con "Carga Crítica
  de Euler", "Combinación de cargas" y "Diseño Vial". Código de salida **0**.

### CALC-CLI-08
- **Tipo:** Borde
- **Escenario:** Filtrar por carrera en mayúsculas (el filtro no distingue
  mayúsculas).
- **Datos de entrada:** `python -m chuspacalc listar --carrera CIVIL`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** mismo resultado que CALC-CLI-07. Código de salida **0**.

### CALC-CLI-09
- **Tipo:** Inválido
- **Escenario:** Filtrar por una carrera que no existe.
- **Datos de entrada:** `python -m chuspacalc listar --carrera noexiste`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime `No se encontraron herramientas para la
  carrera 'noexiste'.` y `Carreras disponibles: civil, electrica, geometria,
  matematicas, sistemas`. Código de salida **0** (comportamiento actual; un
  entorno estricto podría esperar un código distinto de 0, el ejecutor lo
  reporta como observación o bug según criterio).

### CALC-CLI-10
- **Tipo:** Inválido
- **Escenario:** Opción `--carrera` sin valor (argumento faltante).
- **Datos de entrada:** `python -m chuspacalc listar --carrera`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** `usage: chuspacalc listar [-h] [--carrera CARRERA]` y
  `chuspacalc listar: error: argument --carrera: expected one argument`. Código
  de salida **2**.

### CALC-CLI-11
- **Tipo:** Inválido
- **Escenario:** Subcomando inexistente.
- **Datos de entrada:** `python -m chuspacalc comando_inexistente`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime el uso y `chuspacalc: error: argument
  herramienta: invalid choice: 'comando_inexistente' (choose from ...)`. Código
  de salida **2**.

### CALC-CLI-12
- **Tipo:** Borde
- **Escenario:** Ejecución sin subcomando ni argumentos.
- **Datos de entrada:** `python -m chuspacalc`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime la ayuda general (igual que CALC-CLI-01).
  Código de salida **0**.

### CALC-CLI-13
- **Tipo:** Válido
- **Escenario:** Ejecutar una herramienta por su nombre, en texto y sin opciones
  de cálculo.
- **Datos de entrada:** `python -m chuspacalc "Ley de Ohm"`
- **Pasos:**
  1. Ejecutar el comando (el nombre va entre comillas por los espacios).
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime la descripción de la herramienta, en dos
  líneas:
  ```text
  Ley de Ohm: Calcula voltaje, corriente o resistencia a partir de las otras dos magnitudes.
  Usa --help para consultar las opciones de cálculo.
  ```
  Código de salida **0**. (Comportamiento actual: sin opciones de cálculo la CLI
  solo describe la herramienta; el cálculo se verifica en CALC-CLI-21 y
  CALC-CLI-22.)

### CALC-CLI-14
- **Tipo:** Válido
- **Escenario:** Herramienta sin opciones de cálculo con `--json` (flag global
  antes del subcomando). Verifica la estructura del JSON; el cálculo con
  resultado está en CALC-CLI-21.
- **Datos de entrada:** `python -m chuspacalc --json "Ley de Ohm"`
- **Pasos:**
  1. Ejecutar el comando.
  2. Verificar que la salida es un JSON válido (por ejemplo, validarla con
     `python -m json.tool`).
  3. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime un JSON válido, con indentación de 2
  espacios:
  ```json
  {
    "herramienta": "Ley de Ohm",
    "parametros": {},
    "resultado": null
  }
  ```
  Código de salida **0**. `resultado` es `null` porque no se indicó ninguna
  opción de cálculo.

### CALC-CLI-15
- **Tipo:** Válido
- **Escenario:** Herramienta con nombre con tilde (Conversión de bases), sin
  opciones de cálculo, con y sin `--json`.
- **Datos de entrada:** `python -m chuspacalc "Conversión de bases"` y
  `python -m chuspacalc --json "Conversión de bases"`
- **Pasos:**
  1. Ejecutar el primer comando y `echo $?`.
  2. Ejecutar el segundo comando y `echo $?`.
- **Resultado esperado:** el primero imprime la descripción de la herramienta:
  ```text
  Conversión de bases: Convierte un número entre decimal, binario, octal y hexadecimal.
  Usa --help para consultar las opciones de cálculo.
  ```
  El segundo imprime un JSON válido con `"parametros": {}` y
  `"resultado": null`, y la tilde del nombre sale escapada:
  `"herramienta": "Conversi\u00f3n de bases"`. Ambos con código de salida
  **0**. El escape de caracteres no ASCII es el comportamiento actual de
  `json.dumps`; el ejecutor lo anota como observación.

### CALC-CLI-16
- **Tipo:** Inválido
- **Escenario:** Pasar a Ley de Ohm una sola magnitud. La CLI sí declara las
  opciones `--voltaje`, `--corriente` y `--resistencia`; la herramienta exige
  exactamente dos.
- **Datos de entrada:** `python -m chuspacalc "Ley de Ohm" --voltaje 10`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se escribe en stderr `Error en Ley de Ohm: Debe
  proporcionar exactamente dos parámetros`, sin `Traceback`. Código de salida
  **1**. (Los argumentos no reconocidos, con código 2, se verifican en CALC-CLI-19.)

### CALC-CLI-17
- **Tipo:** Inválido
- **Escenario:** Nombre de herramienta que no existe.
- **Datos de entrada:** `python -m chuspacalc "Herramienta Falsa"`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** `chuspacalc: error: argument herramienta: invalid
  choice: 'Herramienta Falsa' (choose from ...)`. Código de salida **2**.

### CALC-CLI-18
- **Tipo:** Borde
- **Escenario:** Flag `--json` aplicado a un subcomando que no produce JSON
  (`version`).
- **Datos de entrada:** `python -m chuspacalc --json version`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** salida en texto plano idéntica a CALC-CLI-05 (el flag
  se acepta pero no cambia el formato). Código de salida **0**.

### CALC-CLI-19
- **Tipo:** Inválido
- **Escenario:** `--json` colocado después del subcomando.
- **Datos de entrada:** `python -m chuspacalc listar --json`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** `chuspacalc: error: unrecognized arguments: --json`.
  Código de salida **2**.

### CALC-CLI-20
- **Tipo:** Borde
- **Escenario:** Modo interactivo (`interactivo`) sin entrada.
- **Datos de entrada:** `python -m chuspacalc interactivo < /dev/null`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado (comportamiento actual en `dev`):** falla con `Traceback`
  y `ModuleNotFoundError: No module named 'chuspacalc.registry'`. Código de
  salida **1**. Es un defecto probable: el ejecutor debe confirmarlo y abrir un
  bug si persiste.

### CALC-CLI-21
- **Tipo:** Válido
- **Escenario:** Salida `--json` válida de un cálculo real. En `dev` la CLI
  calcula desde la línea de comandos en Ley de Ohm, Calculadora científica y
  Conversión de bases (ver `_CALCULOS_CLI` en `src/chuspacalc/cli.py`), por lo
  que no hace falta un módulo simulado.
- **Datos de entrada:**
  `python -m chuspacalc --json "Conversión de bases" --numero FF --base-origen 16`
- **Pasos:**
  1. Ejecutar el comando.
  2. Copiar la salida y validarla con un parser JSON (por ejemplo
     `python -m json.tool`).
  3. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime un JSON válido, con indentación de 2
  espacios, con esta estructura exacta:
  ```json
  {
    "herramienta": "Conversi\u00f3n de bases",
    "parametros": {
      "numero": "FF",
      "base_origen": 16
    },
    "resultado": {
      "decimal": "255",
      "binario": "11111111",
      "octal": "377",
      "hexadecimal": "FF"
    }
  }
  ```
  Las claves de primer nivel son `herramienta`, `parametros` y `resultado`;
  `parametros` solo incluye las opciones indicadas, sin `herramienta` ni `json`.
  La tilde del nombre sale escapada (`\u00f3`), igual que en CALC-CLI-15.
  Código de salida **0**.

### CALC-CLI-22
- **Tipo:** Borde
- **Escenario:** Mismo cálculo de CALC-CLI-21 pero sin `--json`.
- **Datos de entrada:**
  `python -m chuspacalc "Conversión de bases" --numero FF --base-origen 16`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime el diccionario de Python tal cual,
  `{'decimal': '255', 'binario': '11111111', 'octal': '377', 'hexadecimal': 'FF'}`,
  sin la estructura `herramienta`/`parametros`/`resultado` (no es JSON válido
  por las comillas simples). Código de salida **0**.

### CALC-CLI-23
- **Tipo:** Inválido
- **Escenario:** Documentar que la CLI no valida tipos: un valor numérico para
  `--carrera` se trata como texto, igual que cualquier otro valor inexistente.
- **Datos de entrada:** `python -m chuspacalc listar --carrera 123`
- **Pasos:**
  1. Ejecutar el comando.
  2. Comparar la salida con CALC-CLI-09.
  3. Ejecutar `echo $?`.
- **Resultado esperado:** `No se encontraron herramientas para la carrera
  '123'.` seguido de `Carreras disponibles: civil, electrica, geometria,
  matematicas, sistemas`. Código de salida **0**. No se produce ningún error de
  tipo porque la CLI no tiene argumentos tipados (no hay `type=` en `cli.py`);
  este caso solo documenta ese comportamiento y no sustituye a CALC-CLI-09.

## 4. Plantilla de registro de resultados

Copiar esta tabla en `tests/reportes/ejecucion-cli-comandos-y-json.md`:

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|----|----------------|-------------------------------|-----------|---------|
| CALC-CLI-01 | | | | |
| CALC-CLI-02 | | | | |
| CALC-CLI-03 | | | | |
| CALC-CLI-04 | | | | |
| CALC-CLI-05 | | | | |
| CALC-CLI-06 | | | | |
| CALC-CLI-07 | | | | |
| CALC-CLI-08 | | | | |
| CALC-CLI-09 | | | | |
| CALC-CLI-10 | | | | |
| CALC-CLI-11 | | | | |
| CALC-CLI-12 | | | | |
| CALC-CLI-13 | | | | |
| CALC-CLI-14 | | | | |
| CALC-CLI-15 | | | | |
| CALC-CLI-16 | | | | |
| CALC-CLI-17 | | | | |
| CALC-CLI-18 | | | | |
| CALC-CLI-19 | | | | |
| CALC-CLI-20 | | | | |
| CALC-CLI-21 | | | | |
| CALC-CLI-22 | | | | |
| CALC-CLI-23 | | | | |
