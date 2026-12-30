# Checklist ejecutable de pruebas manuales de CLI y API local

## Objetivo y alcance

Verificar los modos no gráficos disponibles en la rama `dev` de ChuspaCalc:

- CLI directo mediante `python -m chuspacalc`, implementado en `src/chuspacalc/cli.py` y `src/chuspacalc/__main__.py`.
- Ayuda general y ayuda de una herramienta.
- Subcomandos de versión y listado de herramientas, incluyendo el filtro por carrera.
- Opción `--json` del CLI y parseabilidad de la respuesta JSON de la API local.
- Códigos de salida ante argumentos inválidos.
- Flujo interactivo REPL de `src/chuspacalc/cli_interactivo.py`.
- Servidor HTTP local en `src/chuspacalc/api/servidor_local.py`: solicitudes `POST`, respuestas `200`, `400` y `404`.

La API se prueba solo en `localhost` y con datos de prueba. El servidor HTTP actual devuelve `resultado: null`; este checklist valida el contrato y la respuesta implementados, no el cálculo de la herramienta.

Fuera de alcance:

- Interfaz gráfica, salvo confirmar el comando de inicio exigido por el entorno.
- Pruebas de carga, concurrencia o rendimiento.
- Exponer el servidor a una red pública o a direcciones distintas de `localhost`.
- Verificar cálculos internos de todas las herramientas.
- Persistencia, autenticación o seguridad de una API externa; el servidor local no implementa esas funciones.

## Entorno y precondiciones

- Rama de trabajo y versión que se prueba: `dev`.
- Python 3.10 o superior.
- PySide6 instalado, requisito comprobado por el CLI.
- Dependencias del proyecto instaladas desde la raíz del repositorio.
- PowerShell en Windows o una terminal equivalente en Linux/macOS.
- Para los casos HTTP, puerto `8000` libre y dos terminales abiertas en VS Code.
- El servidor debe escucharse solo en `localhost`. No cambiar el host a una interfaz pública.
- Registrar sistema operativo, versiones de Python y PySide6 y el resultado de `git rev-parse HEAD`.

Comandos de preparación y diagnóstico:

```powershell
git switch dev
git pull origin dev
python --version
python -m pip install -e ".[dev]"
python -m chuspacalc.app
python -m chuspacalc
python -m chuspacalc --version
git rev-parse HEAD
```

`python -m chuspacalc.app` inicia la GUI como comprobación del entorno; las pruebas funcionales de este checklist se centran en CLI, REPL y API local.

Para el servidor HTTP, en una terminal de VS Code:

```powershell
python -m chuspacalc.api.servidor_local
```

El servidor predeterminado debe anunciar `http://localhost:8000`. Déjalo ejecutándose mientras realizas los casos HTTP. Para detenerlo, pulsa `Ctrl+C` en esa terminal.

## Casos de prueba

### CALC-CHK-CLI-01

- **Tipo:** Válido
- **Escenario:** Mostrar la ayuda general del CLI.
- **Datos de entrada concretos:** `python -m chuspacalc --help`
- **Pasos de ejecución numerados:**
  1. Abrir una terminal en la raíz del repositorio.
  2. Ejecutar `python -m chuspacalc --help`.
  3. Revisar la salida y el código de retorno.
- **Resultado esperado verificable:** El comando termina con código `0` y muestra uso, descripción, opciones y subcomandos como `interactivo`, `version` y `listar`.

### CALC-CHK-CLI-02

- **Tipo:** Válido
- **Escenario:** Mostrar la ayuda de una herramienta disponible.
- **Datos de entrada concretos:** `python -m chuspacalc "Calculadora científica" --help`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando desde la raíz del repositorio.
  2. Revisar el texto de ayuda y el código de retorno.
- **Resultado esperado verificable:** El CLI muestra la ayuda correspondiente al subcomando `Calculadora científica` y termina con código `0`. Si el nombre no figura entre las herramientas disponibles en el `dev` probado, registrar la salida y el SHA; no sustituirlo por un nombre supuesto.

### CALC-CHK-CLI-03

- **Tipo:** Válido
- **Escenario:** Consultar la versión del proyecto y del entorno.
- **Datos de entrada concretos:** `python -m chuspacalc version`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando.
  2. Revisar las líneas de versión de ChuspaCalc, Python, PySide6 y plataforma.
  3. Registrar el código de retorno.
- **Resultado esperado verificable:** Se muestran las cuatro líneas de diagnóstico con valores no vacíos y el comando termina con código `0`.

### CALC-CHK-CLI-04

- **Tipo:** Válido
- **Escenario:** Listar herramientas agrupadas por carrera.
- **Datos de entrada concretos:** `python -m chuspacalc listar`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando.
  2. Revisar los encabezados de carrera y las herramientas listadas.
- **Resultado esperado verificable:** La salida agrupa herramientas bajo carreras y muestra sus nombres y descripciones. El comando termina con código `0`.

### CALC-CHK-CLI-05

- **Tipo:** Válido
- **Escenario:** Filtrar el listado por una carrera existente.
- **Datos de entrada concretos:** `python -m chuspacalc listar --carrera sistemas`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando.
  2. Revisar el encabezado y las herramientas mostradas.
  3. Comprobar que no aparecen encabezados de otras carreras.
- **Resultado esperado verificable:** Se muestran las herramientas de `sistemas`, con el encabezado correspondiente, y no se listan herramientas de otras carreras.

### CALC-CHK-CLI-06

- **Tipo:** Borde
- **Escenario:** Filtrar el listado por un código de carrera inexistente.
- **Datos de entrada concretos:** `python -m chuspacalc listar --carrera carrera-inexistente`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando.
  2. Revisar el mensaje y los códigos de carrera disponibles.
  3. Registrar el código de retorno.
- **Resultado esperado verificable:** La salida informa que no se encontraron herramientas para `carrera-inexistente` y enumera códigos disponibles. Registrar el código de retorno observado.

### CALC-CHK-CLI-07

- **Tipo:** Válido
- **Escenario:** Solicitar salida JSON del CLI para una herramienta.
- **Datos de entrada concretos:** `python -m chuspacalc --json "Calculadora científica"`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando desde la raíz del repositorio.
  2. Guardar la salida estándar completa.
  3. Intentar interpretarla como JSON, por ejemplo con `python -c "import json,sys; json.load(sys.stdin)"`, enviando a ese proceso la salida del comando.
  4. Registrar el código de retorno y cualquier salida de error.
- **Resultado esperado verificable:** Si el subcomando ejecuta la herramienta, la salida estándar es un único JSON válido con las claves `herramienta`, `parametros` y `resultado`. Si el CLI responde que la herramienta no está disponible o produce texto no JSON, registrar el caso como falla del requisito JSON y adjuntar la salida real; no marcarlo como pasa.

### CALC-CHK-CLI-08

- **Tipo:** Inválido
- **Escenario:** Código de retorno ante subcomando desconocido.
- **Datos de entrada concretos:** `python -m chuspacalc herramienta-inexistente`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando.
  2. Revisar el mensaje de argumentos inválidos.
  3. Consultar el código de salida inmediatamente después del comando.
- **Resultado esperado verificable:** `argparse` informa que el subcomando no es válido y termina con código `2`. En PowerShell, consultar el código con `$LASTEXITCODE`.

### CALC-CHK-CLI-09

- **Tipo:** Válido
- **Escenario:** Salida normal del modo interactivo.
- **Datos de entrada concretos:** `echo 0 | python -m chuspacalc interactivo`
- **Pasos de ejecución numerados:**
  1. Ejecutar `"0" | python -m chuspacalc interactivo` en PowerShell.
  2. Revisar si aparece el menú interactivo.
  3. Comprobar el mensaje de salida y el código de retorno.
- **Resultado esperado verificable:** El REPL muestra su menú, reconoce `0`, imprime `Saliendo...` y termina sin error. Si ocurre un error de importación antes de mostrar el menú, guardar la salida y registrar el caso como falla.

### CALC-CHK-CLI-10

- **Tipo:** Inválido
- **Escenario:** Selección fuera del rango en el modo interactivo.
- **Datos de entrada concretos:** `@("999", "0") | python -m chuspacalc interactivo`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando en PowerShell.
  2. Revisar la respuesta a `999`.
  3. Revisar que el REPL vuelva a mostrar el menú.
  4. Revisar que `0` permita salir.
- **Resultado esperado verificable:** Para un REPL que inicia correctamente, `999` produce `❌ Opción inválida`, el menú vuelve a mostrarse y `0` finaliza el bucle. Registrar como falla cualquier excepción o terminación inesperada.

### CALC-CHK-CLI-11

- **Tipo:** Válido
- **Escenario:** Respuesta HTTP válida con JSON parseable.
- **Datos de entrada concretos:** Servidor en `localhost:8000`; `POST /calcular/demo`; cuerpo JSON `{"a":2,"b":3}`.
- **Pasos de ejecución numerados:**
  1. Iniciar el servidor local en la primera terminal con `python -m chuspacalc.api.servidor_local`.
  2. En la segunda terminal, ejecutar `curl.exe -i -X POST http://localhost:8000/calcular/demo -H "Content-Type: application/json" --data-binary '{"a":2,"b":3}'`.
  3. Confirmar que el estado HTTP sea `200`.
  4. Copiar el cuerpo de respuesta y parsearlo, por ejemplo, con `ConvertFrom-Json`.
- **Resultado esperado verificable:** La respuesta tiene estado `200`, `Content-Type: application/json` y JSON válido con `herramienta: "demo"`, `parametros: {"a":2,"b":3}` y `resultado: null`.

### CALC-CHK-CLI-12

- **Tipo:** Inválido
- **Escenario:** Rechazo de cuerpo que no es JSON válido.
- **Datos de entrada concretos:** `POST /calcular/demo`; cuerpo `{invalid`.
- **Pasos de ejecución numerados:**
  1. Mantener el servidor local ejecutándose.
  2. Ejecutar `curl.exe -i -X POST http://localhost:8000/calcular/demo -H "Content-Type: application/json" --data-binary '{invalid'`.
  3. Revisar el código de estado HTTP.
- **Resultado esperado verificable:** El servidor responde `400 Bad Request` y no devuelve una respuesta de cálculo como si el cuerpo fuera JSON válido.

### CALC-CHK-CLI-13

- **Tipo:** Inválido
- **Escenario:** Ruta POST fuera del prefijo de cálculo.
- **Datos de entrada concretos:** `POST /ruta-inexistente`; cuerpo JSON `{}`.
- **Pasos de ejecución numerados:**
  1. Mantener el servidor local ejecutándose.
  2. Ejecutar `curl.exe -i -X POST http://localhost:8000/ruta-inexistente -H "Content-Type: application/json" --data-binary '{}'`.
  3. Revisar el código de estado HTTP.
- **Resultado esperado verificable:** El servidor responde `404 Not Found`.

### CALC-CHK-CLI-14

- **Tipo:** Borde
- **Escenario:** Confirmar que el servidor HTTP no está activo antes de iniciarlo explícitamente.
- **Datos de entrada concretos:** Puerto local `8000`; solicitud `GET http://localhost:8000/`.
- **Pasos de ejecución numerados:**
  1. Detener cualquier instancia previa del servidor local.
  2. Ejecutar `curl.exe --max-time 3 -i http://localhost:8000/`.
  3. Registrar la respuesta o el error de conexión.
  4. Iniciar el servidor explícitamente para los casos HTTP siguientes.
- **Resultado esperado verificable:** Antes del inicio explícito, no hay una respuesta HTTP de ChuspaCalc en ese puerto. Después del inicio, los casos `CALC-CHK-CLI-11` a `CALC-CHK-CLI-13` pueden ejecutarse contra `localhost`.

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-CHK-CLI-01 | | | | |
| CALC-CHK-CLI-02 | | | | |
| CALC-CHK-CLI-03 | | | | |
| CALC-CHK-CLI-04 | | | | |
| CALC-CHK-CLI-05 | | | | |
| CALC-CHK-CLI-06 | | | | |
| CALC-CHK-CLI-07 | | | | |
| CALC-CHK-CLI-08 | | | | |
| CALC-CHK-CLI-09 | | | | |
| CALC-CHK-CLI-10 | | | | |
| CALC-CHK-CLI-11 | | | | |
| CALC-CHK-CLI-12 | | | | |
| CALC-CHK-CLI-13 | | | | |
| CALC-CHK-CLI-14 | | | | |