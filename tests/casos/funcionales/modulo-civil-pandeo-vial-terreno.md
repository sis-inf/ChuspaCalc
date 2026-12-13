# Plan de pruebas manuales — Módulo civil: pandeo, diseño vial y terreno

> **Issue:** #2341 · **Rama probada:** `dev` (los resultados esperados se verificaron contra `upstream/dev`) · **Tipo:** plan de pruebas manuales

## 1. Objetivo y alcance

**Objetivo.** Verificar manualmente que las herramientas y funciones civiles de pandeo de Euler, combinación de cargas, diseño vial, terreno, área de sección y volumen de excavación devuelven los resultados correctos y rechazan los datos inválidos con un mensaje claro.

**Funcionalidades cubiertas** (carpeta `src/chuspacalc/modulos/civil/`):

| Archivo | Función o herramienta | Cómo se prueba |
|---|---|---|
| `columna_pandeo.py` y `herramienta_columna_pandeo.py` | `calcular_carga_critica_euler`; pantalla **Carga Crítica de Euler** | Función y GUI |
| `combinacion_cargas.py` y `herramienta_combinacion_cargas.py` | `combinar_cargas_lrfd`, `combinar_cargas_asd`, `combinacion_servicio`; pantalla **Combinación de cargas** | Función y GUI |
| `diseno_vial.py` y `herramienta_diseno_vial.py` | `calcular_pendiente`, `calcular_peralte_curva`; pantalla **Diseño Vial** | Función y GUI |
| `terreno.py` | `volumen_areas_extremas` | Función |
| `area_seccion.py` | `area_perfil_i`, `momento_inercia_perfil_i`, `area_circular` | Función |
| `volumen_excavacion.py` | `calcular_volumen_excavacion` | Función |

**Ruta de la GUI.** Menú **Carrera → Ingeniería Civil** o menú **Herramientas**, y la herramienta correspondiente.

**Fuera de alcance**

- **Parámetros desde el CLI.** El CLI no permite pasar parámetros a las herramientas. El caso CALC-CIV2-21 documenta ese comportamiento, pero los cálculos se prueban con la GUI o con `python -c`.
- Otras funciones del módulo: `area_rectangular`, `area_circular_hueca`, `area_perfil_t`, `momento_inercia_rectangular` y `radio_giro` en `area_seccion.py`, y los demás archivos del módulo civil (vigas, cargas y esfuerzo axial, que cubre otro plan).
- Pruebas de rendimiento y de desbordes numéricos.

**Unidades.** El código no etiqueta todas las unidades. En este plan se usa el sistema SI: módulo de elasticidad en Pa, momento de inercia en m⁴, longitudes en m, áreas en m², volúmenes en m³ y cargas en kN (Euler devuelve N). El peralte se expresa como **fracción** (0,0860 equivale a 8,60 %), no como porcentaje. La pendiente sí se expresa en %.

## 2. Entorno y precondiciones

| Requisito | Detalle |
|---|---|
| Sistema | Windows, Linux o macOS |
| Python | 3.10 o superior |
| Rama | `dev` actualizada (`git fetch` y `git checkout dev`) |
| Dependencias | PySide6 instalado y el paquete `chuspacalc` instalado en el mismo entorno |
| Arranque GUI | `python -m chuspacalc.app` |
| Arranque CLI | `python -m chuspacalc` |
| Directorio de trabajo | Raíz del repositorio |

**Preparación de la consola.** En PowerShell, ejecuta una vez por sesión, para que los símbolos se vean bien:

```powershell
$env:PYTHONIOENCODING = "utf-8"
```

**Cómo ejecutar los casos**

- **Casos de función:** cada caso incluye un comando `python -c "..."` listo para copiar. Usan comillas dobles por fuera y simples por dentro, y funcionan en PowerShell. En los casos inválidos, el resultado esperado es que el comando termine con un *traceback* cuya última línea acaba en el mensaje indicado.
- **Casos de GUI:** abre la aplicación con `python -m chuspacalc.app`, entra en la herramienta indicada y escribe los datos en los campos tal como se indican.

**Tolerancia.** Los resultados con muchos decimales se comparan con una tolerancia relativa de 0,01 % (1e-4), salvo que el caso indique otro criterio.

## 3. Casos de prueba

La suite tiene 34 casos: 17 válidos, 6 de borde y 11 inválidos. El caso CALC-CIV2-34 está bloqueado.

### Casos válidos

#### CALC-CIV2-01 — Euler, columna biarticulada (K = 1,0)

- **Tipo:** Válido
- **Escenario:** Columna de acero de 4 m, biarticulada.
- **Datos de entrada:** E = 200e9 Pa, I = 1e-4 m⁴, L = 4 m, condición = `biarticulada`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.columna_pandeo import calcular_carga_critica_euler; print(calcular_carga_critica_euler(200e9, 1e-4, 4))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `12337005.5` N. Cálculo analítico: P = π²·E·I/(K·L)² = 9,8696·200·10⁹·10⁻⁴/16 = 1,2337·10⁷ N.

#### CALC-CIV2-02 — Euler, empotrada-libre (K = 2,0)

- **Tipo:** Válido
- **Escenario:** La misma columna, empotrada en un extremo y libre en el otro.
- **Datos de entrada:** E = 200e9, I = 1e-4, L = 4, condición = `empotrada-libre`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.columna_pandeo import calcular_carga_critica_euler; print(calcular_carga_critica_euler(200e9, 1e-4, 4, 'empotrada-libre'))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `3084251.4` N. Es la cuarta parte del caso 01, porque la longitud efectiva se duplica.

#### CALC-CIV2-03 — Euler, empotrada-empotrada (K = 0,5)

- **Tipo:** Válido
- **Escenario:** La misma columna, empotrada en ambos extremos.
- **Datos de entrada:** E = 200e9, I = 1e-4, L = 4, condición = `empotrada-empotrada`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.columna_pandeo import calcular_carga_critica_euler; print(calcular_carga_critica_euler(200e9, 1e-4, 4, 'empotrada-empotrada'))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `49348022.0` N. Es cuatro veces el caso 01, porque la longitud efectiva se reduce a la mitad.

#### CALC-CIV2-04 — Euler, empotrada-articulada (K = 0,7)

- **Tipo:** Válido
- **Escenario:** La misma columna, empotrada en un extremo y articulada en el otro.
- **Datos de entrada:** E = 200e9, I = 1e-4, L = 4, condición = `empotrada-articulada`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.columna_pandeo import calcular_carga_critica_euler; print(calcular_carga_critica_euler(200e9, 1e-4, 4, 'empotrada-articulada'))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `25177562.2` N. Es el resultado del caso 01 dividido entre 0,49.

#### CALC-CIV2-05 — Combinación de cargas LRFD

- **Tipo:** Válido
- **Escenario:** Carga muerta de 100 kN y carga viva de 50 kN, con los factores por defecto (1,2 y 1,6).
- **Datos de entrada:** carga_muerta = 100, carga_viva = 50.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.combinacion_cargas import combinar_cargas_lrfd; print(combinar_cargas_lrfd(100, 50))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `200.0`. Cálculo analítico: U = 1,2·100 + 1,6·50 = 200 kN.

#### CALC-CIV2-06 — Combinación de cargas ASD

- **Tipo:** Válido
- **Escenario:** Las mismas cargas, por el método ASD.
- **Datos de entrada:** carga_muerta = 100, carga_viva = 50.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.combinacion_cargas import combinar_cargas_asd; print(combinar_cargas_asd(100, 50))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `150.0`. Cálculo analítico: S = 100 + 50 = 150 kN.

#### CALC-CIV2-07 — Combinación de servicio con viento

- **Tipo:** Válido
- **Escenario:** Cargas de 100 y 50 kN, con un viento de 20 kN.
- **Datos de entrada:** carga_muerta = 100, carga_viva = 50, viento = 20.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.combinacion_cargas import combinacion_servicio; print(combinacion_servicio(100, 50, 20))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'basica': 150.0, 'viento_presion': 170.0, 'viento_succion': 130.0, 'critica': 170.0}`. Cálculo analítico: básica = 150; presión = 150 + 20 = 170; succión = 150 − 20 = 130; crítica = la de mayor magnitud (170).

#### CALC-CIV2-08 — Pendiente positiva

- **Tipo:** Válido
- **Escenario:** Tramo que sube 5 m en 200 m de distancia horizontal.
- **Datos de entrada:** elevación inicial = 100, elevación final = 105, distancia horizontal = 200.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.diseno_vial import calcular_pendiente; print(calcular_pendiente(100, 105, 200))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `2.5` (%). Cálculo analítico: (105 − 100)/200·100 = 2,5 %.

#### CALC-CIV2-09 — Peralte de curva

- **Tipo:** Válido
- **Escenario:** Curva de 120 m de radio con velocidad de diseño de 60 km/h y fricción lateral por defecto (0,15).
- **Datos de entrada:** velocidad = 60, radio = 120, fricción = 0,15 (valor por defecto).
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.diseno_vial import calcular_peralte_curva; print(calcular_peralte_curva(60, 120))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `0.0859648`. Cálculo analítico: v = 60/3,6 = 16,667 m/s; v²/(g·R) = 277,78/(9,81·120) = 0,23596; peralte = 0,23596 − 0,15 = 0,08596 (8,60 %).

#### CALC-CIV2-10 — Área de un perfil I

- **Tipo:** Válido
- **Escenario:** Perfil I con alas de 0,20 × 0,02 m y alma de 0,30 × 0,01 m.
- **Datos de entrada:** ancho_ala = 0.2, espesor_ala = 0.02, altura_alma = 0.3, espesor_alma = 0.01.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.area_seccion import area_perfil_i; print(area_perfil_i(0.2, 0.02, 0.3, 0.01))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `0.011` m². Cálculo analítico: 2·0,2·0,02 + 0,3·0,01 = 0,008 + 0,003 = 0,011 m².

#### CALC-CIV2-11 — Momento de inercia de un perfil I

- **Tipo:** Válido
- **Escenario:** El mismo perfil I del caso anterior.
- **Datos de entrada:** ancho_ala = 0.2, espesor_ala = 0.02, altura_alma = 0.3, espesor_alma = 0.01.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.area_seccion import momento_inercia_perfil_i; print(momento_inercia_perfil_i(0.2, 0.02, 0.3, 0.01))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `0.000227567` m⁴. Cálculo analítico: inercia del alma = 0,01·0,3³/12 = 2,25·10⁻⁵; inercia propia de cada ala = 0,2·0,02³/12 = 1,333·10⁻⁷; área del ala = 0,004 y distancia al eje = 0,16; total = 2,25·10⁻⁵ + 2·(1,333·10⁻⁷ + 0,004·0,16²) = 2,2757·10⁻⁴.

#### CALC-CIV2-12 — Volumen entre dos secciones (áreas extremas)

- **Tipo:** Válido
- **Escenario:** Dos secciones de 12 m² y 18 m² separadas 20 m.
- **Datos de entrada:** área 1 = 12, área 2 = 18, longitud = 20.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.terreno import volumen_areas_extremas; print(volumen_areas_extremas(12, 18, 20))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `300.0` m³. Cálculo analítico: ((12 + 18)/2)·20 = 300 m³.

#### CALC-CIV2-13 — Volumen de una excavación rectangular

- **Tipo:** Válido
- **Escenario:** Excavación de 10 m de largo, 4 m de ancho y 2,5 m de profundidad.
- **Datos de entrada:** longitud = 10, ancho = 4, profundidad = 2.5.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.volumen_excavacion import calcular_volumen_excavacion; print(calcular_volumen_excavacion(10, 4, 2.5))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `100.0` m³. Cálculo analítico: 10·4·2,5 = 100 m³.

#### CALC-CIV2-14 — GUI: Carga Crítica de Euler

- **Tipo:** Válido
- **Escenario:** El cálculo del caso 01 desde la pantalla, y cambio de la condición de apoyo.
- **Datos de entrada:** Módulo de elasticidad = `200e9`, Momento de inercia = `1e-4`, Longitud = `4`, Condición de apoyo = *Biarticulada (K=1.0)*; luego *Empotrada-Libre (K=2.0)*.
- **Pasos:**
  1. Abre la aplicación con `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Civil → Carga Crítica de Euler** (o en el menú **Herramientas**).
  3. Escribe los tres valores en sus campos y deja la condición en *Biarticulada (K=1.0)*.
  4. Pulsa **Calcular** y anota el campo **Carga crítica (N)**.
  5. Cambia la condición a *Empotrada-Libre (K=2.0)*, pulsa **Calcular** y vuelve a anotar el resultado.
  6. Pulsa **Limpiar** y comprueba que los campos se vacían y la condición vuelve a *Biarticulada*.
- **Resultado esperado:** en el paso 4, `1.2337e+07`; en el paso 5, `3.0843e+06`. La pantalla muestra el resultado en notación científica con 4 decimales. Tras **Limpiar**, todos los campos quedan vacíos y no hay mensaje de error.

#### CALC-CIV2-15 — GUI: Combinación de cargas

- **Tipo:** Válido
- **Escenario:** El cálculo LRFD del caso 05 desde la pantalla.
- **Datos de entrada:** Carga muerta = `100`, Carga viva = `50`.
- **Pasos:**
  1. Abre la aplicación con `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Civil → Combinación de cargas**.
  3. Escribe 100 en **Carga muerta** y 50 en **Carga viva**.
  4. Pulsa **Calcular**.
- **Resultado esperado:** debajo del botón aparece `Carga última de diseño: 200.00 kN`.

#### CALC-CIV2-16 — GUI: Diseño Vial

- **Tipo:** Válido
- **Escenario:** Pendiente y peralte de un tramo desde la pantalla.
- **Datos de entrada:** Elevación inicial = `100`, Elevación final = `105`, Dist. horizontal = `200`, Vel. diseño = `60`, Radio curva = `120`, Fricción lateral = `0.15` (valor que aparece por defecto).
- **Pasos:**
  1. Abre la aplicación con `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Civil → Diseño Vial**.
  3. Comprueba que el campo **Fricción lateral** ya muestra `0.15`.
  4. Escribe los otros cinco valores.
  5. Pulsa **Calcular**.
  6. Pulsa **Limpiar** y comprueba que la fricción conserva `0.15`.
- **Resultado esperado:** en el campo de resultado aparece `PENDIENTE: 2.50% | PERALTE: 0.0860`. Tras **Limpiar**, los campos se vacían salvo la fricción lateral.

### Casos borde

#### CALC-CIV2-17 — Pendiente negativa (descenso)

- **Tipo:** Borde
- **Escenario:** Tramo que baja 5 m en 200 m.
- **Datos de entrada:** elevación inicial = 105, elevación final = 100, distancia horizontal = 200.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.diseno_vial import calcular_pendiente; print(calcular_pendiente(105, 100, 200))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `-2.5` (%). El signo negativo indica un descenso.

#### CALC-CIV2-18 — Peralte negativo con velocidad baja

- **Tipo:** Borde
- **Escenario:** Curva de 120 m de radio a 30 km/h: la velocidad es tan baja que la fricción lateral compensa toda la fuerza centrífuga.
- **Datos de entrada:** velocidad = 30, radio = 120, fricción = 0,15 (por defecto).
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.diseno_vial import calcular_peralte_curva; print(calcular_peralte_curva(30, 120))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** ≈ `-0.0910088`. La función devuelve un peralte **negativo** sin lanzar ningún error. Cálculo analítico: v = 8,333 m/s; v²/(g·R) = 69,44/(9,81·120) = 0,05899; peralte = 0,05899 − 0,15 = −0,09101. Un tester debe registrar este comportamiento como observación.

#### CALC-CIV2-19 — Una de las dos áreas es cero

- **Tipo:** Borde
- **Escenario:** Una sección sin área (por ejemplo, el inicio de un corte).
- **Datos de entrada:** área 1 = 0, área 2 = 10, longitud = 5.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.terreno import volumen_areas_extremas; print(volumen_areas_extremas(0, 10, 5))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `25.0` m³. Cálculo analítico: ((0 + 10)/2)·5 = 25. Un área de 0 es válida; solo las áreas negativas se rechazan.

#### CALC-CIV2-20 — Cargas nulas

- **Tipo:** Borde
- **Escenario:** Carga muerta y viva iguales a cero.
- **Datos de entrada:** carga_muerta = 0, carga_viva = 0.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.combinacion_cargas import combinar_cargas_lrfd; print(combinar_cargas_lrfd(0, 0))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `0.0`. El valor 0 es válido; solo las cargas negativas se rechazan.

#### CALC-CIV2-21 — El CLI no ejecuta las herramientas

- **Tipo:** Borde
- **Escenario:** Se intenta ejecutar una herramienta civil desde el CLI.
- **Datos de entrada:** comando `python -m chuspacalc "Diseño Vial"`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -m chuspacalc "Diseño Vial"
     ```
  3. Ejecuta también:
     ```powershell
     python -m chuspacalc listar --carrera civil
     ```
- **Resultado esperado:** el paso 2 imprime `La herramienta 'Diseño Vial' aún está en construcción y no está disponible.` y termina con código 0. El paso 3 lista tres herramientas bajo el encabezado *Ingeniería Civil*: Carga Crítica de Euler, Combinación de cargas y Diseño Vial. Este caso registra el comportamiento actual del CLI: no es un fallo de los cálculos.

### Casos inválidos

#### CALC-CIV2-22 — Inercia igual a cero

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular el pandeo con momento de inercia nulo.
- **Datos de entrada:** E = 200e9, I = 0, L = 4.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.columna_pandeo import calcular_carga_critica_euler; print(calcular_carga_critica_euler(200e9, 0, 4))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: momento_inercia debe ser mayor que 0`.

#### CALC-CIV2-23 — Condición de apoyo inexistente

- **Tipo:** Inválido
- **Escenario:** Se pide una condición de apoyo que el sistema no reconoce.
- **Datos de entrada:** E = 200e9, I = 1e-4, L = 4, condición = `libre-libre`.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.columna_pandeo import calcular_carga_critica_euler; print(calcular_carga_critica_euler(200e9, 1e-4, 4, 'libre-libre'))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: condicion_apoyo debe ser una de: ['biarticulada', 'empotrada-libre', 'empotrada-empotrada', 'empotrada-articulada']. Valor recibido: libre-libre`.

#### CALC-CIV2-24 — Carga muerta negativa

- **Tipo:** Inválido
- **Escenario:** Se intenta combinar una carga muerta negativa.
- **Datos de entrada:** carga_muerta = −1, carga_viva = 50.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.combinacion_cargas import combinar_cargas_lrfd; print(combinar_cargas_lrfd(-1, 50))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: El valor de 'carga_muerta' no puede ser negativo (valor recibido: -1.0).`

#### CALC-CIV2-25 — Distancia horizontal igual a cero

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular una pendiente con distancia horizontal nula.
- **Datos de entrada:** elevación inicial = 100, elevación final = 105, distancia horizontal = 0.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.diseno_vial import calcular_pendiente; print(calcular_pendiente(100, 105, 0))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorDisenoVial: La distancia horizontal debe ser mayor a 0`.

#### CALC-CIV2-26 — GUI: radio de curva igual a cero

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular el diseño vial con radio nulo desde la pantalla.
- **Datos de entrada:** Elevación inicial = `100`, Elevación final = `105`, Dist. horizontal = `200`, Vel. diseño = `60`, Radio curva = `0`, Fricción lateral = `0.15`.
- **Pasos:**
  1. Abre la aplicación con `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Civil → Diseño Vial**.
  3. Escribe los valores indicados.
  4. Pulsa **Calcular**.
- **Resultado esperado:** el campo de resultado queda vacío y debajo aparece, en rojo, `Error: El valor de 'radio_curva' debe ser mayor que cero.` La aplicación no se cierra.

#### CALC-CIV2-27 — GUI: fricción lateral negativa

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular el diseño vial con fricción lateral negativa desde la pantalla.
- **Datos de entrada:** Elevación inicial = `100`, Elevación final = `105`, Dist. horizontal = `200`, Vel. diseño = `60`, Radio curva = `120`, Fricción lateral = `-0.1`.
- **Pasos:**
  1. Abre la aplicación con `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Civil → Diseño Vial**.
  3. Escribe los valores indicados, cambiando la fricción de `0.15` a `-0.1`.
  4. Pulsa **Calcular**.
- **Resultado esperado:** el campo de resultado queda vacío y aparece, en rojo, `Error: El valor de 'friccion_lateral' no puede ser menor que 0.0 (valor recibido: -0.1).`

#### CALC-CIV2-28 — Radio igual a cero en un área circular

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular el área de una sección circular de radio nulo.
- **Datos de entrada:** radio = 0.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.area_seccion import area_circular; print(area_circular(0))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: El valor de 'radio' debe ser mayor que 0`.

#### CALC-CIV2-29 — GUI: Euler con datos vacíos o no válidos

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular el pandeo con un campo vacío, con un número no positivo y con texto.
- **Datos de entrada:** (a) Módulo de elasticidad vacío, Momento de inercia = `1e-4`, Longitud = `4`; (b) Módulo = `200e9`, Momento de inercia = `-5`, Longitud = `4`; (c) Módulo = `abc`, Momento de inercia = `1e-4`, Longitud = `4`.
- **Pasos:**
  1. Abre la aplicación con `python -m chuspacalc.app`.
  2. Entra en **Carrera → Ingeniería Civil → Carga Crítica de Euler**.
  3. Escribe los datos de (a) y pulsa **Calcular**; anota el mensaje.
  4. Pulsa **Limpiar**, escribe los datos de (b) y pulsa **Calcular**; anota el mensaje.
  5. Pulsa **Limpiar**, escribe los datos de (c) y pulsa **Calcular**; anota el mensaje.
- **Resultado esperado:** en los tres casos el campo **Carga crítica (N)** queda vacío y aparece, en rojo, (a) `Error: el campo modulo_elasticidad es obligatorio.`, (b) `Error: el valor de momento_inercia debe ser positivo.` y (c) `Error: «abc» no es un número válido.`

#### CALC-CIV2-30 — Profundidad de excavación igual a cero

- **Tipo:** Inválido
- **Escenario:** Se intenta calcular el volumen de una excavación sin profundidad.
- **Datos de entrada:** longitud = 10, ancho = 4, profundidad = 0.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`) con el entorno activo.
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.volumen_excavacion import calcular_volumen_excavacion; print(calcular_volumen_excavacion(10, 4, 0))"
     ```
  3. Comprueba que no se imprime ningún resultado y que aparece un error.
- **Resultado esperado:** el comando termina con `ErrorValidacion: El valor de 'profundidad' debe ser mayor que cero (valor recibido: 0.0).`

### Casos de factores negativos y sismo

#### CALC-CIV2-31 — Factor de carga muerta negativo

- **Tipo:** Inválido
- **Escenario:** Factor de carga muerta negativo.
- **Datos de entrada:** `100, 50, -1.2, 1.6`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`).
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.combinacion_cargas import combinar_cargas_lrfd; print(combinar_cargas_lrfd(100, 50, -1.2, 1.6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** se rechaza el factor con `ErrorValidacion`. **Comportamiento observado en el código:** no valida el signo y devuelve `-40.0`; en ese caso se registra Falla y se abre un bug.

#### CALC-CIV2-32 — Factor de carga viva negativo

- **Tipo:** Inválido
- **Escenario:** Factor de carga viva negativo.
- **Datos de entrada:** `100, 50, 1.2, -1.6`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`).
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.combinacion_cargas import combinar_cargas_lrfd; print(combinar_cargas_lrfd(100, 50, 1.2, -1.6))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** se rechaza el factor con `ErrorValidacion`. **Comportamiento observado en el código:** no valida el signo y devuelve `40.0`; en ese caso se registra Falla y se abre un bug.

#### CALC-CIV2-33 — Viento negativo

- **Tipo:** Borde
- **Escenario:** Viento negativo.
- **Datos de entrada:** `100, 50, -20`
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`).
  2. Ejecuta:
     ```powershell
     python -c "from chuspacalc.modulos.civil.combinacion_cargas import combinacion_servicio; print(combinacion_servicio(100, 50, -20))"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** `{'basica': 150.0, 'viento_presion': 170.0, 'viento_succion': 130.0, 'critica': 170.0}`. El signo del viento se ignora por diseño.

#### CALC-CIV2-34 — Combinación sísmica (bloqueado)

- **Tipo:** Válido
- **Escenario:** Combinación sísmica (bloqueado).
- **Datos de entrada:** D = 100 kN, L = 50 kN, sismo E = 30 kN.
- **Pasos:**
  1. Abre una consola en la raíz del repositorio (rama `dev`).
  2. Ejecuta:
     ```powershell
     python -c "import chuspacalc.modulos.civil.combinacion_cargas as c; print([n for n in dir(c) if n.startswith('combina')])"
     ```
  3. Compara la salida con el resultado esperado.
- **Resultado esperado:** **Estado: Bloqueado.** La lista es `['combinacion_servicio', 'combinar_cargas_asd', 'combinar_cargas_lrfd']`: no hay combinación sísmica. Se desbloquea cuando se implemente y se definan la norma, la fórmula y los factores para calcular el resultado.

## 4. Plantilla de registro de resultados

Copia esta tabla en el informe de ejecución (`tests/reportes/ejecucion-modulo-civil-pandeo-vial-terreno.md`) y complétala caso por caso.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-CIV2-01 | | | | |
| CALC-CIV2-02 | | | | |
| CALC-CIV2-03 | | | | |
| CALC-CIV2-04 | | | | |
| CALC-CIV2-05 | | | | |
| CALC-CIV2-06 | | | | |
| CALC-CIV2-07 | | | | |
| CALC-CIV2-08 | | | | |
| CALC-CIV2-09 | | | | |
| CALC-CIV2-10 | | | | |
| CALC-CIV2-11 | | | | |
| CALC-CIV2-12 | | | | |
| CALC-CIV2-13 | | | | |
| CALC-CIV2-14 | | | | |
| CALC-CIV2-15 | | | | |
| CALC-CIV2-16 | | | | |
| CALC-CIV2-17 | | | | |
| CALC-CIV2-18 | | | | |
| CALC-CIV2-19 | | | | |
| CALC-CIV2-20 | | | | |
| CALC-CIV2-21 | | | | |
| CALC-CIV2-22 | | | | |
| CALC-CIV2-23 | | | | |
| CALC-CIV2-24 | | | | |
| CALC-CIV2-25 | | | | |
| CALC-CIV2-26 | | | | |
| CALC-CIV2-27 | | | | |
| CALC-CIV2-28 | | | | |
| CALC-CIV2-29 | | | | |
| CALC-CIV2-30 | | | | |
| CALC-CIV2-31 | | | | |
| CALC-CIV2-32 | | | | |
| CALC-CIV2-33 | | | | |
| CALC-CIV2-34 | Funcionalidad no implementada | Bloqueado | | |