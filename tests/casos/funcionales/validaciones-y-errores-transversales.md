# Plan de Pruebas Manuales: Validaciones y Errores Transversales

## 1. Objetivo y alcance

### Objetivo

Comprobar que ni la GUI ni la CLI ni la capa de cálculo colapsan ante entradas adversas (vacías, texto, símbolos, `NaN`, `inf`, divisores en cero, negativos y desbordamientos) y que los mensajes de error son claros y consistentes entre canales.

### Alcance

Se usa como herramienta de referencia el **Divisor de tensión** (Ingeniería Eléctrica), porque tiene divisores y valores que solo admiten positivos. Canales cubiertos:

- **GUI:** `src/chuspacalc/modulos/electrica/herramienta_divisor_tension.py` (modos de cálculo, campos `V_in`, `V_out`, `R1`, `R2`) y diálogos de `src/chuspacalc/ui/mensajes.py`.
- **Capa de cálculo (Python):** `src/chuspacalc/modulos/electrica/divisor_tension.py` con las validaciones de `src/chuspacalc/modulos/matematicas/error_validacion.py`.
- **CLI:** `src/chuspacalc/cli.py` (`--version`, `listar`, subcomando de herramienta e `interactivo` en `src/chuspacalc/cli_interactivo.py`).
- Contrato base: `src/chuspacalc/core/herramienta.py` y `src/chuspacalc/ui/widget_herramienta.py`.

### Fuera del alcance

- Exactitud matemática de los algoritmos de cálculo.
- Pruebas automatizadas, de rendimiento o de estrés.
- Otras herramientas distintas del divisor de tensión.
- Modificar código de producción.

### Línea base analizada (dev, `f7a98cf`)

Al planificar se leyó el código de `dev` y se ejecutaron las funciones de cálculo, **sin abrir la GUI**. Los casos indican el **resultado esperado** (rechazo con mensaje claro, sin cierre de la aplicación). Cuando `dev` ya difería, el caso lo anota como `Línea base`; el ejecutor debe registrar `Falla` y abrir un bug si lo confirma.

## 2. Entorno y precondiciones

| Elemento | Requisito |
|---|---|
| Sistema operativo | Windows 10/11 o Linux |
| Python | 3.10 o superior |
| Interfaz gráfica | PySide6 instalado |
| Repositorio / rama | ChuspaCalc, rama `dev` |

Preparación:

1. Obtener el repositorio y cambiar a la rama `dev`.
2. Crear y activar un entorno virtual.
3. Instalar las dependencias (`pip install -r requirements.txt -r requirements-dev.txt`) y el paquete (`pip install -e .`).
4. Iniciar la GUI:

```bash
python -m chuspacalc.app
```

5. Usar la CLI:

```bash
python -m chuspacalc
```

6. Para los casos de la capa de cálculo, ejecutar desde la raíz del repositorio con el entorno activo:

```bash
python -c "from chuspacalc.modulos.electrica.divisor_tension import calcular_tension_salida; print(calcular_tension_salida(10.0, 100.0, 100.0))"
```

Convención GUI: abrir la herramienta **Divisor de tensión** de Ingeniería Eléctrica, con el modo por defecto "Calcular V_out conociendo V_in, R1 y R2", salvo que el caso indique otro. Pulsar **Calcular** para ejecutar.

## 3. Casos de prueba

### CALC-VAL-01

- **Tipo:** Válido
- **Escenario:** Cálculo correcto con valores positivos (referencia para comparar con los inválidos).
- **Datos de entrada concretos:** `V_in = 10`, `R1 = 100`, `R2 = 100`.
- **Pasos de ejecución:**
  1. Abrir la GUI y la herramienta Divisor de tensión (modo V_out).
  2. Escribir `10` en V_in, `100` en R1 y `100` en R2.
  3. Pulsar **Calcular**.
  4. En consola ejecutar `python -c "from chuspacalc.modulos.electrica.divisor_tension import calcular_tension_salida; print(calcular_tension_salida(10.0, 100.0, 100.0))"`.
- **Resultado esperado verificable:** la GUI muestra `5.00` en V_out sin diálogo de error; la consola imprime un diccionario con `'v_salida': 5.0` y `'unidad': 'V'`.

### CALC-VAL-02

- **Tipo:** Inválido
- **Escenario:** Campo vacío en la GUI.
- **Datos de entrada concretos:** `V_in = ` (vacío), `R1 = 100`, `R2 = 100`.
- **Pasos de ejecución:**
  1. Abrir la herramienta en modo V_out.
  2. Dejar V_in vacío y escribir `100` en R1 y R2.
  3. Pulsar **Calcular**.
- **Resultado esperado verificable:** aparece un diálogo de error con un mensaje comprensible que indica que falta un valor numérico; la aplicación sigue abierta y V_out no cambia.
- **Línea base:** `dev` muestra el texto técnico `could not convert string to float: ''` en un diálogo titulado "Error".

### CALC-VAL-03

- **Tipo:** Inválido
- **Escenario:** Texto alfabético en un campo numérico (GUI).
- **Datos de entrada concretos:** `V_in = abc`, `R1 = 100`, `R2 = 100`.
- **Pasos de ejecución:**
  1. Abrir la herramienta en modo V_out.
  2. Escribir `abc` en V_in y `100` en R1 y R2.
  3. Pulsar **Calcular**.
- **Resultado esperado verificable:** diálogo de error claro (valor numérico requerido), sin cierre de la aplicación y sin resultado en V_out.
- **Línea base:** `dev` muestra `could not convert string to float: 'abc'`.

### CALC-VAL-04

- **Tipo:** Inválido
- **Escenario:** Símbolos especiales en un campo numérico (GUI).
- **Datos de entrada concretos:** `V_in = 10`, `R1 = @#$`, `R2 = 100`.
- **Pasos de ejecución:**
  1. Abrir la herramienta en modo V_out.
  2. Escribir `10` en V_in, `@#$` en R1 y `100` en R2.
  3. Pulsar **Calcular**.
- **Resultado esperado verificable:** diálogo de error claro, sin cierre de la aplicación y sin resultado.
- **Línea base:** `dev` muestra `could not convert string to float: '@#$'`.

### CALC-VAL-05

- **Tipo:** Inválido
- **Escenario:** `NaN` escrito en la GUI.
- **Datos de entrada concretos:** `V_in = nan`, `R1 = 100`, `R2 = 100`.
- **Pasos de ejecución:**
  1. Abrir la herramienta en modo V_out.
  2. Escribir `nan` en V_in y `100` en R1 y R2.
  3. Pulsar **Calcular**.
- **Resultado esperado verificable:** diálogo de error que indica que el valor debe ser finito; V_out no muestra un resultado.
- **Línea base:** `dev` no rechaza el valor y la función devuelve `nan`, por lo que V_out se rellena con `nan`.

### CALC-VAL-06

- **Tipo:** Inválido
- **Escenario:** `inf` y `-inf` escritos en la GUI.
- **Datos de entrada concretos:** (a) `V_in = inf`, `R1 = 100`, `R2 = 100`; (b) `V_in = -inf`, `R1 = 100`, `R2 = 100`.
- **Pasos de ejecución:**
  1. Abrir la herramienta en modo V_out.
  2. Escribir los datos (a) y pulsar **Calcular**; anotar lo que ocurre.
  3. Repetir con los datos (b).
- **Resultado esperado verificable:** en ambos casos, diálogo de error que indica que el valor debe ser finito, sin resultado en V_out.
- **Línea base:** `dev` devuelve `inf` para el caso (a) y no lo rechaza.

### CALC-VAL-07

- **Tipo:** Borde
- **Escenario:** Valor `0` en una resistencia (divisor) en GUI y en capa de cálculo.
- **Datos de entrada concretos:** `V_in = 10`, `R1 = 0`, `R2 = 100`.
- **Pasos de ejecución:**
  1. En la GUI, modo V_out, escribir `10`, `0` y `100` en V_in, R1 y R2 y pulsar **Calcular**.
  2. En consola ejecutar `python -c "from chuspacalc.modulos.electrica.divisor_tension import calcular_tension_salida; print(calcular_tension_salida(10.0, 0.0, 100.0))"`.
- **Resultado esperado verificable:** la GUI muestra un diálogo con el mensaje `Las resistencias deben ser positivas.`; la consola termina con un traceback cuya última línea contiene `ErrorValidacion` y `r1 debe ser positivo`.

### CALC-VAL-08

- **Tipo:** Inválido
- **Escenario:** Número negativo donde solo se admiten positivos.
- **Datos de entrada concretos:** `V_in = 10`, `R1 = -5`, `R2 = 100`.
- **Pasos de ejecución:**
  1. En la GUI, modo V_out, escribir `10`, `-5` y `100` y pulsar **Calcular**.
  2. En consola ejecutar `python -c "from chuspacalc.modulos.electrica.divisor_tension import calcular_tension_salida; print(calcular_tension_salida(10.0, -5.0, 100.0))"`.
- **Resultado esperado verificable:** la GUI muestra `Las resistencias deben ser positivas.`; la consola termina con `ErrorValidacion` y `r1 debe ser positivo`. No se calcula ningún resultado.

### CALC-VAL-09

- **Tipo:** Borde
- **Escenario:** Relaciones límite entre tensiones en los modos inversos (GUI).
- **Datos de entrada concretos:** (a) modo "Calcular R2": `V_in = 10`, `V_out = 10`, `R1 = 100`; (b) modo "Calcular R1": `V_in = 10`, `V_out = 0`, `R2 = 100`.
- **Pasos de ejecución:**
  1. Seleccionar el modo "Calcular R2 conociendo V_in, V_out y R1" y escribir los datos (a); pulsar **Calcular**.
  2. Seleccionar el modo "Calcular R1 conociendo V_in, V_out y R2" y escribir los datos (b); pulsar **Calcular**.
- **Resultado esperado verificable:** (a) diálogo con `V_in debe ser mayor que V_out.`; (b) diálogo con `V_out debe ser mayor que cero.`. Sin cierre de la aplicación.

### CALC-VAL-10

- **Tipo:** Borde
- **Escenario:** Desbordamiento con valores muy grandes (GUI frente a capa de cálculo).
- **Datos de entrada concretos:** `V_in = 1e308`, `R1 = 1e308`, `R2 = 1e308`.
- **Pasos de ejecución:**
  1. En la GUI, modo V_out, escribir `1e308` en V_in, R1 y R2 y pulsar **Calcular**.
  2. En consola ejecutar `python -c "from chuspacalc.modulos.electrica.divisor_tension import calcular_tension_salida; print(calcular_tension_salida(1e308, 1e308, 1e308))"`.
- **Resultado esperado verificable:** la GUI no debe mostrar `nan` ni `inf` como resultado: debe mostrar un error claro o un valor finito correcto. La consola devuelve un diccionario con `'v_salida': 5e+307`.
- **Línea base:** `dev` en la GUI rellena V_out con `nan`; la capa de cálculo devuelve `5e+307` correctamente.

### CALC-VAL-11

- **Tipo:** Inválido
- **Escenario:** `NaN`, `inf` y `-inf` en la capa de cálculo.
- **Datos de entrada concretos:** `v_entrada = float('nan')`, `float('inf')`, `float('-inf')`, con `r1 = 100.0` y `r2 = 100.0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.electrica.divisor_tension import calcular_tension_salida; print(calcular_tension_salida(float('nan'), 100.0, 100.0))"`.
  2. Repetir cambiando `float('nan')` por `float('inf')` y luego por `float('-inf')`.
- **Resultado esperado verificable:** las tres ejecuciones terminan con un traceback cuya última línea contiene `ErrorValidacion` y `El valor de 'v_entrada' debe ser finito: nan` (respectivamente `inf` y `-inf`).

### CALC-VAL-12

- **Tipo:** Inválido
- **Escenario:** Texto pasado a la capa de cálculo.
- **Datos de entrada concretos:** `v_entrada = "abc"`, `r1 = 100.0`, `r2 = 100.0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.electrica.divisor_tension import calcular_tension_salida; print(calcular_tension_salida('abc', 100.0, 100.0))"`.
- **Resultado esperado verificable:** traceback cuya última línea contiene `ErrorValidacion` y `El valor de 'v_entrada' debe ser un número entero o decimal.`.

### CALC-VAL-13

- **Tipo:** Válido
- **Escenario:** Comandos básicos de la CLI.
- **Datos de entrada concretos:** `python -m chuspacalc --version` y `python -m chuspacalc listar --carrera electrica`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc --version`.
  2. Ejecutar `python -m chuspacalc listar --carrera electrica`.
- **Resultado esperado verificable:** el primer comando imprime `chuspacalc 0.1.0`; el segundo imprime el encabezado `Ingeniería Eléctrica` y la lista de herramientas, entre ellas `Divisor de tensión`, sin traceback.

### CALC-VAL-14

- **Tipo:** Inválido
- **Escenario:** Carrera inexistente en la CLI.
- **Datos de entrada concretos:** `python -m chuspacalc listar --carrera zzz`.
- **Pasos de ejecución:**
  1. Ejecutar el comando.
- **Resultado esperado verificable:** mensaje `No se encontraron herramientas para la carrera 'zzz'.` seguido de `Carreras disponibles:` con los códigos válidos; sin traceback.

### CALC-VAL-15

- **Tipo:** Borde
- **Escenario:** Subcomando de herramienta en la CLI con entradas.
- **Datos de entrada concretos:** `python -m chuspacalc "Divisor de tensión"` y `python -m chuspacalc "Divisor de tensión" --vin 10`.
- **Pasos de ejecución:**
  1. Ejecutar el primer comando.
  2. Ejecutar el segundo comando.
- **Resultado esperado verificable:** ningún comando provoca traceback. El primero informa de forma clara si la herramienta está disponible o no; el segundo informa que el argumento no es reconocido (error de `argparse`) o lo procesa con validación.
- **Línea base:** `dev` responde al primero `La herramienta 'Divisor de tensión' aún está en construcción y no está disponible.`; el segundo termina con `chuspacalc: error: unrecognized arguments: --vin 10` y código de salida 2, sin traceback.

### CALC-VAL-16

- **Tipo:** Válido
- **Escenario:** Modo interactivo de la CLI: arranque y salida.
- **Datos de entrada concretos:** `python -m chuspacalc interactivo`, luego la opción `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc interactivo`.
  2. Si aparece el menú, escribir `0` y pulsar Enter.
- **Resultado esperado verificable:** se muestra el menú `=== ChuspaCalc MODO INTERACTIVO ===` y con `0` imprime `Saliendo...` y termina sin traceback.
- **Línea base:** `dev` falla al arrancar con `ModuleNotFoundError: No module named 'chuspacalc.registry'`.

### CALC-VAL-17

- **Tipo:** Borde
- **Escenario:** Consistencia de mensajes entre GUI, capa de cálculo y CLI para el mismo error (resistencia en cero).
- **Datos de entrada concretos:** `R1 = 0` con `V_in = 10` y `R2 = 100` (resultados de CALC-VAL-07).
- **Pasos de ejecución:**
  1. Copiar el mensaje que muestra la GUI en CALC-VAL-07.
  2. Copiar el mensaje de la capa de cálculo en CALC-VAL-07.
  3. Comparar la redacción, el tipo de error y si se muestra de forma controlada (diálogo o mensaje) o como traceback.
- **Resultado esperado verificable:** el mismo error se informa con redacción equivalente y en español en todos los canales, y sin cierre de la aplicación.
- **Línea base:** `dev` usa dos redacciones distintas (`Las resistencias deben ser positivas.` y `r1 debe ser positivo`) y tipos de excepción distintos (`ValueError` y `ErrorValidacion`).

## 4. Plantilla de registro de resultados

Copiar esta tabla en el informe de ejecución y agregar una fila por cada ID `CALC-VAL-XX`.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
|  |  |  |  |  |
