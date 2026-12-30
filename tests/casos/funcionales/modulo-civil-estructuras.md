# Plan de pruebas manuales — Módulo civil: vigas, cargas y esfuerzo axial

> **Issue:** #2340 · **Rama probada:** `dev` (los resultados esperados se verificaron contra `upstream/dev` en el commit `8f6da89`) · **Tipo:** plan de pruebas manuales

## 1. Objetivo y alcance

**Objetivo.** Verificar manualmente que las funciones de cálculo estructural del módulo civil devuelven los resultados analíticos correctos y rechazan los datos inválidos con un `ErrorValidacion` claro.

**Funcionalidades cubiertas** (carpeta `src/chuspacalc/modulos/civil/`):

| Archivo | Función | Qué calcula |
|---|---|---|
| `viga.py` | `calcular_reacciones(longitud, carga, posicion=None)` | Reacciones `Ra` y `Rb` (kN) de una viga simplemente apoyada: carga puntual si se indica `posicion`; carga distribuida uniforme, expresada como carga total, si no. |
| `reacciones_viga.py` | `calcular_reacciones_carga_central(carga, longitud)` | Reacciones con carga puntual central (mitad de la carga en cada apoyo). |
| `carga_distribuida.py` | `calcular_reacciones_carga_parcial(longitud_viga, carga_por_metro, inicio_carga, fin_carga)` | Reacciones, resultante y posición de la resultante de una carga uniforme sobre un tramo. |
| `reacciones_carga_distribuida.py` | `calcular_reacciones_carga_distribuida(carga_distribuida, longitud)` | Reacciones con carga uniforme por metro en toda la viga. |
| `momento_flector.py` | `calcular_momento_max(longitud, carga, tipo_carga)` | Momento flector máximo y su posición. |
| `deflexion_viga.py` | `calcular_deflexion_max(longitud, carga, modulo_elasticidad, inercia, tipo_carga)` | Deflexión máxima (mm) y su posición. |
| `esfuerzo_axial.py` | `calcular_esfuerzo_axial(fuerza, area)` | Esfuerzo normal (Pa). |
| `rigidez_axial.py` | `calcular_rigidez_axial(elasticidad, area, longitud)` | Rigidez axial E·A/L (N/m). |

**Fuera de alcance**

- La interfaz gráfica y el CLI. Estas funciones no tienen una herramienta propia: el menú Carrera → Ingeniería Civil y el CLI solo exponen *Carga Crítica de Euler*, *Combinación de cargas* y *Diseño Vial*, y el CLI no permite pasar parámetros a las herramientas. Por eso las pruebas se ejecutan llamando a las funciones con `python -c`.
- Otros módulos civiles: `area_seccion.py`, `columna_pandeo.py`, `combinacion_cargas.py`, `diseno_vial.py`, `terreno.py`, `volumen_excavacion.py`, `rigidez_axial` con rangos extremos (desbordes) y los archivos `herramienta_*.py`.
- Pruebas de rendimiento y de desbordes numéricos.

**Unidades.** El código no etiqueta todas las unidades. En este plan se usa el sistema SI: longitudes en m, fuerzas en N (kN en `viga.py`, que lo indica en su resultado), módulos de elasticidad en Pa, inercia en m⁴ y áreas en m². Con esas unidades la deflexión resulta en mm, como indica `calcular_deflexion_max`.

**Atención con la carga distribuida.** En `viga.py` se ingresa la carga **total** (kN); en `reacciones_carga_distribuida.py`, la carga **por metro** (N/m), que la función multiplica por la longitud. Una confusión entre ambas es un error frecuente del tester.

## 2. Entorno y precondiciones

| Requisito | Detalle |
|---|---|
| Sistema | Windows, Linux o macOS |
| Python | 3.10 o superior |
| Rama | `dev` actualizada (`git fetch` y `git checkout dev`) |
| Dependencias | PySide6 instalado y el paquete `chuspacalc` instalado en el mismo entorno con el que se abre la aplicación |
| Arranque GUI | `python -m chuspacalc.app` (no se usa en esta suite) |
| Arranque CLI | `python -m chuspacalc` (no se usa en esta suite) |
| Directorio de trabajo | Raíz del repositorio |

**Preparación de la consola.** En PowerShell, ejecuta una vez por sesión, para que los símbolos (como `kN·m`) se vean bien:

```powershell
$env:PYTHONIOENCODING = "utf-8"
```

**Cómo ejecutar los casos.** Cada caso incluye un comando `python -c "..."` listo para copiar. Los comandos usan comillas dobles por fuera y comillas simples por dentro, y funcionan en PowerShell. Para los casos inválidos, el resultado esperado es que el comando termine con un *traceback* cuya última línea acaba en `ErrorValidacion: <mensaje>`.

**Tolerancia.** Los valores numéricos se comparan con una diferencia menor que 1e-9. Si la salida muestra más decimales (por ejemplo `0.4000000000000001`), se considera correcta.

## 3. Casos de prueba

La suite tiene 22 casos: 12 válidos, 3 de borde y 7 inválidos.

### Casos válidos

#### CALC-CIV1-01 — Reacciones con carga puntual excéntrica

- **Tipo:** Válido
- **Escenario:** Viga de 6 m con una carga puntual de 12 kN a 2 m del apoyo A.
- **Datos de entrada:** longitud = 6, carga = 12, posición = 2.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(6, 12, 2))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'Ra': 8.0, 'Rb': 4.0, 'unidad': 'kN'}`. Cálculo analítico: Rb = 12·2/6 = 4 kN y Ra = 12 − 4 = 8 kN.

#### CALC-CIV1-02 — Reacciones con carga distribuida uniforme (carga total)

- **Tipo:** Válido
- **Escenario:** Viga de 8 m con una carga distribuida uniforme de 20 kN en total.
- **Datos de entrada:** longitud = 8, carga = 20, sin posición.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(8, 20))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'Ra': 10.0, 'Rb': 10.0, 'unidad': 'kN'}`. Cálculo analítico: Ra = Rb = 20/2 = 10 kN.

#### CALC-CIV1-03 — Reacciones con carga puntual central

- **Tipo:** Válido
- **Escenario:** Viga de 5 m con una carga puntual de 30 kN en el centro.
- **Datos de entrada:** carga = 30, longitud = 5.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.reacciones_viga import calcular_reacciones_carga_central; print(calcular_reacciones_carga_central(30, 5))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `(15.0, 15.0)`. Cálculo analítico: 30/2 = 15 en cada apoyo (la longitud no influye en el resultado).

#### CALC-CIV1-04 — Reacciones con carga distribuida parcial

- **Tipo:** Válido
- **Escenario:** Viga de 10 m con una carga de 5 kN/m aplicada entre 2 m y 6 m.
- **Datos de entrada:** longitud_viga = 10, carga_por_metro = 5, inicio_carga = 2, fin_carga = 6.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.carga_distribuida import calcular_reacciones_carga_parcial; print(calcular_reacciones_carga_parcial(10, 5, 2, 6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'reaccion_izquierda': 12.0, 'reaccion_derecha': 8.0, 'resultante': 20.0, 'posicion_resultante': 4.0}`. Cálculo analítico: resultante = 5·4 = 20; posición = (2+6)/2 = 4; reacción derecha = 20·4/10 = 8; reacción izquierda = 20 − 8 = 12.

#### CALC-CIV1-05 — Reacciones con carga uniforme por metro

- **Tipo:** Válido
- **Escenario:** Viga de 6 m con una carga uniforme de 2000 N/m.
- **Datos de entrada:** carga_distribuida = 2000, longitud = 6.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.reacciones_carga_distribuida import calcular_reacciones_carga_distribuida; print(calcular_reacciones_carga_distribuida(2000, 6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `(6000.0, 6000.0)`. Cálculo analítico: carga total = 2000·6 = 12000 N; cada reacción = 6000 N.

#### CALC-CIV1-06 — Momento flector máximo con carga puntual central

- **Tipo:** Válido
- **Escenario:** Viga de 6 m con una carga puntual central de 12 kN.
- **Datos de entrada:** longitud = 6, carga = 12, tipo_carga = `puntual_central` (valor por defecto).
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.momento_flector import calcular_momento_max; print(calcular_momento_max(6, 12))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'momento_max': 18.0, 'posicion': 3.0, 'unidad': 'kN·m'}`. Cálculo analítico: Mmax = P·L/4 = 12·6/4 = 18 kN·m, en el centro (3 m).

#### CALC-CIV1-07 — Momento flector máximo con carga distribuida

- **Tipo:** Válido
- **Escenario:** Viga de 8 m con una carga distribuida de 5 kN/m.
- **Datos de entrada:** longitud = 8, carga = 5, tipo_carga = `distribuida`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.momento_flector import calcular_momento_max; print(calcular_momento_max(8, 5, 'distribuida'))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'momento_max': 40.0, 'posicion': 4.0, 'unidad': 'kN·m'}`. Cálculo analítico: Mmax = w·L²/8 = 5·64/8 = 40 kN·m, en el centro (4 m).

#### CALC-CIV1-08 — Deflexión máxima con carga puntual central

- **Tipo:** Válido
- **Escenario:** Viga de acero de 2 m con una carga puntual central de 48 000 N.
- **Datos de entrada:** longitud = 2, carga = 48000, E = 200e9 Pa, I = 1e-4 m⁴, tipo_carga = `puntual_central`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.deflexion_viga import calcular_deflexion_max; print(calcular_deflexion_max(2, 48000, 200e9, 1e-4))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'deflexion_max': 0.4, 'posicion': 1.0}`, con `deflexion_max` ≈ 0.4 mm. Cálculo analítico: δ = P·L³/(48·E·I) = 48000·8/(48·2·10⁷) = 0,0004 m = 0,4 mm.

#### CALC-CIV1-09 — Deflexión máxima con carga distribuida

- **Tipo:** Válido
- **Escenario:** Viga de acero de 4 m con una carga distribuida de 3000 N/m.
- **Datos de entrada:** longitud = 4, carga = 3000, E = 200e9 Pa, I = 1e-4 m⁴, tipo_carga = `distribuida`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.deflexion_viga import calcular_deflexion_max; print(calcular_deflexion_max(4, 3000, 200e9, 1e-4, 'distribuida'))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'deflexion_max': 0.5, 'posicion': 2.0}`, con `deflexion_max` ≈ 0.5 mm. Cálculo analítico: δ = 5·w·L⁴/(384·E·I) = 5·3000·256/(384·2·10⁷) = 0,0005 m = 0,5 mm.

#### CALC-CIV1-10 — Esfuerzo axial de tracción

- **Tipo:** Válido
- **Escenario:** Barra sometida a una fuerza de tracción de 50 000 N con un área de 0,002 m².
- **Datos de entrada:** fuerza = 50000, área = 0.002.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.esfuerzo_axial import calcular_esfuerzo_axial; print(calcular_esfuerzo_axial(50000, 0.002))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `25000000.0` Pa. Cálculo analítico: σ = F/A = 50000/0,002 = 2,5·10⁷ Pa (25 MPa).

#### CALC-CIV1-11 — Esfuerzo axial de compresión

- **Tipo:** Válido
- **Escenario:** La misma barra, con una fuerza de compresión (negativa) de 50 000 N.
- **Datos de entrada:** fuerza = −50000, área = 0.002.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.esfuerzo_axial import calcular_esfuerzo_axial; print(calcular_esfuerzo_axial(-50000, 0.002))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `-25000000.0` Pa. Cálculo analítico: σ = −50000/0,002 = −2,5·10⁷ Pa; el signo negativo indica compresión.

#### CALC-CIV1-12 — Rigidez axial

- **Tipo:** Válido
- **Escenario:** Barra de acero de 4 m con área de 0,002 m².
- **Datos de entrada:** elasticidad = 200e9 Pa, área = 0.002, longitud = 4.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.rigidez_axial import calcular_rigidez_axial; print(calcular_rigidez_axial(200e9, 0.002, 4))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `100000000.0` N/m. Cálculo analítico: k = E·A/L = 200·10⁹·0,002/4 = 10⁸ N/m.

### Casos borde

#### CALC-CIV1-13 — Carga puntual sobre el apoyo A

- **Tipo:** Borde
- **Escenario:** La carga se aplica exactamente en la posición 0 (apoyo A).
- **Datos de entrada:** longitud = 6, carga = 12, posición = 0.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(6, 12, 0))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'Ra': 12.0, 'Rb': 0.0, 'unidad': 'kN'}`. El apoyo A soporta toda la carga y el apoyo B, nada. La posición 0 es válida porque el intervalo es cerrado.

#### CALC-CIV1-14 — Carga puntual sobre el apoyo B

- **Tipo:** Borde
- **Escenario:** La carga se aplica exactamente en la posición igual a la longitud (apoyo B).
- **Datos de entrada:** longitud = 6, carga = 12, posición = 6.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(6, 12, 6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'Ra': 0.0, 'Rb': 12.0, 'unidad': 'kN'}`. El apoyo B soporta toda la carga.

#### CALC-CIV1-15 — Longitud mínima de la viga

- **Tipo:** Borde
- **Escenario:** Viga de longitud muy pequeña (1 mm) con carga distribuida.
- **Datos de entrada:** longitud = 0.001, carga = 10, sin posición.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(0.001, 10))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'Ra': 5.0, 'Rb': 5.0, 'unidad': 'kN'}`. La función acepta cualquier longitud mayor que cero.

### Casos inválidos

#### CALC-CIV1-16 — Longitud igual a cero

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular las reacciones de una viga de longitud 0.
- **Datos de entrada:** longitud = 0, carga = 10.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(0, 10))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: La longitud debe ser mayor que 0. Valor recibido: 0.0`.

#### CALC-CIV1-17 — Longitud negativa en carga uniforme por metro

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular reacciones con una longitud negativa.
- **Datos de entrada:** carga_distribuida = 2000, longitud = −5.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.reacciones_carga_distribuida import calcular_reacciones_carga_distribuida; print(calcular_reacciones_carga_distribuida(2000, -5))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: La longitud debe ser mayor que cero.`

#### CALC-CIV1-18 — Área igual a cero en el esfuerzo axial

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular el esfuerzo con un área nula.
- **Datos de entrada:** fuerza = 1000, área = 0.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.esfuerzo_axial import calcular_esfuerzo_axial; print(calcular_esfuerzo_axial(1000, 0))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: El valor de 'area' debe ser mayor que cero (valor recibido: 0.0).`

#### CALC-CIV1-19 — Módulo de elasticidad igual a cero en la rigidez axial

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular la rigidez con un módulo de elasticidad nulo.
- **Datos de entrada:** elasticidad = 0, área = 0.002, longitud = 4.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.rigidez_axial import calcular_rigidez_axial; print(calcular_rigidez_axial(0, 0.002, 4))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: elasticidad debe ser positivo y finito.`

#### CALC-CIV1-20 — Módulo de elasticidad negativo en la deflexión

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular la deflexión con E negativo.
- **Datos de entrada:** longitud = 2, carga = 48000, E = −1, I = 1e-4.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.deflexion_viga import calcular_deflexion_max; print(calcular_deflexion_max(2, 48000, -1, 1e-4))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: La rigidez a flexión debe ser positiva (E e I deben ser mayores que cero)`.

#### CALC-CIV1-21 — Posición de la carga fuera de la viga

- **Tipo:** Inválido
- **Escenario:** La carga puntual se ubica a 7 m en una viga de 6 m.
- **Datos de entrada:** longitud = 6, carga = 12, posición = 7.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(6, 12, 7))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: La posición debe estar en el intervalo [0, 6.0]. Valor recibido: 7.0`.

#### CALC-CIV1-22 — Tipo de carga no soportado

- **Tipo:** Inválido
- **Escenario:** Se pide el momento máximo con un tipo de carga que no existe.
- **Datos de entrada:** longitud = 6, carga = 12, tipo_carga = `triangular`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.momento_flector import calcular_momento_max; print(calcular_momento_max(6, 12, 'triangular'))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: El tipo de carga debe ser 'puntual_central' o 'distribuida'`.

## 4. Plantilla de registro de resultados

Copia esta tabla en el informe de ejecución (`tests/reportes/ejecucion-modulo-civil-estructuras.md`) y complétala caso por caso.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-CIV1-01 | | | | |
| CALC-CIV1-02 | | | | |
| CALC-CIV1-03 | | | | |
| CALC-CIV1-04 | | | | |
| CALC-CIV1-05 | | | | |
| CALC-CIV1-06 | | | | |
| CALC-CIV1-07 | | | | |
| CALC-CIV1-08 | | | | |
| CALC-CIV1-09 | | | | |
| CALC-CIV1-10 | | | | |
| CALC-CIV1-11 | | | | |
| CALC-CIV1-12 | | | | |
| CALC-CIV1-13 | | | | |
| CALC-CIV1-14 | | | | |
| CALC-CIV1-15 | | | | |
| CALC-CIV1-16 | | | | |
| CALC-CIV1-17 | | | | |
| CALC-CIV1-18 | | | | |
| CALC-CIV1-19 | | | | |
| CALC-CIV1-20 | | | | |
| CALC-CIV1-21 | | | | |
| CALC-CIV1-22 | | | | |