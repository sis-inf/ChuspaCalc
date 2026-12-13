# Pruebas manuales de rendimiento: GUI, CLI y cálculos pesados

## Objetivo y alcance

Validar manualmente los tiempos de arranque y respuesta de:

- Arranque GUI mediante `python -m chuspacalc.app`.
- Arranque CLI mediante `python -m chuspacalc`.
- Resolución de sistemas lineales de orden grande.
- Generación y visualización de tablas de verdad con muchas variables.
- Carga de archivos CSV extensos mediante `src/chuspacalc/io/csv_parser.py`.
- Responsividad de la interfaz durante operaciones pesadas.

### Fuera de alcance

- Pruebas automatizadas de carga.
- Benchmarking distribuido.
- Pruebas de servidores remotos o concurrencia.
- Optimización de memoria del sistema operativo.
- Comparaciones con equipos de diferentes generaciones.

## Entorno y precondiciones

- Python 3.10 o superior.
- PySide6 instalado.
- Dependencias del proyecto instaladas.
- Equipo con red y aplicaciones pesadas cerradas.
- Rama probada: `dev`.
- Terminal abierta en la raíz del repositorio.
- Cronómetro o medición por consola disponible.

Comandos:

```powershell
python --version
python -m pip show PySide6
python -m chuspacalc.app
python -m chuspacalc
```

La medición repetirá cada caso tres veces. Se debe registrar el promedio y el peor tiempo observado.

## Casos de prueba

### CALC-PERF-01

- **Tipo:** Válido
- **Escenario:** Tiempo de arranque de la GUI.
- **Datos de entrada concretos:**
  - Comando: `python -m chuspacalc.app`
  - Equipo sin procesos pesados adicionales.
  - Tiempo máximo aceptable: 5 segundos desde ejecutar hasta ver la ventana principal.
- **Pasos de ejecución numerados:**
  1. Cierre todas las ventanas de ChuspaCalc.
  2. Inicie el cronómetro.
  3. Ejecute `python -m chuspacalc.app`.
  4. Detenga el cronómetro cuando aparezca la ventana principal.
  5. Repita la medición tres veces.
- **Resultado esperado verificable:** La ventana aparece en menos de 5 segundos en las tres ejecuciones; el promedio es inferior a 4 segundos.

### CALC-PERF-02

- **Tipo:** Válido
- **Escenario:** Tiempo de arranque del CLI.
- **Datos de entrada concretos:**
  - Comando: `python -m chuspacalc`
  - Tiempo máximo aceptable: 3 segundos hasta mostrar el menú o respuesta inicial.
- **Pasos de ejecución numerados:**
  1. Abra una terminal nueva.
  2. Inicie el cronómetro.
  3. Ejecute `python -m chuspacalc`.
  4. Detenga la medición al mostrar el resultado inicial.
  5. Repita tres veces.
- **Resultado esperado verificable:** El CLI responde en menos de 3 segundos por ejecución y el promedio es inferior a 2 segundos.

### CALC-PERF-03

- **Tipo:** Borde
- **Escenario:** Sistema lineal grande 50 × 50.
- **Datos de entrada concretos:**
  - Matriz cuadrada de 50 filas y 50 columnas con valores enteros del 1 al 2500.
  - Vector independiente de 50 elementos con valores del 51 al 100.
  - Tiempo máximo aceptable: 10 segundos.
- **Pasos de ejecución numerados:**
  1. Abra la herramienta de sistemas lineales.
  2. Introduzca una matriz cuadrada de orden 50.
  3. Introduzca el vector independiente.
  4. Genere el sistema una vez medido el tiempo.
  5. Repita la ejecución tres veces.
- **Resultado esperado verificable:** El cálculo termina en menos de 10 segundos, devuelve una solución numérica o identifica claramente que no existe solución.

### CALC-PERF-04

- **Tipo:** Inválido
- **Escenario:** Sistema lineal excesivamente grande.
- **Datos de entrada concretos:**
  - Matriz 500 × 500.
  - Todos los elementos iguales a 1.
  - Vector independiente con el valor 1 en cada posición.
  - Tiempo máximo aceptable: 30 segundos.
- **Pasos de ejecución numerados:**
  1. Genere la matriz de 500 × 500.
  2. Inicie el cronómetro.
  3. Ingrese los datos en la herramienta correspondiente.
  4. Ejecute la resolución.
  5. Observe si la interfaz continúa respondiendo.
- **Resultado esperado verificable:** No excede 30 segundos, no consume toda la memoria y comunica el resultado, límite o error de forma controlada.

### CALC-PERF-05

- **Tipo:** Borde
- **Escenario:** Tabla de verdad con muchas variables.
- **Datos de entrada concretos:**
  - Fórmula booleana con 10 variables: `A10...`
  - Expresión exacta: `(A1 and A2) or (A3 and A4) or (A5 and A6) or (A7 and A8) or (A9 and A10)`
  - Filas esperadas: `2^10 = 1024`.
  - Tiempo máximo aceptable: 5 segundos.
- **Pasos de ejecución numerados:**
  1. Abra la herramienta de tablas de verdad.
  2. Introduzca la expresión exacta.
  3. Inicie el cronómetro.
  4. Genere la tabla.
  5. Cuente las filas y detenga la medición.
- **Resultado esperado verificable:** Se generan exactamente 1024 combinaciones en menos de 5 segundos sin congelar la interfaz.

### CALC-PERF-06

- **Tipo:** Inválido
- **Escenario:** Tabla de verdad con 20 variables.
- **Datos de entrada concretos:**
  - Número de variables: 20.
  - Filas esperadas: `1 048 576`.
  - Tiempo máximo aceptable: 30 segundos.
- **Pasos de ejecución numerados:**
  1. Seleccione 20 variables.
  2. Cree una expresión representativa.
  3. Inicie el cronómetro.
  4. Genere la tabla.
  5. Espere el resultado y registre memoria, respuesta y estado de la interfaz.
- **Resultado esperado verificable:** Debe finalizar de forma controlada en menos de 30 segundos o rechazar el tamaño con un mensaje claro; no debe bloquear ni cerrar la aplicación.

### CALC-PERF-07

- **Tipo:** Válido
- **Escenario:** Carga de CSV extenso.
- **Datos de entrada concretos:**
  - Archivo de 100 000 filas y 5 columnas.
  - Tamaño aproximado: 10 MB.
  - Filas válidas: 100 000.
  - Tiempo máximo aceptable: 10 segundos.
- **Pasos de ejecución numerados:**
  1. Genere el archivo con encabezado `id,nombre,valor1,valor2,valor3`.
  2. Cree filas numeradas desde `1` hasta `100000`.
  3. Ejecute:
     ```powershell
     python -c "from chuspacalc.io.csv_parser import parse_csv; import time; i=time.perf_counter(); r=parse_csv('csv-extenso.csv'); print(len(r), round(time.perf_counter()-i,3))"
     ```
  4. Repita el procedimiento tres veces.
- **Resultado esperado verificable:** Se cargan exactamente 100 000 registros en menos de 10 segundos y la memoria permanece dentro de un límite estable para el equipo.

### CALC-PERF-08

- **Tipo:** Borde
- **Escenario:** Comprobación de que la GUI no se congela con CSV grande.
- **Datos de entrada concretos:**
  - Archivo CSV: `csv-extenso.csv`.
  - 100 000 filas y 5 columnas.
  - Tiempo máximo para respuesta visible: 10 segundos.
- **Pasos de ejecución numerados:**
  1. Abra la aplicación GUI.
  2. Inicie la carga del CSV extenso.
  3. Observe si los controles responden al mover la ventana.
  4. Intente cambiar de pestaña o minimizar/restaurar.
  5. Cronometre desde la carga hasta el resultado.
- **Resultado esperado verificable:** La ventana sigue respondiendo o muestra una indicación de progreso; la carga termina en menos de 10 segundos sin el bloqueo permanente.

### CALC-PERF-09

- **Tipo:** Inválido
- **Escenario:** CSV con estructura dañada pero volumen grande.
- **Datos de entrada concretos:**
  - 50 000 filas.
  - Encabezados: `id,nombre,valor`.
  - Una fila dañada: `99999,registro_sin_valor`.
  - Tamaño aproximado: 5 MB.
- **Pasos de ejecución numerados:**
  1. Cree el CSV con 50 000 filas.
  2. Haga que una fila tenga solo dos campos.
  3. Inicie el cronómetro.
  4. Ejecute el parser.
  5. Capture el error y el tiempo.
- **Resultado esperado verificable:** Se rechaza con `ValueError` identificando la fila y se devuelve la respuesta en menos de 5 segundos.

### CALC-PERF-10

- **Tipo:** Borde
- **Escenario:** Prueba repetida de respuesta de cálculo pequeño.
- **Datos de entrada concretos:**
  - 100 operaciones consecutivas.
  - Operación válida: suma de `2 + 3`.
  - Tiempo máximo por operación: 1 segundo.
- **Pasos de ejecución numerados:**
  1. Ejecute 100 cálculos pequeños mediante la interfaz o el módulo disponible.
  2. Registre el tiempo total.
  3. Divida el total entre 100.
  4. Repita el ejercicio tres veces.
- **Resultado esperado verificable:** Cada operación responde en menos de 1 segundo y el promedio no supera 250 ms.

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-PERF-01 | | | | |
| CALC-PERF-02 | | | | |
| CALC-PERF-03 | | | | |
| CALC-PERF-04 | | | | |
| CALC-PERF-05 | | | | |
| CALC-PERF-06 | | | | |
| CALC-PERF-07 | | | | |
| CALC-PERF-08 | | | | |
| CALC-PERF-09 | | | | |
| CALC-PERF-10 | | | | |