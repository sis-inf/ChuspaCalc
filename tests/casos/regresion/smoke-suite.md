# Suite manual de smoke test — ChuspaCalc

## Objetivo y alcance

Verificar rápidamente, en aproximadamente 10–15 minutos, la instalación editable, el arranque de la GUI, la apertura de una herramienta de cada carrera, el listado de herramientas por CLI, la respuesta de cálculo del CLI en texto y JSON, y la exportación básica desde la GUI.

La GUI descubre herramientas mediante el registry y las muestra en los menús **Carrera** y **Herramientas**. Se cubren estas herramientas registradas:

- Ingeniería Civil: **Carga Crítica de Euler**.
- Ingeniería Eléctrica: **Ley de Ohm**.
- Geometría: **Cálculo de áreas**.
- Matemáticas: **Conversión de unidades**.
- Ingeniería de Sistemas e Informática: **Complemento a 2**.

Quedan fuera de alcance la exactitud exhaustiva de fórmulas, pruebas de rendimiento, accesibilidad, compatibilidad con todas las versiones de Windows/Linux/macOS, cálculos de todas las herramientas y pruebas automatizadas.

**Criterio de bloqueo inmediato:** si la instalación falla o `python -m chuspacalc.app` no abre la ventana principal, registrar el caso como **Falla**, guardar la evidencia y detener la suite. No continuar con casos que dependan de una aplicación funcional. Para cualquier otro fallo, continuar si la aplicación permanece estable y registrar el fallo. No marcar como pasada una funcionalidad que no se pudo observar.

> **Nota de comportamiento conocida en `dev`:** los comandos de herramientas aparecen en `listar`, pero el CLI puede contestar que la herramienta aún está en construcción y no está disponible. Se observaron ese resultado en `Calculadora científica` y `Ley de Ohm`. Los casos CLI de texto y JSON deben verificarlo; si ocurre, registrar **Falla** y guardar la salida real, no sustituirla por un resultado supuesto. La exportación debe registrarse como **Bloqueado** si no se encuentra la opción disponible en la GUI.

## Entorno y precondiciones

- Código de la rama `dev` ya fusionado y actualizado.
- Python 3.10 o superior.
- PySide6 instalado; las dependencias del proyecto se instalarán desde `pyproject.toml`.
- Terminal integrada de VS Code abierta en la raíz del repositorio.
- Para un entorno virtual limpio en Windows PowerShell, ejecutar:

  ```powershell
  py -3 -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  python -m pip install -e .
  ```

- Comando de arranque GUI:

  ```powershell
  python -m chuspacalc.app
  ```

- Comando CLI:

  ```powershell
  python -m chuspacalc
  ```

- Para ejecutar la GUI, el equipo debe tener un entorno de escritorio disponible. Registrar cualquier limitación del entorno antes de comenzar.

## Casos de prueba

### CALC-SMK-01 — Instalación editable

- **Tipo:** Válido
- **Escenario:** Instalar ChuspaCalc y sus dependencias en un entorno virtual limpio.
- **Datos de entrada concretos:** comandos de precondiciones; directorio del repositorio en la rama `dev`.
- **Pasos de ejecución:**
  1. Abrir la terminal integrada de VS Code en la raíz del repositorio.
  2. Ejecutar, en orden, los comandos de creación del entorno virtual, activación e instalación editable indicados en **Entorno y precondiciones**.
  3. Ejecutar `python --version`.
  4. Ejecutar `python -c "import PySide6; print(PySide6.__version__)"`.
- **Resultado esperado verificable:** la instalación termina sin error; Python informa versión 3.10 o superior; la importación de PySide6 imprime su versión.
- **Paso/bloqueo:** si la instalación o cualquiera de las dos verificaciones falla, marcar **Falla**, guardar la salida y aplicar el bloqueo inmediato.

### CALC-SMK-02 — Arranque de la GUI

- **Tipo:** Válido
- **Escenario:** Abrir la ventana principal.
- **Datos de entrada concretos:** comando `python -m chuspacalc.app`; sin argumentos adicionales.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc.app`.
  2. Observar la ventana principal y sus menús.
  3. Cerrar la aplicación normalmente.
- **Resultado esperado verificable:** se muestra la ventana principal sin diálogo de error fatal; se observan los menús de carreras y herramientas.
- **Paso/bloqueo:** si la ventana no abre, aparece un error fatal o el proceso termina inesperadamente, marcar **Falla** y aplicar el bloqueo inmediato.

### CALC-SMK-03 — Apertura de herramienta de Ingeniería Civil

- **Tipo:** Válido
- **Escenario:** Abrir una herramienta registrada de Ingeniería Civil.
- **Datos de entrada concretos:** menú **Carrera → Ingeniería Civil → Carga Crítica de Euler**.
- **Pasos de ejecución:**
  1. Arrancar la GUI con `python -m chuspacalc.app`.
  2. Abrir el menú **Carrera** y seleccionar **Ingeniería Civil → Carga Crítica de Euler**.
  3. Comprobar que aparecen los campos de módulo de elasticidad, momento de inercia, longitud y condición de apoyo.
  4. Introducir `200e9`, `8.33e-6` y `3.0`; dejar la condición **Biarticulada (K=1.0)**.
  5. Pulsar **Calcular**.
- **Resultado esperado verificable:** se muestra una carga crítica finita, positiva y cercana a `1.8277e6 N`; no aparece un mensaje de error.
- **Paso/bloqueo:** si la herramienta no aparece o no se abre, marcar **Falla**. Si abre pero el cálculo falla, registrar la salida y continuar únicamente si la GUI sigue estable.

### CALC-SMK-04 — Apertura de herramienta de Ingeniería Eléctrica

- **Tipo:** Válido
- **Escenario:** Abrir una herramienta registrada de Ingeniería Eléctrica.
- **Datos de entrada concretos:** menú **Carrera → Ingeniería Eléctrica → Ley de Ohm**.
- **Pasos de ejecución:**
  1. Con la GUI abierta, abrir **Carrera → Ingeniería Eléctrica**.
  2. Seleccionar **Ley de Ohm**.
  3. Comprobar si se muestra el formulario de la herramienta y sus controles.
- **Resultado esperado verificable:** la herramienta se abre dentro de la ventana principal, sin diálogo de error ni cierre inesperado.
- **Paso/bloqueo:** si no aparece o no se abre, marcar **Falla** y guardar evidencia.

### CALC-SMK-05 — Apertura de herramienta de Geometría

- **Tipo:** Válido
- **Escenario:** Abrir una herramienta registrada de Geometría.
- **Datos de entrada concretos:** menú **Carrera → Geometría → Cálculo de áreas**.
- **Pasos de ejecución:**
  1. Con la GUI abierta, abrir **Carrera → Geometría**.
  2. Seleccionar **Cálculo de áreas**.
  3. Comprobar si se muestra el formulario de la herramienta.
- **Resultado esperado verificable:** la herramienta se abre dentro de la ventana principal, sin diálogo de error ni cierre inesperado.
- **Paso/bloqueo:** si no aparece o no se abre, marcar **Falla** y guardar evidencia.

### CALC-SMK-06 — Apertura de herramienta de Matemáticas

- **Tipo:** Válido
- **Escenario:** Abrir una herramienta registrada de Matemáticas.
- **Datos de entrada concretos:** menú **Carrera → Matemáticas → Conversión de unidades**.
- **Pasos de ejecución:**
  1. Con la GUI abierta, abrir **Carrera → Matemáticas**.
  2. Seleccionar **Conversión de unidades**.
  3. Comprobar que se muestran los controles de categoría, unidad de origen, unidad de destino y valor.
  4. Seleccionar categoría **Longitud**, unidad de origen `m`, unidad de destino `km` e introducir `1000`.
- **Resultado esperado verificable:** el formulario se abre y muestra la conversión automática `1.0` o un valor numéricamente equivalente.
- **Paso/bloqueo:** si la herramienta no aparece o no se abre, marcar **Falla** y guardar evidencia.

### CALC-SMK-07 — Apertura de herramienta de Sistemas e Informática

- **Tipo:** Válido
- **Escenario:** Abrir una herramienta registrada de Ingeniería de Sistemas e Informática.
- **Datos de entrada concretos:** menú **Carrera → Ingeniería de Sistemas e Informática → Complemento a 2**.
- **Pasos de ejecución:**
  1. Con la GUI abierta, abrir **Carrera → Ingeniería de Sistemas e Informática**.
  2. Seleccionar **Complemento a 2**.
  3. Comprobar que se muestra el formulario de conversión y sus controles.
- **Resultado esperado verificable:** la herramienta se abre dentro de la ventana principal, sin diálogo de error ni cierre inesperado.
- **Paso/bloqueo:** si no aparece o no se abre, marcar **Falla** y guardar evidencia.

### CALC-SMK-08 — Listar herramientas por CLI

- **Tipo:** Válido
- **Escenario:** Consultar la lista completa y filtrada de herramientas.
- **Datos de entrada concretos:** `python -m chuspacalc listar` y `python -m chuspacalc listar --carrera civil`.
- **Pasos de ejecución:**
  1. En la terminal integrada, ejecutar `python -m chuspacalc listar`.
  2. Verificar que la salida agrupa herramientas bajo las cinco carreras.
  3. Ejecutar `python -m chuspacalc listar --carrera civil`.
  4. Verificar que la salida filtrada contiene la sección **Ingeniería Civil** y **Carga Crítica de Euler**.
- **Resultado esperado verificable:** el primer comando lista las herramientas descubiertas agrupadas por carrera; el segundo muestra solo la carrera `civil`.
- **Paso/bloqueo:** si el comando termina con error o no muestra las herramientas registradas, marcar **Falla**.

### CALC-SMK-09 — CLI de cálculo en texto

- **Tipo:** Válido
- **Escenario:** Invocar una herramienta desde CLI con salida de texto.
- **Datos de entrada concretos:** `python -m chuspacalc "Ley de Ohm"`.
- **Pasos de ejecución:**
  1. Ejecutar el comando indicado en la terminal.
  2. Guardar la salida completa y el código de salida observado.
  3. Comprobar si el comando ejecuta un cálculo o indica que la herramienta no está disponible.
- **Resultado esperado verificable:** el CLI ejecuta la herramienta y devuelve un resultado de texto; no informa que está en construcción ni que no está disponible.
- **Paso/bloqueo:** si se observa `La herramienta 'Ley de Ohm' aún está en construcción y no está disponible.`, marcar **Falla**, conservar esa salida como evidencia y abrir un bug si el fallo se confirma. Este resultado ya se observó durante la preparación de esta suite.

### CALC-SMK-10 — CLI de cálculo en JSON

- **Tipo:** Válido
- **Escenario:** Invocar una herramienta desde CLI con salida JSON.
- **Datos de entrada concretos:** `python -m chuspacalc --json "Ley de Ohm"`.
- **Pasos de ejecución:**
  1. Ejecutar el comando indicado en la terminal.
  2. Guardar la salida completa y el código de salida observado.
  3. Si se devuelve JSON, comprobar que se puede parsear y contiene las claves `herramienta`, `parametros` y `resultado`.
  4. Si se devuelve un mensaje de herramienta no disponible, conservar la salida tal cual.
- **Resultado esperado verificable:** se imprime JSON válido con las tres claves requeridas y un resultado de cálculo; no se imprime un mensaje de herramienta no disponible.
- **Paso/bloqueo:** si la salida no es JSON válido o indica que la herramienta no está disponible, marcar **Falla** y guardar evidencia.

### CALC-SMK-11 — Exportación básica desde la GUI

- **Tipo:** Válido
- **Escenario:** Exportar a Markdown el resultado de un cálculo GUI.
- **Datos de entrada concretos:** usar el cálculo de Euler del caso `CALC-SMK-03`; guardar como `smoke-suite-prueba.md` en una carpeta temporal del equipo.
- **Pasos de ejecución:**
  1. Ejecutar el cálculo de Euler con los datos del caso `CALC-SMK-03`.
  2. Buscar la opción **Exportar** y seleccionar **Markdown (.md)**.
  3. Elegir la ruta temporal y el nombre `smoke-suite-prueba.md`.
  4. Confirmar la exportación.
  5. Comprobar que el archivo existe y contiene el nombre de la herramienta, parámetros y resultado.
- **Resultado esperado verificable:** se crea el archivo Markdown en la ubicación seleccionada y su contenido corresponde al cálculo realizado.
- **Paso/bloqueo:** si no existe una opción de exportación disponible en la GUI, marcar **Bloqueado**, guardar una captura de los menús/pantalla y anotar que no se pudo verificar el flujo. Si la exportación se ofrece pero falla, marcar **Falla**.

### CALC-SMK-12 — Filtrar por carrera inexistente

- **Tipo:** Inválido
- **Escenario:** Verificar el mensaje del CLI para un código de carrera desconocido.
- **Datos de entrada concretos:** `python -m chuspacalc listar --carrera quimica`.
- **Pasos de ejecución:**
  1. Ejecutar el comando indicado.
  2. Guardar la salida completa.
- **Resultado esperado verificable:** se muestra `No se encontraron herramientas para la carrera 'quimica'.` y se indican los códigos válidos: `civil`, `electrica`, `geometria`, `matematicas` y `sistemas`.
- **Paso/bloqueo:** si el proceso termina con una excepción inesperada o no informa los códigos válidos, marcar **Falla**.

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |