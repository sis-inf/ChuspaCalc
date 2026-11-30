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
- **Escenario:** Ejecutar una herramienta por su nombre, en texto.
- **Datos de entrada:** `python -m chuspacalc "Ley de Ohm"`
- **Pasos:**
  1. Ejecutar el comando (el nombre va entre comillas por los espacios).
  2. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime `La herramienta 'Ley de Ohm' aún está en
  construcción y no está disponible.` Código de salida **0**. (Comportamiento
  actual: el módulo `chuspacalc.modulos.Ley de Ohm` no existe. Si el ejecutor
  espera un cálculo real, lo reporta como bug.)

### CALC-CLI-14
- **Tipo:** Válido
- **Escenario:** Ejecutar una herramienta con `--json` (flag global antes del
  subcomando).
- **Datos de entrada:** `python -m chuspacalc --json "Ley de Ohm"`
- **Pasos:**
  1. Ejecutar el comando.
  2. Verificar si la salida es un JSON válido.
  3. Ejecutar `echo $?`.
- **Resultado esperado:** se imprime el mismo mensaje de "aún está en
  construcción" (texto plano, no JSON). Código de salida **0**. (Comportamiento
  actual; el JSON solo se genera si el módulo de la herramienta existe.)

### CALC-CLI-15
- **Tipo:** Válido
- **Escenario:** Ejecutar otra herramienta (Conversión de bases) con y sin
  `--json`.
- **Datos de entrada:** `python -m chuspacalc "Conversión de bases"` y
  `python -m chuspacalc --json "Conversión de bases"`
- **Pasos:**
  1. Ejecutar el primer comando y `echo $?`.
  2. Ejecutar el segundo comando y `echo $?`.
- **Resultado esperado:** ambos imprimen `La herramienta 'Conversión de bases'
  aún está en construcción y no está disponible.` Código de salida **0**.

### CALC-CLI-16
- **Tipo:** Inválido
- **Escenario:** Pasar argumentos a una herramienta (la CLI no los declara).
- **Datos de entrada:** `python -m chuspacalc "Ley de Ohm" --voltaje 10`
- **Pasos:**
  1. Ejecutar el comando.
  2. Ejecutar `echo $?`.
- **Resultado esperado:** `chuspacalc: error: unrecognized arguments: --voltaje
  10`. Código de salida **2**.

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
