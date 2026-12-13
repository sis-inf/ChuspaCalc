# Suite de regresión manual — núcleo, GUI y CLI

## Objetivo y alcance

Detectar regresiones tras cambios en `core/registry.py`, `core/dispatcher.py`, `core/historial.py`, `cli.py` y `ui/ventana_principal.py` (todos bajo `src/chuspacalc/`).

Cubre:

- Descubrimiento de herramientas y su agrupación por carrera.
- Menús **Carrera** y **Herramientas** de la ventana principal, y comandos `listar` y de herramienta del CLI.
- La herramienta **Ley de Ohm** en la GUI, comparada con su función de cálculo y con el CLI.
- El historial de `core/historial.py` y el formato JSON de `core/dispatcher.py`.

Queda fuera: la exactitud de las demás herramientas, la API local, la exportación, el panel de historial, los atajos Ctrl+1 a Ctrl+9, el rendimiento y las pruebas automatizadas.

### Limitaciones observadas en `dev` (commit `8701a39`)

Estos casos describen el comportamiento correcto. Si la limitación sigue presente, registrar **Falla** con la salida real y abrir el issue de tipo `bug`.

| Limitación | Casos afectados |
|---|---|
| El CLI responde "aún está en construcción" para `Ley de Ohm`, con código de salida 0. | CALC-REG-07, CALC-REG-08 |
| `interactivo` falla con `ModuleNotFoundError: No module named 'chuspacalc.registry'`. | CALC-REG-12 |

El historial se guarda solo en memoria y la ventana principal no lo usa. Por eso se prueba desde Python, y no se espera que sobreviva al cierre del proceso.

## Entorno y precondiciones

- Rama `dev` actualizada, con este archivo ya fusionado.
- Python 3.10 o superior y PySide6 instalado.
- Proyecto instalado con `python -m pip install -e .` dentro de un entorno virtual activado.
- Entorno de escritorio disponible para la GUI.
- Comando de arranque GUI: `python -m chuspacalc.app`
- Comando CLI: `python -m chuspacalc`
- En Windows PowerShell, antes de los casos: `$env:PYTHONIOENCODING = "utf-8"`
- Registrar sistema operativo, versiones (`python -m chuspacalc version`) y commit probado (`git rev-parse HEAD`).

## Casos de prueba

### CALC-REG-01 — Descubrimiento completo de herramientas

- **Tipo:** Válido
- **Escenario:** El registry encuentra todas las herramientas y las agrupa por carrera.
- **Datos de entrada concretos:** `python -c "from chuspacalc.core import registry as r; print(len(r.descubrir_herramientas())); print({c.codigo: len(v) for c, v in r.herramientas_por_carrera().items()})"`
- **Pasos de ejecución:**
  1. Ejecutar el comando.
  2. Comparar el total y el conteo por carrera.
- **Resultado esperado verificable:** imprime `21` y `{'civil': 3, 'electrica': 4, 'geometria': 4, 'matematicas': 5, 'sistemas': 5}`, sin mensajes "No se pudo importar". Si un PR fusionado agregó o retiró herramientas, la diferencia debe coincidir exactamente con ese PR.

### CALC-REG-02 — Nombres iguales entre el menú Herramientas y el CLI

- **Tipo:** Válido
- **Escenario:** La GUI y el CLI muestran las mismas herramientas con el mismo nombre.
- **Datos de entrada concretos:** `python -m chuspacalc listar` y `python -m chuspacalc.app`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc listar` y guardar la salida.
  2. Abrir la GUI y desplegar el menú **Herramientas**.
  3. Comparar las dos listas nombre por nombre, incluidas las tildes.
  4. Cerrar con **Archivo > Salir**.
- **Resultado esperado verificable:** ambas listas contienen los mismos 21 nombres, sin faltantes ni duplicados, y la aplicación se cierra con **Salir**.

### CALC-REG-03 — Agrupación por carrera en la GUI y el CLI

- **Tipo:** Válido
- **Escenario:** El submenú de una carrera coincide con el filtro del CLI.
- **Datos de entrada concretos:** carrera `electrica`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc listar --carrera electrica`.
  2. Abrir la GUI y entrar en **Carrera > Ingeniería Eléctrica**.
  3. Comparar nombres y orden.
- **Resultado esperado verificable:** ambos muestran, en este orden: `Conversión de unidades eléctricas`, `Divisor de tensión`, `Ley de Ohm`, `Potencia Trifásica`.

### CALC-REG-04 — Filtro de carrera en mayúsculas

- **Tipo:** Borde
- **Escenario:** El filtro de `listar` no distingue mayúsculas.
- **Datos de entrada concretos:** `python -m chuspacalc listar --carrera ELECTRICA`
- **Pasos de ejecución:**
  1. Ejecutar el comando.
  2. Comparar con la salida de CALC-REG-03.
- **Resultado esperado verificable:** muestra las mismas cuatro herramientas de Ingeniería Eléctrica.

### CALC-REG-05 — Carrera inexistente

- **Tipo:** Inválido
- **Escenario:** El CLI informa las carreras disponibles.
- **Datos de entrada concretos:** `python -m chuspacalc listar --carrera xyz`
- **Pasos de ejecución:**
  1. Ejecutar el comando.
  2. Leer la salida.
- **Resultado esperado verificable:** imprime `No se encontraron herramientas para la carrera 'xyz'.` y `Carreras disponibles: civil, electrica, geometria, matematicas, sistemas`, sin traza de error.

### CALC-REG-06 — Herramienta inexistente

- **Tipo:** Inválido
- **Escenario:** El CLI rechaza un subcomando desconocido.
- **Datos de entrada concretos:** `python -m chuspacalc noexiste`
- **Pasos de ejecución:**
  1. Ejecutar el comando.
  2. Consultar el código de salida (`echo $LASTEXITCODE` en PowerShell, `echo $?` en Bash).
- **Resultado esperado verificable:** el mensaje contiene `invalid choice: 'noexiste'` y el código de salida es `2`.

### CALC-REG-07 — Mismo resultado en GUI y CLI

- **Tipo:** Válido
- **Escenario:** Ley de Ohm con las mismas entradas en la GUI, la función de cálculo y el CLI.
- **Datos de entrada concretos:** voltaje `12`, resistencia `4`, corriente vacía.
- **Pasos de ejecución:**
  1. En la GUI, abrir **Herramientas > Ley de Ohm**, escribir los datos y pulsar **Calcular**.
  2. Ejecutar `python -c "from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm; print(calcular_ohm(voltaje=12, resistencia=4))"`.
  3. Ejecutar `python -m chuspacalc "Ley de Ohm"`.
  4. Comparar los tres resultados.
- **Resultado esperado verificable:** la GUI muestra corriente `3.0` y potencia `36.0`; la función devuelve `'corriente': 3.0`; el CLI permite obtener el mismo valor y no responde "en construcción".

### CALC-REG-08 — Salida JSON del CLI

- **Tipo:** Válido
- **Escenario:** `--json` entrega un documento JSON válido y repetible.
- **Datos de entrada concretos:** `python -m chuspacalc --json "Ley de Ohm"`
- **Pasos de ejecución:**
  1. Ejecutar el comando dos veces.
  2. Validar cada salida como JSON y compararlas.
- **Resultado esperado verificable:** ambas salidas son idénticas y contienen las claves `herramienta`, `parametros` y `resultado`.

### CALC-REG-09 — JSON estable del despachador

- **Tipo:** Borde
- **Escenario:** El formato JSON conserva el orden de las claves y los caracteres no ASCII.
- **Datos de entrada concretos:** `python -c "from chuspacalc.core.dispatcher import _formatear_resultado as f; print(f({'resistencia': 4.0, 'unidad_r': 'Ω'}, 'json'))"`
- **Pasos de ejecución:**
  1. Ejecutar el comando dos veces.
  2. Comparar las salidas.
- **Resultado esperado verificable:** ambas son idénticas, con sangría de 2 espacios, `"resistencia": 4.0` antes de `"unidad_r": "Ω"`, y sin secuencias `\u`.

### CALC-REG-10 — Límite del historial

- **Tipo:** Borde
- **Escenario:** El historial conserva solo los 20 cálculos más recientes.
- **Datos de entrada concretos:** `python -c "from chuspacalc.core.historial import Historial; h = Historial(); [h.agregar_calculo(str(i), {}, {}) for i in range(21)]; x = h.obtener_historial(); print(len(x), x[0]['herramienta'], x[-1]['herramienta'])"`
- **Pasos de ejecución:**
  1. Ejecutar el comando.
  2. Leer los tres valores.
- **Resultado esperado verificable:** imprime `20 20 1`: se descartó la entrada `0` y la más reciente aparece primero.

### CALC-REG-11 — Alcance de la persistencia del historial

- **Tipo:** Borde
- **Escenario:** Las entradas se mantienen durante el proceso y no pasan a uno nuevo.
- **Datos de entrada concretos:**
  - A: `python -c "from chuspacalc.core.historial import Historial; h = Historial(); h.agregar_calculo('Ley de Ohm', {'V': 12, 'R': 4}, {'I': 3.0}); print(len(h.obtener_historial()), h.obtener_ultimo()['resultado'])"`
  - B: `python -c "from chuspacalc.core.historial import Historial; print(Historial().obtener_historial())"`
- **Pasos de ejecución:**
  1. Ejecutar A.
  2. Ejecutar B.
- **Resultado esperado verificable:** A imprime `1 {'I': 3.0}` y B imprime `[]`.

### CALC-REG-12 — Modo interactivo

- **Tipo:** Válido
- **Escenario:** El modo interactivo abre su menú y permite salir.
- **Datos de entrada concretos:** `python -m chuspacalc interactivo`, opción `0`.
- **Pasos de ejecución:**
  1. Ejecutar el comando.
  2. Escribir `0` y pulsar Enter.
- **Resultado esperado verificable:** muestra la lista de herramientas, imprime `Saliendo...` y termina sin traza de error.

### CALC-REG-13 — Entrada no numérica en la GUI

- **Tipo:** Inválido
- **Escenario:** La ventana informa el error y sigue usable.
- **Datos de entrada concretos:** voltaje `abc`, resistencia `4`, corriente vacía.
- **Pasos de ejecución:**
  1. Abrir **Herramientas > Ley de Ohm**.
  2. Escribir los datos y pulsar **Calcular**.
  3. Pulsar **Limpiar**.
- **Resultado esperado verificable:** aparece `Error: «abc» no es un número válido.`; **Limpiar** vacía los campos y el mensaje, y la aplicación no se cierra.

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-REG-01 | | | | |
| CALC-REG-02 | | | | |
| CALC-REG-03 | | | | |
| CALC-REG-04 | | | | |
| CALC-REG-05 | | | | |
| CALC-REG-06 | | | | |
| CALC-REG-07 | | | | |
| CALC-REG-08 | | | | |
| CALC-REG-09 | | | | |
| CALC-REG-10 | | | | |
| CALC-REG-11 | | | | |
| CALC-REG-12 | | | | |
| CALC-REG-13 | | | | |
