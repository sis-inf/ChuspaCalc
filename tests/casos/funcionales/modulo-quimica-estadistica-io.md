# Plan de pruebas manuales — Química, estadística e investigación operativa

> **Issue:** #2349 · **Rama probada:** `dev` (los resultados se verificaron ejecutando las funciones de la capa de cálculo contra `dev` en el commit `9fc407c`) · **Tipo:** plan de pruebas manuales

## 1. Objetivo y alcance

**Objetivo.** Verificar manualmente que las fórmulas de química, las medidas estadísticas y el punto de equilibrio calculan resultados correctos y rechazan los datos inválidos con un mensaje claro.

**Funcionalidades cubiertas:**

| Archivo | Qué cubre | Canal de prueba |
|---|---|---|
| `quimica/molaridad.py` | Molaridad (moles / volumen en litros) | Capa de cálculo |
| `quimica/dilucion.py` | Concentración final tras una dilución | Capa de cálculo |
| `quimica/ley_boyle.py` | Volumen final de un gas (Boyle) | Capa de cálculo |
| `quimica/ley_charles.py` | Volumen final de un gas (Charles, temperaturas en kelvin) | Capa de cálculo |
| `quimica/calorimetria.py` | Calor intercambiado Q = m·c·ΔT | Capa de cálculo |
| `quimica/poh.py` | pOH a partir de la concentración de OH⁻ | Capa de cálculo |
| `quimica/rendimiento_porcentual.py` | Rendimiento porcentual de una reacción | Capa de cálculo |
| `estadistica/mediana.py`, `moda.py`, `media_ponderada.py`, `varianza_poblacional.py` | Mediana, moda, media ponderada y varianza poblacional | Capa de cálculo |
| `investigacion_operativa/punto_equilibrio.py` | Punto de equilibrio | Capa de cálculo |

### Fuera del alcance

- `quimica/concentracion_ppm.py`, `calor_especifico.py`, `numero_particulas.py` y `porcentaje_masa.py`.
- `estadistica/rango.py` y `rango_estadistico.py`.
- Interfaz gráfica: al planificar no existe ninguna herramienta `herramienta_*` en estas tres carpetas, por lo que no hay pantallas que probar.
- Pruebas automatizadas, de rendimiento o de estrés, y modificar código de producción.
- Exactitud numérica más allá de los valores indicados en cada caso.

### Línea base analizada

Al planificar se ejecutaron las funciones contra `dev` (commit `9fc407c`), sin abrir la GUI. Cada caso indica el **resultado esperado**, que es el obtenido en esa ejecución. Si el ejecutor observa otro resultado, debe registrar `Falla` y abrir un bug.

**Tipos de excepción.** No todos los módulos lanzan la misma. `molaridad` y `punto_equilibrio` lanzan `ErrorValidacion`; el resto lanza `ValueError` o `TypeError`. Esto es el comportamiento vigente: el ejecutor no debe marcar `Falla` por ese motivo.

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

6. Los casos se ejecutan desde la raíz del repositorio, con el entorno activo, con comandos `python -c` como este:

```bash
python -c "from chuspacalc.modulos.quimica.molaridad import calcular_molaridad as f; print(f(2, 4))"
```

**Convenciones.**

- En los casos con error, el comando termina con un *traceback*. La última línea indica el tipo de excepción y el mensaje.
- Registrar el resultado exacto observado, no solo "pasa" o "falla".
- Los valores flotantes se comparan tal como los imprime Python.
- Las excepciones `ErrorValidacion` se imprimen con su nombre completo (`chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion`); `ValueError` y `TypeError` se imprimen solo con su nombre.

## 3. Casos de prueba

### CALC-QEI-01

- **Tipo:** Válido
- **Escenario:** Molaridad de 2 mol en 4 L.
- **Datos de entrada:** `moles = 2`, `volumen_litros = 4`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.molaridad import calcular_molaridad as f; print(f(2, 4))"`.
  3. Comparar la salida.
- **Resultado esperado:** `0.5`

### CALC-QEI-02

- **Tipo:** Borde
- **Escenario:** Molaridad con cero moles (valor mínimo permitido).
- **Datos de entrada:** `moles = 0`, `volumen_litros = 1`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.molaridad import calcular_molaridad as f; print(f(0, 1))"`.
  3. Comparar la salida.
- **Resultado esperado:** `0.0`

### CALC-QEI-03

- **Tipo:** Inválido
- **Escenario:** Molaridad con volumen cero.
- **Datos de entrada:** `moles = 1`, `volumen_litros = 0`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.molaridad import calcular_molaridad as f; print(f(1, 0))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: El volumen debe ser mayor que cero.`

### CALC-QEI-04

- **Tipo:** Válido
- **Escenario:** Dilución de 2 de concentración y 1 de volumen inicial hasta un volumen final de 4.
- **Datos de entrada:** `concentracion_inicial = 2`, `volumen_inicial = 1`, `volumen_final = 4`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.dilucion import calcular_concentracion_diluida as f; print(f(2, 1, 4))"`.
  3. Comparar la salida.
- **Resultado esperado:** `0.5`

### CALC-QEI-05

- **Tipo:** Inválido
- **Escenario:** Dilución con volumen final menor que el inicial.
- **Datos de entrada:** `concentracion_inicial = 2`, `volumen_inicial = 4`, `volumen_final = 1`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.dilucion import calcular_concentracion_diluida as f; print(f(2, 4, 1))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `ValueError: El volumen final no puede ser menor que el volumen inicial.`

### CALC-QEI-06

- **Tipo:** Válido
- **Escenario:** Ley de Boyle: la presión baja de 2 a 1 con volumen inicial 3.
- **Datos de entrada:** `presion_inicial = 2`, `volumen_inicial = 3`, `presion_final = 1`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.ley_boyle import calcular_volumen_boyle as f; print(f(2, 3, 1))"`.
  3. Comparar la salida.
- **Resultado esperado:** `6.0`

### CALC-QEI-07

- **Tipo:** Inválido
- **Escenario:** Ley de Boyle con presión final cero.
- **Datos de entrada:** `presion_inicial = 2`, `volumen_inicial = 3`, `presion_final = 0`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.ley_boyle import calcular_volumen_boyle as f; print(f(2, 3, 0))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `ValueError: Las presiones y el volumen deben ser positivos.`

### CALC-QEI-08

- **Tipo:** Válido
- **Escenario:** Ley de Charles: la temperatura sube de 300 K a 600 K con volumen inicial 2.
- **Datos de entrada:** `volumen_inicial = 2`, `temperatura_inicial = 300`, `temperatura_final = 600`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.ley_charles import calcular_volumen_charles as f; print(f(2, 300, 600))"`.
  3. Comparar la salida.
- **Resultado esperado:** `4.0`

### CALC-QEI-09

- **Tipo:** Inválido
- **Escenario:** Ley de Charles con temperatura inicial de 0 K.
- **Datos de entrada:** `volumen_inicial = 2`, `temperatura_inicial = 0`, `temperatura_final = 600`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.ley_charles import calcular_volumen_charles as f; print(f(2, 0, 600))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `ValueError: Los volúmenes y temperaturas deben ser positivos.`

### CALC-QEI-10

- **Tipo:** Válido
- **Escenario:** Calor absorbido por 50 de masa, calor específico 4 y variación de 5.
- **Datos de entrada:** `masa = 50`, `calor_especifico = 4`, `cambio_temperatura = 5`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.calorimetria import calcular_calor as f; print(f(50, 4, 5))"`.
  3. Comparar la salida.
- **Resultado esperado:** `1000.0`

### CALC-QEI-11

- **Tipo:** Borde
- **Escenario:** Calorimetría sin variación de temperatura.
- **Datos de entrada:** `masa = 50`, `calor_especifico = 4`, `cambio_temperatura = 0`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.calorimetria import calcular_calor as f; print(f(50, 4, 0))"`.
  3. Comparar la salida.
- **Resultado esperado:** `0.0`

### CALC-QEI-12

- **Tipo:** Válido
- **Escenario:** pOH de una solución con [OH⁻] = 0.001 mol/L.
- **Datos de entrada:** `concentracion_oh = 0.001`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.poh import calcular_poh as f; print(f(0.001))"`.
  3. Comparar la salida.
- **Resultado esperado:** `3.0`

### CALC-QEI-13

- **Tipo:** Borde
- **Escenario:** pOH con [OH⁻] = 1 mol/L.
- **Datos de entrada:** `concentracion_oh = 1`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.poh import calcular_poh as f; print(f(1))"`.
  3. Comparar la salida.
- **Resultado esperado:** `-0.0` (cero negativo; es numéricamente igual a `0.0`).

### CALC-QEI-14

- **Tipo:** Inválido
- **Escenario:** pOH con concentración cero.
- **Datos de entrada:** `concentracion_oh = 0`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.poh import calcular_poh as f; print(f(0))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `ValueError: La concentración debe ser positiva y mayor que cero.`

### CALC-QEI-15

- **Tipo:** Válido
- **Escenario:** Rendimiento de 45 obtenidos sobre 50 teóricos.
- **Datos de entrada:** `rendimiento_real = 45`, `rendimiento_teorico = 50`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.rendimiento_porcentual import calcular_rendimiento_porcentual as f; print(f(45, 50))"`.
  3. Comparar la salida.
- **Resultado esperado:** `90.0`

### CALC-QEI-16

- **Tipo:** Inválido
- **Escenario:** Rendimiento con rendimiento teórico cero.
- **Datos de entrada:** `rendimiento_real = 45`, `rendimiento_teorico = 0`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.quimica.rendimiento_porcentual import calcular_rendimiento_porcentual as f; print(f(45, 0))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `ValueError: El rendimiento teórico debe ser mayor que cero.`

### CALC-QEI-17

- **Tipo:** Válido
- **Escenario:** Mediana de una lista de cantidad impar, sin ordenar.
- **Datos de entrada:** `datos = [3, 1, 2]`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.mediana import calcular_mediana as f; print(f([3, 1, 2]))"`.
  3. Comparar la salida.
- **Resultado esperado:** `2`

### CALC-QEI-18

- **Tipo:** Borde
- **Escenario:** Mediana de una lista de cantidad par (promedio de los dos centrales).
- **Datos de entrada:** `datos = [4, 1, 3, 2]`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.mediana import calcular_mediana as f; print(f([4, 1, 3, 2]))"`.
  3. Comparar la salida.
- **Resultado esperado:** `2.5`

### CALC-QEI-19

- **Tipo:** Inválido
- **Escenario:** Mediana de una lista vacía.
- **Datos de entrada:** `datos = []`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.mediana import calcular_mediana as f; print(f([]))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `ValueError: La lista de datos no puede estar vacía.`

### CALC-QEI-20

- **Tipo:** Válido
- **Escenario:** Moda con un único valor más frecuente.
- **Datos de entrada:** `datos = [1, 2, 2, 3]`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.moda import calcular_moda as f; print(f([1, 2, 2, 3]))"`.
  3. Comparar la salida.
- **Resultado esperado:** `[2]`

### CALC-QEI-21

- **Tipo:** Borde
- **Escenario:** Moda con dos valores igualmente frecuentes (bimodal).
- **Datos de entrada:** `datos = [1, 1, 2, 2]`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.moda import calcular_moda as f; print(f([1, 1, 2, 2]))"`.
  3. Comparar la salida.
- **Resultado esperado:** `[1, 2]`

### CALC-QEI-22

- **Tipo:** Válido
- **Escenario:** Media ponderada de notas 80 y 90 con pesos 1 y 3.
- **Datos de entrada:** `valores = [80, 90]`, `pesos = [1, 3]`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.media_ponderada import calcular_media_ponderada as f; print(f([80, 90], [1, 3]))"`.
  3. Comparar la salida.
- **Resultado esperado:** `87.5`

### CALC-QEI-23

- **Tipo:** Inválido
- **Escenario:** Media ponderada con pesos que suman cero.
- **Datos de entrada:** `valores = [80, 90]`, `pesos = [0, 0]`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.media_ponderada import calcular_media_ponderada as f; print(f([80, 90], [0, 0]))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `ValueError: La suma de los pesos debe ser mayor que cero.`

### CALC-QEI-24

- **Tipo:** Válido
- **Escenario:** Varianza poblacional de un conjunto conocido.
- **Datos de entrada:** `datos = [2, 4, 4, 4, 5, 5, 7, 9]`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.varianza_poblacional import calcular_varianza_poblacional as f; print(f([2, 4, 4, 4, 5, 5, 7, 9]))"`.
  3. Comparar la salida.
- **Resultado esperado:** `4.0`

### CALC-QEI-25

- **Tipo:** Borde
- **Escenario:** Varianza de un solo dato.
- **Datos de entrada:** `datos = [5]`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.varianza_poblacional import calcular_varianza_poblacional as f; print(f([5]))"`.
  3. Comparar la salida.
- **Resultado esperado:** `0.0`

### CALC-QEI-26

- **Tipo:** Inválido
- **Escenario:** Varianza de una lista vacía.
- **Datos de entrada:** `datos = []`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.varianza_poblacional import calcular_varianza_poblacional as f; print(f([]))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `ValueError: La lista de datos no puede estar vacia.` (el mensaje no lleva tilde en «vacia»).

### CALC-QEI-27

- **Tipo:** Inválido
- **Escenario:** Varianza con un dato no numérico.
- **Datos de entrada:** `datos = [1, 'a']`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.estadistica.varianza_poblacional import calcular_varianza_poblacional as f; print(f([1, 'a']))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `TypeError: Todos los datos deben ser numericos.`

### CALC-QEI-28

- **Tipo:** Válido
- **Escenario:** Punto de equilibrio con costos fijos 1000, precio 15 y costo variable 5.
- **Datos de entrada:** `costos_fijos = 1000`, `precio_unitario = 15`, `costo_variable = 5`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.investigacion_operativa.punto_equilibrio import calcular_punto_equilibrio as f; print(f(1000, 15, 5))"`.
  3. Comparar la salida.
- **Resultado esperado:** `100.0`

### CALC-QEI-29

- **Tipo:** Inválido
- **Escenario:** Punto de equilibrio con precio igual al costo variable (margen cero).
- **Datos de entrada:** `costos_fijos = 1000`, `precio_unitario = 5`, `costo_variable = 5`
- **Pasos:**
  1. Abrir una terminal en la raíz del repositorio con el entorno activo.
  2. Ejecutar `python -c "from chuspacalc.modulos.investigacion_operativa.punto_equilibrio import calcular_punto_equilibrio as f; print(f(1000, 5, 5))"`.
  3. Leer la última línea del *traceback*.
- **Resultado esperado:** `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: El precio unitario debe ser mayor que el costo variable.`

## 4. Plantilla de registro de resultados

Copiar esta tabla en el informe de ejecución (`tests/reportes/ejecucion-modulo-quimica-estadistica-io.md`). Estado: `Pasa`, `Falla` o `Bloqueado`.

| ID | Resultado real | Estado | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-QEI-01 |  |  |  |  |
| CALC-QEI-02 |  |  |  |  |
| CALC-QEI-03 |  |  |  |  |
| CALC-QEI-04 |  |  |  |  |
| CALC-QEI-05 |  |  |  |  |
| CALC-QEI-06 |  |  |  |  |
| CALC-QEI-07 |  |  |  |  |
| CALC-QEI-08 |  |  |  |  |
| CALC-QEI-09 |  |  |  |  |
| CALC-QEI-10 |  |  |  |  |
| CALC-QEI-11 |  |  |  |  |
| CALC-QEI-12 |  |  |  |  |
| CALC-QEI-13 |  |  |  |  |
| CALC-QEI-14 |  |  |  |  |
| CALC-QEI-15 |  |  |  |  |
| CALC-QEI-16 |  |  |  |  |
| CALC-QEI-17 |  |  |  |  |
| CALC-QEI-18 |  |  |  |  |
| CALC-QEI-19 |  |  |  |  |
| CALC-QEI-20 |  |  |  |  |
| CALC-QEI-21 |  |  |  |  |
| CALC-QEI-22 |  |  |  |  |
| CALC-QEI-23 |  |  |  |  |
| CALC-QEI-24 |  |  |  |  |
| CALC-QEI-25 |  |  |  |  |
| CALC-QEI-26 |  |  |  |  |
| CALC-QEI-27 |  |  |  |  |
| CALC-QEI-28 |  |  |  |  |
| CALC-QEI-29 |  |  |  |  |
