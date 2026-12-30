# Plan de pruebas manuales — Módulo eléctrico: potencia AC, trifásica y transformadores

> **Issue:** #2343 · **Rama:** `dev`

## 1. Objetivo y alcance

Verificar los resultados y la validación de datos de estas funcionalidades de `src/chuspacalc/modulos/`:

- `electrica/potencia.py`, `potencia_trifasica.py`, `correccion_fp.py`, `circuitos_rc_rl.py` y `transformadores.py`.
- `electricidad/reactancia_capacitiva.py`.
- Pantallas **Potencia Trifásica** (`herramienta_potencia_trifasica.py`) y **Conversión de unidades eléctricas** (`herramienta_conversion_electrica.py`), en **Carrera → Ingeniería Eléctrica**.

**Fuera de alcance:** las funciones envoltorio de `herramienta_correccion_fp.py` y `herramienta_circuitos_rc_rl.py` (sin pantalla; no se prueban por separado), otras herramientas eléctricas, rendimiento y desbordes numéricos.

**Notas sobre el código vigente**

- `potencia.py` no usa factor de potencia; las potencias reactiva y aparente se prueban con la función trifásica.
- FP = 0 es válido en potencia trifásica e inválido en corrección de FP.
- No hay frecuencia máxima definida; el borde usa una frecuencia muy baja.
- El CLI no permite pasar parámetros a las herramientas.

## 2. Entorno y precondiciones

- Python 3.10+, PySide6 y `chuspacalc` instalados en el mismo entorno.
- Rama `dev` actualizada; comandos desde la raíz del repositorio.
- GUI: `python -m chuspacalc.app`. CLI: `python -m chuspacalc`.
- En PowerShell: `$env:PYTHONIOENCODING = "utf-8"`.
- Tolerancia relativa para decimales: 1e-4.

## 3. Casos de prueba

### CALC-EL2-01 — Potencia con voltaje y corriente

- **Tipo:** Válido
- **Escenario:** Potencia con voltaje y corriente.
- **Datos de entrada:** `potencia_vi(220, 5)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia import potencia_vi; print(potencia_vi(220, 5))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `1100.0` W (220·5).

### CALC-EL2-02 — Potencia con corriente y resistencia

- **Tipo:** Válido
- **Escenario:** Potencia con corriente y resistencia.
- **Datos de entrada:** `potencia_ir(5, 44)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia import potencia_ir; print(potencia_ir(5, 44))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `1100.0` W (5²·44).

### CALC-EL2-03 — Potencia con voltaje y resistencia

- **Tipo:** Válido
- **Escenario:** Potencia con voltaje y resistencia.
- **Datos de entrada:** `potencia_vr(220, 44)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia import potencia_vr; print(potencia_vr(220, 44))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `1100.0` W (220²/44).

### CALC-EL2-04 — Potencia activa, reactiva y aparente en estrella

- **Tipo:** Válido
- **Escenario:** Potencia activa, reactiva y aparente en estrella.
- **Datos de entrada:** `calcular_potencia_trifasica(400, 10, 0.8)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia_trifasica import calcular_potencia_trifasica; print(calcular_potencia_trifasica(400, 10, 0.8))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** potencia_activa ≈ 5542.5626 W, potencia_reactiva ≈ 4156.9219 VAR, potencia_aparente ≈ 6928.2032 VA.

### CALC-EL2-05 — Las mismas entradas en triángulo

- **Tipo:** Válido
- **Escenario:** Las mismas entradas en triángulo.
- **Datos de entrada:** `calcular_potencia_trifasica(400, 10, 0.8, 'triangulo')`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia_trifasica import calcular_potencia_trifasica; print(calcular_potencia_trifasica(400, 10, 0.8, 'triangulo'))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** potencia_activa ≈ 5542.5626 W, potencia_reactiva ≈ 4156.9219 VAR, potencia_aparente ≈ 6928.2032 VA (igual que en estrella, con valores de línea).

### CALC-EL2-06 — Corrección de FP de 0,7 a 0,95 a 60 Hz

- **Tipo:** Válido
- **Escenario:** Corrección de FP de 0,7 a 0,95 a 60 Hz.
- **Datos de entrada:** `calcular_capacitancia_correccion(10000, 0.7, 0.95, 220)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.correccion_fp import calcular_capacitancia_correccion; print(calcular_capacitancia_correccion(10000, 0.7, 0.95, 220))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `0.00037899` F.

### CALC-EL2-07 — Constante de tiempo RC

- **Tipo:** Válido
- **Escenario:** Constante de tiempo RC.
- **Datos de entrada:** `calcular_constante_tiempo_rc(1000, 1e-6)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.circuitos_rc_rl import calcular_constante_tiempo_rc; print(calcular_constante_tiempo_rc(1000, 1e-6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `0.001` s (R·C).

### CALC-EL2-08 — Constante de tiempo RL

- **Tipo:** Válido
- **Escenario:** Constante de tiempo RL.
- **Datos de entrada:** `calcular_constante_tiempo_rl(10, 0.5)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.circuitos_rc_rl import calcular_constante_tiempo_rl; print(calcular_constante_tiempo_rl(10, 0.5))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `0.05` s (L/R).

### CALC-EL2-09 — Carga del capacitor tras una constante de tiempo

- **Tipo:** Válido
- **Escenario:** Carga del capacitor tras una constante de tiempo.
- **Datos de entrada:** `calcular_voltaje_carga_capacitor(12, 0.001, 0.001)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.circuitos_rc_rl import calcular_voltaje_carga_capacitor; print(calcular_voltaje_carga_capacitor(12, 0.001, 0.001))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `7.585447` V.

### CALC-EL2-10 — Análisis transitorio RL

- **Tipo:** Válido
- **Escenario:** Análisis transitorio RL.
- **Datos de entrada:** `analisis_transitorio('RL', 10, 0.5, 20)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.circuitos_rc_rl import analisis_transitorio; print(analisis_transitorio('RL', 10, 0.5, 20))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'tau': 0.05, 'energia_joules': 1.0, 'tiempo_estable': 0.25}`.

### CALC-EL2-11 — Relación de transformación 220/110 V y 1000 VA

- **Tipo:** Válido
- **Escenario:** Relación de transformación 220/110 V y 1000 VA.
- **Datos de entrada:** `calcular_transformador_monofasico(220, 110, 1000)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.transformadores import calcular_transformador_monofasico; print(calcular_transformador_monofasico(220, 110, 1000))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** relación `2.0`, corriente primaria ≈ `4.545455` A, secundaria ≈ `9.090909` A, unidad `A`.

### CALC-EL2-12 — Reactancia capacitiva a 60 Hz

- **Tipo:** Válido
- **Escenario:** Reactancia capacitiva a 60 Hz.
- **Datos de entrada:** `calcular_reactancia_capacitiva(60, 100e-6)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electricidad.reactancia_capacitiva import calcular_reactancia_capacitiva; print(calcular_reactancia_capacitiva(60, 100e-6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `26.525824` Ω.

### CALC-EL2-13 — Conversión de energía

- **Tipo:** Válido
- **Escenario:** Conversión de energía.
- **Datos de entrada:** `convertir_unidad(1, 'kWh', 'J', 'Energía')`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.herramienta_conversion_electrica import convertir_unidad; print(convertir_unidad(1, 'kWh', 'J', 'Energía'))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `3600000.0` J.

### CALC-EL2-14 — Factor de potencia igual a 1

- **Tipo:** Borde
- **Escenario:** Factor de potencia igual a 1.
- **Datos de entrada:** `calcular_potencia_trifasica(400, 10, 1)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia_trifasica import calcular_potencia_trifasica; print(calcular_potencia_trifasica(400, 10, 1))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** potencia_activa ≈ 6928.2032 W, potencia_reactiva ≈ 0 VAR, potencia_aparente ≈ 6928.2032 VA.

### CALC-EL2-15 — Factor de potencia igual a 0 en trifásica

- **Tipo:** Borde
- **Escenario:** Factor de potencia igual a 0 en trifásica.
- **Datos de entrada:** `calcular_potencia_trifasica(400, 10, 0)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia_trifasica import calcular_potencia_trifasica; print(calcular_potencia_trifasica(400, 10, 0))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** potencia_activa ≈ 0 W, potencia_reactiva ≈ 6928.2032 VAR, potencia_aparente ≈ 6928.2032 VA. El código lo acepta; en corrección de FP, en cambio, se rechaza.

### CALC-EL2-16 — Corrección hasta FP = 1

- **Tipo:** Borde
- **Escenario:** Corrección hasta FP = 1.
- **Datos de entrada:** `calcular_capacitancia_correccion(10000, 0.7, 1, 220)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.correccion_fp import calcular_capacitancia_correccion; print(calcular_capacitancia_correccion(10000, 0.7, 1, 220))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `0.00055913` F.

### CALC-EL2-17 — Frecuencia muy baja

- **Tipo:** Borde
- **Escenario:** Frecuencia muy baja.
- **Datos de entrada:** `calcular_reactancia_capacitiva(0.001, 100e-6)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electricidad.reactancia_capacitiva import calcular_reactancia_capacitiva; print(calcular_reactancia_capacitiva(0.001, 100e-6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `1591549.43` Ω.

### CALC-EL2-18 — Capacitor en el instante inicial

- **Tipo:** Borde
- **Escenario:** Capacitor en el instante inicial.
- **Datos de entrada:** `calcular_voltaje_carga_capacitor(12, 0, 0.001)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.circuitos_rc_rl import calcular_voltaje_carga_capacitor; print(calcular_voltaje_carga_capacitor(12, 0, 0.001))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `0.0` V.

### CALC-EL2-19 — Transformador de relación unitaria

- **Tipo:** Borde
- **Escenario:** Transformador de relación unitaria.
- **Datos de entrada:** `calcular_transformador_monofasico(220, 220, 1000)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.transformadores import calcular_transformador_monofasico; print(calcular_transformador_monofasico(220, 220, 1000))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** relación `1.0` y ambas corrientes ≈ `4.545455` A.

### CALC-EL2-20 — FP mayor que 1

- **Tipo:** Inválido
- **Escenario:** FP mayor que 1.
- **Datos de entrada:** `calcular_potencia_trifasica(400, 10, 1.2)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia_trifasica import calcular_potencia_trifasica; print(calcular_potencia_trifasica(400, 10, 1.2))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: factor_potencia debe estar entre 0 y 1 y ser finito`

### CALC-EL2-21 — FP negativo

- **Tipo:** Inválido
- **Escenario:** FP negativo.
- **Datos de entrada:** `calcular_potencia_trifasica(400, 10, -0.1)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia_trifasica import calcular_potencia_trifasica; print(calcular_potencia_trifasica(400, 10, -0.1))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: factor_potencia debe estar entre 0 y 1 y ser finito`

### CALC-EL2-22 — FP actual igual a 0 en la corrección

- **Tipo:** Inválido
- **Escenario:** FP actual igual a 0 en la corrección.
- **Datos de entrada:** `calcular_capacitancia_correccion(10000, 0, 0.95, 220)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.correccion_fp import calcular_capacitancia_correccion; print(calcular_capacitancia_correccion(10000, 0, 0.95, 220))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: fp_actual debe estar entre 0 y 1`

### CALC-EL2-23 — FP deseado mayor que 1

- **Tipo:** Inválido
- **Escenario:** FP deseado mayor que 1.
- **Datos de entrada:** `calcular_capacitancia_correccion(10000, 0.7, 1.1, 220)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.correccion_fp import calcular_capacitancia_correccion; print(calcular_capacitancia_correccion(10000, 0.7, 1.1, 220))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: fp_deseado debe estar entre 0 y 1`

### CALC-EL2-24 — FP deseado menor que el actual

- **Tipo:** Inválido
- **Escenario:** FP deseado menor que el actual.
- **Datos de entrada:** `calcular_capacitancia_correccion(10000, 0.9, 0.8, 220)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.correccion_fp import calcular_capacitancia_correccion; print(calcular_capacitancia_correccion(10000, 0.9, 0.8, 220))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: El factor de potencia deseado debe ser mayor al actual`

### CALC-EL2-25 — Frecuencia igual a 0

- **Tipo:** Inválido
- **Escenario:** Frecuencia igual a 0.
- **Datos de entrada:** `calcular_capacitancia_correccion(10000, 0.7, 0.95, 220, 0)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.correccion_fp import calcular_capacitancia_correccion; print(calcular_capacitancia_correccion(10000, 0.7, 0.95, 220, 0))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: La frecuencia debe ser positiva`

### CALC-EL2-26 — Frecuencia negativa

- **Tipo:** Inválido
- **Escenario:** Frecuencia negativa.
- **Datos de entrada:** `calcular_reactancia_capacitiva(-60, 100e-6)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electricidad.reactancia_capacitiva import calcular_reactancia_capacitiva; print(calcular_reactancia_capacitiva(-60, 100e-6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: La frecuencia y la capacitancia deben ser mayores que cero.`

### CALC-EL2-27 — Resistencia igual a 0

- **Tipo:** Inválido
- **Escenario:** Resistencia igual a 0.
- **Datos de entrada:** `calcular_constante_tiempo_rc(0, 1e-6)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.circuitos_rc_rl import calcular_constante_tiempo_rc; print(calcular_constante_tiempo_rc(0, 1e-6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: La resistencia debe ser mayor que 0`

### CALC-EL2-28 — Voltaje secundario igual a 0

- **Tipo:** Inválido
- **Escenario:** Voltaje secundario igual a 0.
- **Datos de entrada:** `calcular_transformador_monofasico(220, 0, 1000)`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.transformadores import calcular_transformador_monofasico; print(calcular_transformador_monofasico(220, 0, 1000))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: El valor de 'v_secundario' debe ser mayor que cero (valor recibido: 0.0).`

### CALC-EL2-29 — Tipo de conexión no soportado

- **Tipo:** Inválido
- **Escenario:** Tipo de conexión no soportado.
- **Datos de entrada:** `calcular_potencia_trifasica(400, 10, 0.8, 'delta')`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.electrica.potencia_trifasica import calcular_potencia_trifasica; print(calcular_potencia_trifasica(400, 10, 0.8, 'delta'))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** El comando termina con un traceback cuya última línea acaba en `ErrorValidacion: conexion debe ser 'estrella' o 'triangulo'`

### CALC-EL2-30 — GUI: potencia trifásica y limpieza

- **Tipo:** Válido
- **Escenario:** GUI: potencia trifásica y limpieza.
- **Datos de entrada:** Voltaje `400`, corriente `10`, FP `0.8`, conexión Estrella (Y).
- **Pasos:**
  1. Abre `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Eléctrica → Potencia Trifásica**.
  3. Escribe los datos y pulsa **Calcular**.
  4. Anota los resultados y pulsa **Limpiar**.
- **Resultado esperado:** Muestra `5542.5626`, `4156.9219` y `6928.2032`. Tras limpiar, los campos quedan vacíos y la conexión en Estrella (Y).

### CALC-EL2-31 — GUI: FP fuera de rango o vacío

- **Tipo:** Inválido
- **Escenario:** GUI: FP fuera de rango o vacío.
- **Datos de entrada:** Voltaje `400`, corriente `10`; FP (a) `1.2`, (b) vacío.
- **Pasos:**
  1. Abre `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Eléctrica → Potencia Trifásica**.
  3. Escribe los datos de (a) y pulsa **Calcular**.
  4. Borra el FP y pulsa **Calcular**.
- **Resultado esperado:** Sin resultados. (a) `Error: El valor de 'factor_potencia' no puede ser mayor que 1.0 (valor recibido: 1.2).` (b) `Error: El campo factor_potencia es obligatorio.`

### CALC-EL2-32 — GUI: conversión de potencia

- **Tipo:** Válido
- **Escenario:** GUI: conversión de potencia.
- **Datos de entrada:** Categoría Potencia, de `kW` a `HP`, valor `1`.
- **Pasos:**
  1. Abre `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Eléctrica → Conversión de unidades eléctricas**.
  3. Selecciona las unidades y escribe el valor.
  4. Pulsa **Convertir**.
- **Resultado esperado:** El resultado es `1.341022`.

### CALC-EL2-33 — CLI: listado y herramienta no ejecutable

- **Tipo:** Borde
- **Escenario:** CLI: listado y herramienta no ejecutable.
- **Datos de entrada:** Los dos comandos de los pasos.
- **Pasos:**
  1. Ejecuta `python -m chuspacalc listar --carrera electrica`.
  2. Ejecuta `python -m chuspacalc "Potencia Trifásica"`.
- **Resultado esperado:** El paso 1 incluye Conversión de unidades eléctricas y Potencia Trifásica. El paso 2 imprime la descripción de la herramienta (`Potencia Trifásica: Calcula la potencia activa, reactiva y aparente en sistemas trifásicos.`) con código de salida 0, porque la herramienta no tiene cálculo registrado en la CLI. No aparece ningún mensaje de «en construcción».

### CALC-EL2-34 — GUI: conversión con datos no válidos

- **Tipo:** Inválido
- **Escenario:** GUI: conversión con datos no válidos.
- **Datos de entrada:** Valor (a) `abc`, (b) vacío.
- **Pasos:**
  1. Abre `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Eléctrica → Conversión de unidades eléctricas**.
  3. Escribe `abc` y pulsa **Convertir**.
  4. Borra el valor y pulsa **Convertir**.
- **Resultado esperado:** Sin resultado. (a) `Error: «abc» no es un número válido.` (b) `Error: ingrese un valor numérico.`

## 4. Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-EL2-01 | | | | |
| CALC-EL2-02 | | | | |
| CALC-EL2-03 | | | | |
| CALC-EL2-04 | | | | |
| CALC-EL2-05 | | | | |
| CALC-EL2-06 | | | | |
| CALC-EL2-07 | | | | |
| CALC-EL2-08 | | | | |
| CALC-EL2-09 | | | | |
| CALC-EL2-10 | | | | |
| CALC-EL2-11 | | | | |
| CALC-EL2-12 | | | | |
| CALC-EL2-13 | | | | |
| CALC-EL2-14 | | | | |
| CALC-EL2-15 | | | | |
| CALC-EL2-16 | | | | |
| CALC-EL2-17 | | | | |
| CALC-EL2-18 | | | | |
| CALC-EL2-19 | | | | |
| CALC-EL2-20 | | | | |
| CALC-EL2-21 | | | | |
| CALC-EL2-22 | | | | |
| CALC-EL2-23 | | | | |
| CALC-EL2-24 | | | | |
| CALC-EL2-25 | | | | |
| CALC-EL2-26 | | | | |
| CALC-EL2-27 | | | | |
| CALC-EL2-28 | | | | |
| CALC-EL2-29 | | | | |
| CALC-EL2-30 | | | | |
| CALC-EL2-31 | | | | |
| CALC-EL2-32 | | | | |
| CALC-EL2-33 | | | | |
| CALC-EL2-34 | | | | |
