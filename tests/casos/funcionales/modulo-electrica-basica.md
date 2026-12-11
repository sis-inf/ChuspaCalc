# Plan de pruebas manuales: módulo Ingeniería Eléctrica básica

## 1. Objetivo y alcance

**Objetivo:** verificar a mano las herramientas eléctricas básicas de ChuspaCalc con datos concretos y resultados exactos tomados de la rama `dev`.

**Cubierto:**

- Ley de Ohm: GUI (Carrera → Ingeniería Eléctrica → Ley de Ohm) y función `calcular_ohm` en `src/chuspacalc/modulos/electrica/ley_ohm.py`.
- Divisor de tensión: GUI (Carrera → Ingeniería Eléctrica → Divisor de tensión) y función `calcular_tension_salida` en `src/chuspacalc/modulos/electrica/divisor_tension.py`.
- Resistencias en serie y paralelo: `resistencia_serie` y `resistencia_paralelo` en `src/chuspacalc/modulos/electrica/circuito_serie_paralelo.py`.
- Resistencia en paralelo: `calcular_resistencia_paralelo` en `src/chuspacalc/modulos/electricidad/resistencia_paralelo.py`.
- Caída de tensión: `calcular_caida` en `src/chuspacalc/modulos/electrica/caida_tension.py`.
- CLI: solo el comando `listar`.

**Fuera de esta suite:**

- Conversión de unidades eléctricas, Potencia Trifásica, circuitos RC/RL, transformadores, corrección de factor de potencia y reactancia capacitiva.
- Las funciones de capacitancia de `circuito_serie_paralelo.py`.
- Los modos "Calcular R2" y "Calcular R1" del divisor de tensión, y la función `calcular_r2_para_tension`.
- El archivo `divisor_tension.py` de la carpeta `electricidad`, que no usa la ventana.

**Limitaciones conocidas de `dev` (al preparar este plan):**

- En el menú solo aparecen Ley de Ohm y Divisor de tensión. Serie/paralelo, resistencia en paralelo y caída de tensión no tienen pantalla y se prueban con Python en la terminal.
- El CLI (`python -m chuspacalc`) lista las herramientas, pero no las ejecuta.
- El divisor de tensión de la ventana tiene solo dos resistencias (R1 y R2). Las "varias resistencias" se cubren con serie y paralelo (CALC-EL1-07 a CALC-EL1-09).
- Ley de Ohm: la ventana rechaza valores negativos, pero `calcular_ohm` por Python no.
- Los mensajes de error de Python no son iguales a los de la ventana.

## 2. Entorno y precondiciones

- Python 3.10 o superior.
- PySide6 instalado.
- Rama `dev` actualizada y actualizado el paquete `chuspacalc` instalado en el entorno que se use.
- Terminal ubicada dentro de la carpeta del clon del repositorio.
- Arranque de la GUI: `python -m chuspacalc.app`
- Arranque del CLI: `python -m chuspacalc`
- Los comandos de los casos con Python se ejecutan con el mismo intérprete que tiene `chuspacalc` instalado.
- Los resultados se escriben tal cual salen, con todos los decimales y el tipo de dato (por ejemplo `3.0` y `10` son distintos).
- La GUI redondea Ley de Ohm a 4 decimales y el divisor a 2 decimales.

## 3. Casos de prueba

### CALC-EL1-01
- **Tipo:** Válido
- **Escenario:** el CLI lista las herramientas eléctricas registradas.
- **Datos de entrada concretos:** comando `python -m chuspacalc listar`
- **Pasos de ejecución:**
  1. Abrir la terminal en la carpeta del clon.
  2. Ejecutar el comando.
  3. Buscar el grupo "Ingeniería Eléctrica".
- **Resultado esperado verificable:** el grupo "Ingeniería Eléctrica" muestra exactamente 4 herramientas: Conversión de unidades eléctricas, Divisor de tensión, Ley de Ohm y Potencia Trifásica. Circuito serie/paralelo, resistencia en paralelo y caída de tensión no aparecen.

### CALC-EL1-02
- **Tipo:** Válido
- **Escenario:** Ley de Ohm por Python, despeje de corriente (I).
- **Datos de entrada concretos:** `calcular_ohm(voltaje=12, resistencia=4)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm as c; print(c(voltaje=12, resistencia=4))"`
- **Resultado esperado verificable:** `{'voltaje': 12, 'unidad_v': 'V', 'corriente': 3.0, 'unidad_i': 'A', 'resistencia': 4, 'unidad_r': 'Ω'}`

### CALC-EL1-03
- **Tipo:** Válido
- **Escenario:** Ley de Ohm por Python, despeje de resistencia (R).
- **Datos de entrada concretos:** `calcular_ohm(voltaje=12, corriente=3)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm as c; print(c(voltaje=12, corriente=3))"`
- **Resultado esperado verificable:** `{'voltaje': 12, 'unidad_v': 'V', 'corriente': 3, 'unidad_i': 'A', 'resistencia': 4.0, 'unidad_r': 'Ω'}`

### CALC-EL1-04
- **Tipo:** Válido
- **Escenario:** Ley de Ohm por Python, despeje de voltaje (V).
- **Datos de entrada concretos:** `calcular_ohm(corriente=2, resistencia=5)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm as c; print(c(corriente=2, resistencia=5))"`
- **Resultado esperado verificable:** `{'voltaje': 10, 'unidad_v': 'V', 'corriente': 2, 'unidad_i': 'A', 'resistencia': 5, 'unidad_r': 'Ω'}`

### CALC-EL1-05
- **Tipo:** Válido
- **Escenario:** Ley de Ohm en la ventana, despeje de corriente y potencia.
- **Datos de entrada concretos:** Voltaje = `12`, Resistencia = `4`, Corriente vacío.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc.app`.
  2. Ir a Carrera → Ingeniería Eléctrica → Ley de Ohm.
  3. Escribir 12 en Voltaje (V) y 4 en Resistencia (Ω). Dejar Corriente (A) vacío.
  4. Presionar Calcular.
- **Resultado esperado verificable:** Voltaje `12.0`, Corriente `3.0`, Resistencia `4.0` y Potencia (W) `36.0`.

### CALC-EL1-06
- **Tipo:** Válido
- **Escenario:** divisor de tensión en la ventana, calcular V_out.
- **Datos de entrada concretos:** modo "Calcular V_out conociendo V_in, R1 y R2", V_in = `12`, R1 = `1000`, R2 = `2000`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc.app`.
  2. Ir a Carrera → Ingeniería Eléctrica → Divisor de tensión.
  3. Dejar el modo "Calcular V_out conociendo V_in, R1 y R2".
  4. Escribir 12 en V_in, 1000 en R1 y 2000 en R2.
  5. Presionar Calcular.
- **Resultado esperado verificable:** el campo V_out (V) muestra `8.00`.

### CALC-EL1-07
- **Tipo:** Válido
- **Escenario:** equivalente en serie con tres resistencias.
- **Datos de entrada concretos:** `resistencia_serie(100, 200, 300)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_serie as s; print(s(100,200,300))"`
- **Resultado esperado verificable:** `600.0`

### CALC-EL1-08
- **Tipo:** Válido
- **Escenario:** equivalente en paralelo con dos resistencias iguales.
- **Datos de entrada concretos:** `resistencia_paralelo(100, 100)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_paralelo as p; print(p(100,100))"`
- **Resultado esperado verificable:** `50.0`

### CALC-EL1-09
- **Tipo:** Válido
- **Escenario:** resistencia en paralelo (módulo `electricidad`) con una lista.
- **Datos de entrada concretos:** `calcular_resistencia_paralelo([100, 100])` y `calcular_resistencia_paralelo([5])`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electricidad.resistencia_paralelo import calcular_resistencia_paralelo as p; print(p([100,100])); print(p([5]))"`
- **Resultado esperado verificable:** dos líneas: `50.0` y `5.0`. Esta función acepta una sola resistencia (la de `circuito_serie_paralelo` exige al menos 2).

### CALC-EL1-10
- **Tipo:** Válido
- **Escenario:** caída de tensión en cobre.
- **Datos de entrada concretos:** `calcular_caida(100, 15, 4)` (longitud 100 m, corriente 15 A, sección 4 mm², tensión de referencia 220 V por defecto).
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.caida_tension import calcular_caida as c; print(c(100,15,4))"`
- **Resultado esperado verificable:** `{'caida_v': 12.9, 'porcentaje': 5.8636, 'admisible': False, 'tension_v': 220.0}`

### CALC-EL1-11
- **Tipo:** Válido
- **Escenario:** caída de tensión en aluminio dentro del límite.
- **Datos de entrada concretos:** `calcular_caida(longitud=50, corriente=10, seccion=6, material='aluminio')`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.caida_tension import calcular_caida as c; print(c(longitud=50,corriente=10,seccion=6,material='aluminio'))"`
- **Resultado esperado verificable:** `{'caida_v': 4.7, 'porcentaje': 2.1364, 'admisible': True, 'tension_v': 220.0}`

### CALC-EL1-12
- **Tipo:** Borde
- **Escenario:** paralelo con una resistencia muy pequeña y otra muy grande.
- **Datos de entrada concretos:** `resistencia_paralelo([1e-9, 1e9])`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_paralelo as p; print(p([1e-9,1e9]))"`
- **Resultado esperado verificable:** `1e-09`

### CALC-EL1-13
- **Tipo:** Borde
- **Escenario:** serie con resistencias muy grandes.
- **Datos de entrada concretos:** `resistencia_serie(1e300, 1e300, 1e300)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_serie as s; print(s(1e300,1e300,1e300))"`
- **Resultado esperado verificable:** `3e+300`

### CALC-EL1-14
- **Tipo:** Inválido
- **Escenario:** Ley de Ohm en la ventana con resistencia negativa.
- **Datos de entrada concretos:** Voltaje = `12`, Resistencia = `-4`, Corriente vacío.
- **Pasos de ejecución:**
  1. Abrir Ley de Ohm en la ventana (ver CALC-EL1-05).
  2. Escribir 12 en Voltaje y -4 en Resistencia. Dejar Corriente vacío.
  3. Presionar Calcular.
- **Resultado esperado verificable:** texto rojo `Error: el valor de R debe ser positivo.` y no se calcula nada.

### CALC-EL1-15
- **Tipo:** Inválido
- **Escenario:** Ley de Ohm en la ventana con resistencia en cero.
- **Datos de entrada concretos:** Voltaje = `12`, Resistencia = `0`, Corriente vacío.
- **Pasos de ejecución:**
  1. Abrir Ley de Ohm en la ventana.
  2. Escribir 12 en Voltaje y 0 en Resistencia. Dejar Corriente vacío.
  3. Presionar Calcular.
- **Resultado esperado verificable:** texto rojo `El valor de 'R' no puede ser cero (división por cero).`

### CALC-EL1-16
- **Tipo:** Inválido
- **Escenario:** Ley de Ohm por Python con resistencia en cero.
- **Datos de entrada concretos:** `calcular_ohm(voltaje=12, resistencia=0)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm as c; c(voltaje=12, resistencia=0)"`
- **Resultado esperado verificable:** error `ErrorValidacion: La resistencia no puede ser cero`.

### CALC-EL1-17
- **Tipo:** Inválido
- **Escenario:** Ley de Ohm por Python con corriente en cero al despejar R.
- **Datos de entrada concretos:** `calcular_ohm(voltaje=12, corriente=0)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm as c; c(voltaje=12, corriente=0)"`
- **Resultado esperado verificable:** error `ErrorValidacion: La corriente no puede ser cero`.

### CALC-EL1-18
- **Tipo:** Borde
- **Escenario:** Ley de Ohm por Python con tensión y resistencia negativas (la función no las rechaza).
- **Datos de entrada concretos:** `calcular_ohm(voltaje=12, resistencia=-4)` y `calcular_ohm(voltaje=-12, resistencia=4)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm as c; print(c(voltaje=12, resistencia=-4)); print(c(voltaje=-12, resistencia=4))"`
- **Resultado esperado verificable:** no hay error. Primera línea: `{'voltaje': 12, 'unidad_v': 'V', 'corriente': -3.0, 'unidad_i': 'A', 'resistencia': -4, 'unidad_r': 'Ω'}`. Segunda línea: `{'voltaje': -12, 'unidad_v': 'V', 'corriente': -3.0, 'unidad_i': 'A', 'resistencia': 4, 'unidad_r': 'Ω'}`. Esto contradice la ventana (CALC-EL1-14). El ejecutor lo anota como observación y decide si abre un bug.

### CALC-EL1-19
- **Tipo:** Inválido
- **Escenario:** divisor de tensión en la ventana con R1 en cero.
- **Datos de entrada concretos:** modo "Calcular V_out conociendo V_in, R1 y R2", V_in = `12`, R1 = `0`, R2 = `2000`.
- **Pasos de ejecución:**
  1. Abrir Divisor de tensión en la ventana (ver CALC-EL1-06).
  2. Escribir 12 en V_in, 0 en R1 y 2000 en R2.
  3. Presionar Calcular.
- **Resultado esperado verificable:** ventana emergente "Error" con el texto `r1 debe ser positivo`. Es el mensaje de validación del núcleo, que la ventana muestra sin cambios (fix #2525). Si el valor inválido fuera R2, el texto sería `r2 debe ser positivo`.

### CALC-EL1-20
- **Tipo:** Inválido
- **Escenario:** divisor de tensión en la ventana con R1 vacío.
- **Datos de entrada concretos:** V_in = `12`, R1 vacío, R2 = `2000`.
- **Pasos de ejecución:**
  1. Abrir Divisor de tensión en la ventana.
  2. Escribir 12 en V_in y 2000 en R2. Dejar R1 vacío.
  3. Presionar Calcular.
- **Resultado esperado verificable:** ventana emergente "Error" con el texto en inglés `could not convert string to float: ''`. Es el mensaje de Python sin traducir. El ejecutor lo anota como observación.

### CALC-EL1-21
- **Tipo:** Inválido
- **Escenario:** serie/paralelo con lista vacía, una sola resistencia, cero y negativa.
- **Datos de entrada concretos:** `resistencia_paralelo([])`, `[5]`, `[0, 5]` y `[-5, 5]`
- **Pasos de ejecución:**
  1. Ejecutar:
     `python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_paralelo as p`
     `for a in ([],[5],[0,5],[-5,5]):`
     `    try: print(a, p(a))`
     `    except Exception as e: print(a, repr(e))"`
- **Resultado esperado verificable:**
  - `[] ErrorValidacion('Se requieren al menos 2 resistencias.')`
  - `[5] ErrorValidacion('Se requieren al menos 2 resistencias.')`
  - `[0, 5] ErrorValidacion('Todas las resistencias deben ser mayores que 0 (resistencia 1).')`
  - `[-5, 5] ErrorValidacion('Todas las resistencias deben ser mayores que 0 (resistencia 1).')`

### CALC-EL1-22
- **Tipo:** Inválido
- **Escenario:** resistencia en paralelo (módulo `electricidad`) con lista vacía, cero y una tupla.
- **Datos de entrada concretos:** `calcular_resistencia_paralelo([])`, `[0, 5]` y `(1, 2)`
- **Pasos de ejecución:**
  1. Ejecutar:
     `python -c "from chuspacalc.modulos.electricidad.resistencia_paralelo import calcular_resistencia_paralelo as p`
     `for a in ([],[0,5],(1,2)):`
     `    try: print(a, p(a))`
     `    except Exception as e: print(a, repr(e))"`
- **Resultado esperado verificable:**
  - `[] ErrorValidacion('La lista de resistencias no puede estar vacía.')`
  - `[0, 5] ErrorValidacion('Las resistencias deben ser mayores que cero.')`
  - `(1, 2) ErrorValidacion('Las resistencias deben proporcionarse en una lista.')`

### CALC-EL1-23
- **Tipo:** Inválido
- **Escenario:** caída de tensión con longitud en cero.
- **Datos de entrada concretos:** `calcular_caida(longitud=0, corriente=15, seccion=4)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.caida_tension import calcular_caida as c; c(longitud=0,corriente=15,seccion=4)"`
- **Resultado esperado verificable:** `ValueError: El parametro 'longitud' debe ser positivo. Se recibio: 0.`

### CALC-EL1-24
- **Tipo:** Inválido
- **Escenario:** caída de tensión con un material no reconocido.
- **Datos de entrada concretos:** `calcular_caida(longitud=100, corriente=15, seccion=4, material='oro')`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.caida_tension import calcular_caida as c; c(longitud=100,corriente=15,seccion=4,material='oro')"`
- **Resultado esperado verificable:** `ValueError: Material 'oro' no reconocido. Valores aceptados: 'cobre', 'aluminio'.`

### CALC-EL1-25
- **Tipo:** Inválido
- **Escenario:** Ley de Ohm en la ventana con voltaje negativo.
- **Datos de entrada concretos:** Voltaje = `-12`, Resistencia = `4`, Corriente vacío.
- **Pasos de ejecución:**
  1. Abrir Ley de Ohm en la ventana (ver CALC-EL1-05).
  2. Escribir -12 en Voltaje y 4 en Resistencia. Dejar Corriente vacío.
  3. Presionar Calcular.
- **Resultado esperado verificable:** texto rojo `Error: el valor de V debe ser positivo.` y no se calcula nada.

### CALC-EL1-26
- **Tipo:** Válido
- **Escenario:** divisor de tensión por Python, calcular la tensión de salida.
- **Datos de entrada concretos:** `calcular_tension_salida(12, 1000, 2000)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.electrica.divisor_tension import calcular_tension_salida as c; print(c(12,1000,2000))"`
- **Resultado esperado verificable:** `{'v_entrada': 12.0, 'r1': 1000.0, 'r2': 2000.0, 'v_salida': 8.0, 'unidad': 'V'}`. Se comprueba a mano: 12 × 2000 / (1000 + 2000) = 8.

## 4. Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|----|----------------|-------------------------------|-----------|---------|
|    |                |                               |           |         |