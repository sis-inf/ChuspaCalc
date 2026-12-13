# Capítulo 08 — Módulo civil: vigas, cargas y esfuerzo axial

## 1. Propósito y qué aprenderás

Este capítulo explica los cálculos de estructuras de Ingeniería Civil que ofrece ChuspaCalc: reacciones en los apoyos de una viga, momento flector, deflexión, esfuerzo axial y rigidez axial. Para cada uno verás qué significa cada dato, en qué unidad se escribe, qué valores se aceptan y cómo leer el resultado.

**Al terminar sabrás:**

- Calcular las reacciones de una viga con una carga puntual o con una carga distribuida.
- Calcular el momento flector máximo y la deflexión máxima de una viga.
- Calcular el esfuerzo y la rigidez de un elemento sometido a una fuerza axial.
- Escribir cada dato en la unidad correcta y reconocer el error cuando no lo está.

**Requisitos previos:**

- Haber completado el [Capítulo 01](../01-instalacion-y-primer-inicio/README.md): ChuspaCalc instalado y entorno virtual activo.
- Conocer, a nivel básico, los conceptos de viga simplemente apoyada, carga y esfuerzo.

> **Nota importante:** estos cálculos **no tienen un botón ni un menú propio** en la ventana de ChuspaCalc, y tampoco un subcomando en el CLI. En el menú **Carrera > Ingeniería Civil** solo aparecen *Carga Crítica de Euler*, *Combinación de cargas* y *Diseño Vial*. Los cálculos de este capítulo se piden escribiendo una línea de Python en la terminal, como se explica a continuación.

## 2. Explicación paso a paso

### 2.1 Cómo se escribe un cálculo

Con el entorno virtual activo, cada cálculo se pide con un comando de esta forma:

```text
python -c "from chuspacalc.modulos.civil.<archivo> import <calculo>; print(<calculo>(<datos>))"
```

- Escribe el comando completo en **una sola línea**.
- Los datos van separados por comas, en el orden que indica cada tabla de este capítulo.
- Usa **punto** para los decimales (`2.5`, no `2,5`) y notación científica para números grandes (`200e9` significa 200 000 000 000).
- El texto que se pide (por ejemplo `'distribuida'`) va entre comillas **simples**, dentro de las comillas dobles del comando.
- En PowerShell, si ves letras raras en lugar de tildes o del símbolo `·`, escribe antes `$env:PYTHONIOENCODING = "utf-8"`.

### 2.2 Unidades

Escribe todos los datos en el sistema SI. ChuspaCalc **no convierte unidades**: usa el número tal como lo escribes.

| Magnitud | Unidad | Equivalencias útiles |
|---|---|---|
| Longitud | m | 1 m = 100 cm |
| Fuerza | N o kN | 1 kN = 1 000 N |
| Carga distribuida | N/m o kN/m | según la herramienta (ver tablas) |
| Área | m² | 1 cm² = 0,0001 m² |
| Módulo de elasticidad | Pa | 1 MPa = 1 000 000 Pa; 200 GPa = 200e9 Pa |
| Inercia | m⁴ | 1 cm⁴ = 1e-8 m⁴ |
| Esfuerzo (resultado) | Pa | 1 MPa = 1 000 000 Pa |

> **Advertencia:** el resultado de esfuerzo sale en **pascales (Pa)**, no en MPa. Para pasar a MPa, divide entre 1 000 000.

### 2.3 Reacciones en una viga simplemente apoyada

Las reacciones son las fuerzas que sostienen la viga en sus dos apoyos: `Ra` en el apoyo A (izquierda) y `Rb` en el apoyo B (derecha).

**Viga con una carga puntual o con carga total repartida** — archivo `viga`, cálculo `calcular_reacciones(longitud, carga, posicion)`:

| Dato | Significado | Unidad | Restricción |
|---|---|---|---|
| `longitud` | Largo de la viga | m | Mayor que 0 |
| `carga` | Fuerza aplicada | kN | Mayor que 0 |
| `posicion` | Distancia de la carga desde el apoyo A (opcional) | m | Entre 0 y la longitud |

- Si indicas `posicion`, la carga es **puntual** y está en ese punto.
- Si **no** indicas `posicion`, la carga es **distribuida uniforme** y `carga` es la carga **total** (en kN), no por metro. Cada apoyo recibe la mitad.
- El resultado aparece como `{'Ra': ..., 'Rb': ..., 'unidad': 'kN'}`.

**Carga puntual en el centro** — archivo `reacciones_viga`, cálculo `calcular_reacciones_carga_central(carga, longitud)`. Ambas reacciones valen la mitad de la carga. El resultado es una pareja `(reacción izquierda, reacción derecha)`. Ambos datos deben ser mayores que 0.

**Carga distribuida en toda la viga** — archivo `reacciones_carga_distribuida`, cálculo `calcular_reacciones_carga_distribuida(carga_distribuida, longitud)`:

| Dato | Significado | Unidad | Restricción |
|---|---|---|---|
| `carga_distribuida` | Carga **por metro** | N/m | Mayor que 0 |
| `longitud` | Largo de la viga | m | Mayor que 0 |

El resultado es una pareja `(reacción izquierda, reacción derecha)` en **N**. Cada una vale `carga × longitud / 2`.

**Carga distribuida sobre un tramo** — archivo `carga_distribuida`, cálculo `calcular_reacciones_carga_parcial(longitud_viga, carga_por_metro, inicio_carga, fin_carga)`:

| Dato | Significado | Restricción |
|---|---|---|
| `longitud_viga` | Largo de la viga | Mayor que 0 |
| `carga_por_metro` | Carga por metro en el tramo | Mayor que 0 |
| `inicio_carga` | Dónde empieza la carga, medido desde A | 0 o más, y menor que `fin_carga` |
| `fin_carga` | Dónde termina la carga, medido desde A | No mayor que la longitud |

El resultado indica `reaccion_izquierda`, `reaccion_derecha`, `resultante` (la fuerza total de la carga) y `posicion_resultante` (el punto donde actúa esa fuerza total). Este cálculo no etiqueta unidades: usa las mismas en todo. Con la carga en kN/m y las longitudes en m, las fuerzas salen en kN.

![Terminal con dos cálculos de reacciones: una viga con carga puntual y una viga con carga distribuida parcial](./captura-01-reacciones-viga.png)

*Captura 1: reacciones de una viga con carga puntual y con carga distribuida en un tramo.*

**Qué ves en pantalla:**

- Primer comando: `calcular_reacciones(6, 12, 2)`, es decir, una viga de 6 m con una carga de 12 kN a 2 m del apoyo A. Debajo aparece `{'Ra': 8.0, 'Rb': 4.0, 'unidad': 'kN'}`: el apoyo A soporta 8 kN y el B, 4 kN.
- Segundo comando: `calcular_reacciones_carga_parcial(10, 5, 2, 6)`, es decir, una viga de 10 m con 5 por metro entre los 2 m y los 6 m. Debajo aparecen cuatro valores: reacción izquierda `12.0`, reacción derecha `8.0`, resultante `20.0` y posición de la resultante `4.0`.

### 2.4 Momento flector máximo

Archivo `momento_flector`, cálculo `calcular_momento_max(longitud, carga, tipo_carga)`:

| Dato | Significado | Unidad | Restricción |
|---|---|---|---|
| `longitud` | Largo de la viga | m | Mayor que 0 |
| `carga` | Fuerza (puntual) o fuerza por metro (distribuida) | kN o kN/m | Mayor que 0 |
| `tipo_carga` | `'puntual_central'` (por omisión) o `'distribuida'` | — | Solo esos dos valores |

El resultado indica `momento_max` (el valor máximo), `posicion` (el punto de la viga donde ocurre, medido desde el apoyo A) y la unidad `kN·m`. En una viga simplemente apoyada ocurre en el centro.

![Terminal con el cálculo del momento flector máximo para una carga puntual central y una carga distribuida](./captura-02-momento-flector.png)

*Captura 2: momento flector máximo con carga puntual central y con carga distribuida.*

**Qué ves en pantalla:**

- Primer comando: `calcular_momento_max(6, 12)`, una viga de 6 m con una carga puntual de 12 kN en el centro. El resultado es `{'momento_max': 18.0, 'posicion': 3.0, 'unidad': 'kN·m'}`: 18 kN·m, a 3 m del apoyo A.
- Segundo comando: `calcular_momento_max(8, 5, 'distribuida')`, una viga de 8 m con una carga de 5 kN/m. El resultado es `{'momento_max': 40.0, 'posicion': 4.0, 'unidad': 'kN·m'}`: 40 kN·m, a 4 m del apoyo A.

### 2.5 Deflexión máxima

La deflexión es cuánto baja la viga en su punto más bajo.

Archivo `deflexion_viga`, cálculo `calcular_deflexion_max(longitud, carga, modulo_elasticidad, inercia, tipo_carga)`:

| Dato | Significado | Unidad | Restricción |
|---|---|---|---|
| `longitud` | Largo de la viga | m | Mayor que 0 |
| `carga` | Fuerza (puntual) o fuerza por metro (distribuida) | N o N/m | Mayor que 0 |
| `modulo_elasticidad` | Rigidez del material (E) | Pa | Mayor que 0 |
| `inercia` | Inercia de la sección (I) | m⁴ | Mayor que 0 |
| `tipo_carga` | `'puntual_central'` (por omisión) o `'distribuida'` | — | Solo esos dos valores |

El resultado indica `deflexion_max` en **milímetros** y `posicion` en metros (el centro de la viga).

> **Advertencia:** aquí la carga se escribe en **N**, no en kN como en el momento flector. Si usas kN, la deflexión sale mil veces menor.

### 2.6 Esfuerzo axial

Archivo `esfuerzo_axial`, cálculo `calcular_esfuerzo_axial(fuerza, area)`:

| Dato | Significado | Unidad | Restricción |
|---|---|---|---|
| `fuerza` | Fuerza axial. Positiva si estira (tracción), negativa si comprime | N | Cualquier valor |
| `area` | Área de la sección transversal | m² | Mayor que 0 |

El resultado es un solo número: el esfuerzo en **Pa**. Un valor positivo indica tracción y uno negativo, compresión.

### 2.7 Rigidez axial

Archivo `rigidez_axial`, cálculo `calcular_rigidez_axial(elasticidad, area, longitud)`:

| Dato | Significado | Unidad | Restricción |
|---|---|---|---|
| `elasticidad` | Módulo de elasticidad (E) | Pa | Mayor que 0 |
| `area` | Área de la sección transversal | m² | Mayor que 0 |
| `longitud` | Largo del elemento | m | Mayor que 0 |

El resultado es un solo número: la rigidez en **N/m**, es decir, la fuerza necesaria para estirar el elemento 1 m.

## 3. Ejemplos completos de principio a fin

### Ejemplo 1: reacciones de una viga con carga puntual

**Datos:** viga de 6 m con una carga de 12 kN ubicada a 2 m del apoyo A.

1. Abre la terminal en la carpeta del proyecto y activa el entorno virtual.
2. Escribe:

   ```text
   python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(6, 12, 2))"
   ```

3. Pulsa Enter.

**Resultado exacto:**

```text
{'Ra': 8.0, 'Rb': 4.0, 'unidad': 'kN'}
```

**Cómo leerlo:** la carga está más cerca del apoyo A, por eso este soporta más (8 kN) que el B (4 kN). Las dos reacciones suman los 12 kN de la carga. (Ver la Captura 1.)

### Ejemplo 2: momento flector con carga distribuida

**Datos:** viga de 8 m con una carga distribuida de 5 kN/m.

1. Escribe:

   ```text
   python -c "from chuspacalc.modulos.civil.momento_flector import calcular_momento_max; print(calcular_momento_max(8, 5, 'distribuida'))"
   ```

2. Pulsa Enter.

**Resultado exacto:**

```text
{'momento_max': 40.0, 'posicion': 4.0, 'unidad': 'kN·m'}
```

**Cómo leerlo:** el momento máximo es de 40 kN·m y ocurre en el centro de la viga, a 4 m de cada apoyo. (Ver la Captura 2.)

### Ejemplo 3: esfuerzo axial y deflexión

**Datos del esfuerzo:** una barra con una fuerza de tracción de 50 000 N y una sección de 0,002 m².

1. Escribe:

   ```text
   python -c "from chuspacalc.modulos.civil.esfuerzo_axial import calcular_esfuerzo_axial; print(calcular_esfuerzo_axial(50000, 0.002))"
   ```

2. Pulsa Enter.

**Resultado exacto:**

```text
25000000.0
```

**Cómo leerlo:** son 25 000 000 Pa, es decir, **25 MPa** de tracción. Si la fuerza fuera de compresión, escribe `-50000` y el resultado será `-25000000.0`.

**Datos de la deflexión:** una viga de acero de 2 m (E = 200 GPa = 200e9 Pa) con inercia de 1e-4 m⁴ y una carga puntual central de 48 000 N.

3. Escribe:

   ```text
   python -c "from chuspacalc.modulos.civil.deflexion_viga import calcular_deflexion_max; print(calcular_deflexion_max(2, 48000, 200e9, 1e-4))"
   ```

4. Pulsa Enter.

**Resultado exacto:**

```text
{'deflexion_max': 0.4, 'posicion': 1.0}
```

**Cómo leerlo:** la viga baja como máximo **0,4 mm**, en el centro (a 1 m de cada apoyo).

![Terminal con el cálculo del esfuerzo axial y de la deflexión máxima de una viga con sus resultados](./captura-03-esfuerzo-deflexion.png)

*Captura 3: esfuerzo axial y deflexión máxima.*

**Qué ves en pantalla:**

- Primer comando: `calcular_esfuerzo_axial(50000, 0.002)`. Debajo aparece el número `25000000.0`, el esfuerzo en pascales.
- Segundo comando: `calcular_deflexion_max(2, 48000, 200e9, 1e-4)`. Debajo aparece `{'deflexion_max': 0.4, 'posicion': 1.0}`: la deflexión en milímetros y el punto donde ocurre.

### Ejemplo 4: leer un error de validación

**Datos:** una carga puesta fuera de la viga: 7 m en una viga de 6 m.

1. Escribe:

   ```text
   python -c "from chuspacalc.modulos.civil.viga import calcular_reacciones; print(calcular_reacciones(6, 12, 7))"
   ```

2. Pulsa Enter.

**Resultado:** no aparece ningún cálculo. Salen varias líneas de aviso y la **última línea** explica la causa:

```text
chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: La posición debe estar en el intervalo [0, 6.0]. Valor recibido: 7.0
```

**Cómo corregirlo:** escribe una posición entre 0 y 6, por ejemplo `2`.

## 4. Errores frecuentes y consejos prácticos

| Problema | Causa | Solución |
|---|---|---|
| `ErrorValidacion: La posición debe estar en el intervalo [0, 6.0]...` | La carga puntual quedó fuera de la viga. | Usa una posición entre 0 y la longitud. |
| `ErrorValidacion: La longitud debe ser mayor que 0...` | Escribiste 0 o un valor negativo como longitud. | Usa una longitud positiva en metros. |
| `ErrorValidacion: El valor de 'area' debe ser mayor que cero...` | El área vale 0 o es negativa. | Escribe el área de la sección en m², mayor que cero. |
| `ErrorValidacion: El tipo de carga debe ser 'puntual_central' o 'distribuida'` | Escribiste otro tipo de carga, o con otra ortografía. | Usa exactamente `'puntual_central'` o `'distribuida'`. |
| `ErrorValidacion: La rigidez a flexión debe ser positiva...` | E o I valen 0 o son negativos. | Escribe el módulo de elasticidad en Pa y la inercia en m⁴, ambos positivos. |
| `ModuleNotFoundError: No module named 'chuspacalc'` | El entorno virtual no está activo. | Actívalo como en el Capítulo 01. |
| `SyntaxError` o resultados que no salen | Las comillas están mal puestas o el comando se partió en varias líneas. | Escribe todo en una línea, con comillas dobles por fuera y simples por dentro. |
| Resultados mil veces mayores o menores de lo esperado | Mezclaste N con kN, o Pa con MPa. | Revisa las unidades de las tablas y convierte antes de escribir. |

**Consejos:**

- Antes de calcular, anota las unidades de todos tus datos.
- Comprueba el resultado con una cuenta rápida: las dos reacciones de una viga deben sumar la carga total.
- La carga puntual en el centro con `calcular_reacciones` y `posicion` igual a la mitad de la longitud da las mismas reacciones que `calcular_reacciones_carga_central`.

## 5. Navegación del manual

- Índice del manual: [../README.md](../README.md)
- Capítulo anterior: [07 — Servidor HTTP local](../07-servidor-http-local/README.md)
- Capítulo siguiente: [09 — Módulo civil: pandeo, vial y terreno](../09-modulo-civil-pandeo-vial-terreno/README.md)
