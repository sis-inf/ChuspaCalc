# Capítulo 9 — Módulo Civil: pandeo, vial y terreno

> **Nota sobre este capítulo:** en la versión actual de ChuspaCalc, las herramientas civiles que puedes abrir desde la ventana son **Carga Crítica de Euler**, **Combinación de cargas** y **Diseño Vial**. Los cálculos de terreno, área de sección y volumen de excavación existen en el código, pero **no aparecen en la interfaz** ni en la línea de comandos. Más detalles en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica tres herramientas de Ingeniería Civil: el pandeo de columnas (carga crítica de Euler), la combinación de cargas de diseño y el cálculo de pendiente y peralte en carreteras.

En este capítulo aprenderás a:

1. Calcular la carga crítica de pandeo de una columna según su condición de apoyo.
2. Combinar una carga muerta y una carga viva en una carga última de diseño.
3. Calcular la pendiente de una rasante y el peralte de una curva.
4. Reconocer y resolver los mensajes de error más comunes.

**Requisitos previos**

- Tener ChuspaCalc instalado y funcionando (capítulo 01).
- Conocer la ventana principal y sus menús (capítulo 02).

**Cómo abrir cada herramienta.** Primero abre la ventana con:

```bash
python -m chuspacalc.app
```

Después, hay dos caminos, y los dos llevan a la misma pantalla:

- **Carrera → Ingeniería Civil →** nombre de la herramienta.
- **Herramientas →** nombre de la herramienta.

## 2. Explicación detallada paso a paso

### 2.1 Carga Crítica de Euler

Ruta: **Carrera → Ingeniería Civil → Carga Crítica de Euler**.

La carga crítica de Euler es la fuerza de compresión a partir de la cual una columna esbelta se pandea (se dobla de lado). Se calcula con la fórmula:

**P = π² · E · I / (K · L)²**

donde E es el módulo de elasticidad, I el momento de inercia de la sección, L la longitud de la columna y K el factor de longitud efectiva, que depende de cómo está apoyada.

![Herramienta Carga Crítica de Euler con E = 200e9 Pa, I = 8.33e-6 m⁴, L = 3.0 m, apoyo Biarticulada y la carga crítica calculada](./captura-01-carga-critica-euler.png)

**Qué ves en la captura:**

- **Texto de ayuda** en la parte superior: te pide el módulo de elasticidad, el momento de inercia y la longitud.
- **Tres campos de entrada**, uno debajo del otro:
  - **Módulo de elasticidad (Pa)** (ejemplo en gris: «Ej: 200e9»). Aquí está escrito `200e9`.
  - **Momento de inercia (m⁴)** (ejemplo en gris: «Ej: 8.33e-6»). Aquí está escrito `8.33e-6`.
  - **Longitud (m)** (ejemplo en gris: «Ej: 3.0»). Aquí está escrito `3.0`.
- **Condición de apoyo:** una lista desplegable con cuatro opciones. Al abrir la herramienta aparece **Biarticulada (K=1.0)**.
- **Dos botones:** **Calcular** y **Limpiar**.
- **Carga crítica (N):** campo de solo lectura (muestra «—» mientras no hay cálculo). Aquí aparece `1.8270e+06`.
- Debajo hay una línea reservada para mensajes de error, en rojo. Está vacía cuando todo salió bien.

**Factores de longitud efectiva (K):**

| Condición de apoyo | Factor K | Descripción |
|---|---|---|
| Biarticulada | 1.0 | Los dos extremos pueden girar libremente. |
| Empotrada-Libre | 2.0 | Un extremo fijo y el otro libre (como un poste). |
| Empotrada-Empotrada | 0.5 | Los dos extremos fijos. |
| Empotrada-Articulada | 0.7 | Un extremo fijo y el otro articulado. |

Con los mismos datos de la captura (E = 200e9 Pa, I = 8.33e-6 m⁴, L = 3.0 m), la carga crítica cambia según el apoyo:

| Condición de apoyo | Carga crítica (N) |
|---|---|
| Biarticulada (K=1.0) | `1.8270e+06` |
| Empotrada-Libre (K=2.0) | `4.5674e+05` |
| Empotrada-Empotrada (K=0.5) | `7.3079e+06` |
| Empotrada-Articulada (K=0.7) | `3.7285e+06` |

**Cómo usarla:**

1. Escribe el **Módulo de elasticidad** en pascales (Pa). Puedes usar notación científica: `200e9` significa 200 000 000 000 Pa.
2. Escribe el **Momento de inercia** en m⁴.
3. Escribe la **Longitud** de la columna en metros.
4. Elige la **Condición de apoyo**.
5. Pulsa **Calcular**. El resultado aparece en newtons (N), en notación científica con 4 decimales.
6. Para empezar de nuevo, pulsa **Limpiar**: borra los campos, el resultado y los errores, y vuelve el apoyo a **Biarticulada (K=1.0)**.

Los tres valores deben ser números mayores que cero.

### 2.2 Combinación de cargas

Ruta: **Carrera → Ingeniería Civil → Combinación de cargas**.

Esta herramienta combina dos tipos de carga en una **carga última de diseño**, con la fórmula:

**U = 1.2 · Carga muerta + 1.6 · Carga viva**

- **Carga muerta:** el peso propio de la estructura y de los elementos fijos (vigas, losas, acabados).
- **Carga viva:** las cargas que cambian con el uso (personas, muebles, equipos).

![Herramienta Combinación de cargas con carga muerta de 50 kN, carga viva de 30 kN y la carga última de diseño de 108.00 kN](./captura-02-combinacion-cargas.png)

**Qué ves en la captura:**

- **Carga muerta:** un campo numérico con sufijo «kN». Aquí está en `50.00 kN`.
- **Carga viva:** un campo numérico con sufijo «kN». Aquí está en `30.00 kN`.
- **Calcular:** el botón que realiza el cálculo.
- **Resultado:** debajo del botón aparece el texto `Carga última de diseño: 108.00 kN`.

**Cómo usarla:**

1. Escribe la **Carga muerta** en kN. El campo acepta valores de 0 a 100 000 y muestra 2 decimales.
2. Escribe la **Carga viva** en kN, con el mismo rango.
3. Pulsa **Calcular**. El resultado se muestra en kN con 2 decimales.

> **Nota:** el resultado no se actualiza solo. Si cambias una carga, vuelve a pulsar **Calcular**. Esta herramienta no tiene botón **Limpiar**.

### 2.3 Diseño Vial

Ruta: **Carrera → Ingeniería Civil → Diseño Vial**.

Calcula dos datos de un tramo de carretera:

- **Pendiente (%):** qué tanto sube o baja la rasante. Se calcula como (elevación final − elevación inicial) / distancia horizontal × 100. Es negativa si el tramo baja.
- **Peralte:** la inclinación transversal de la calzada en una curva. Se calcula como V² / (g · R) − f, donde V es la velocidad de diseño en m/s (la herramienta convierte los km/h), g = 9.81 m/s², R es el radio de la curva y f la fricción lateral. **El peralte se muestra como número decimal, no como porcentaje:** `0.0860` equivale a 8.6 %.

![Herramienta Diseño Vial con elevaciones 100 y 105 m, distancia 200 m, velocidad 60 km/h, radio 120 m, fricción 0.15 y el resultado de pendiente y peralte](./captura-03-diseno-vial.png)

**Qué ves en la captura:**

- **Texto de ayuda** en la parte superior: indica que ingreses datos de rasante y curva.
- **Seis campos de entrada**, uno debajo del otro:
  - **Elevación inicial (m):** aquí `100`.
  - **Elevación final (m):** aquí `105`.
  - **Dist. horizontal (m):** aquí `200`.
  - **Vel. diseño (km/h):** aquí `60`.
  - **Radio curva (m):** aquí `120`.
  - **Fricción lateral:** viene con `0.15` ya escrito.
- **Dos botones:** **Calcular** y **Limpiar**.
- **Campo de resultado**, de solo lectura (muestra «—» mientras no hay cálculo). Aquí aparece `PENDIENTE: 2.50% | PERALTE: 0.0860`.
- Debajo hay una línea reservada para mensajes de error, en rojo, vacía cuando todo salió bien.

**Reglas de los datos:**

| Campo | Regla |
|---|---|
| Elevación inicial y final | Cualquier número (pueden ser negativos). |
| Dist. horizontal | Mayor que 0. |
| Vel. diseño | Mayor que 0. |
| Radio curva | Mayor que 0. |
| Fricción lateral | 0 o mayor. Si lo dejas vacío, se usa `0.15`. |

La herramienta no impone un límite superior a estos valores ni compara el resultado con una norma de diseño: solo calcula. Los valores admisibles de peralte y fricción los define el reglamento que uses en tu proyecto.

**Cómo usarla:**

1. Escribe las dos elevaciones y la distancia horizontal del tramo.
2. Escribe la velocidad de diseño y el radio de la curva.
3. Revisa la **Fricción lateral** (por defecto `0.15`).
4. Pulsa **Calcular**. La pendiente se muestra con 2 decimales y el peralte con 4.
5. Pulsa **Limpiar** para borrar las entradas y el resultado. **La fricción lateral se conserva** con el valor que tenga en ese momento.

> **Nota:** si el peralte sale **negativo**, significa que la fricción lateral por sí sola equilibra la fuerza en la curva a esa velocidad, y no hace falta peralte con ese cálculo básico.

## 3. Ejemplos completos de principio a fin

### Ejemplo 1 — Pandeo de una columna de acero biarticulada

**Datos de entrada:** módulo de elasticidad 200e9 Pa, momento de inercia 8.33e-6 m⁴, longitud 3.0 m, apoyo biarticulado.

1. Abre la ventana con `python -m chuspacalc.app`.
2. Entra en **Carrera → Ingeniería Civil → Carga Crítica de Euler**.
3. En **Módulo de elasticidad (Pa)** escribe `200e9`.
4. En **Momento de inercia (m⁴)** escribe `8.33e-6`.
5. En **Longitud (m)** escribe `3.0`.
6. Deja **Condición de apoyo** en **Biarticulada (K=1.0)**.
7. Pulsa **Calcular**.

**Resultado obtenido:** `1.8270e+06` N, es decir, unos 1 827 000 N.

### Ejemplo 2 — Columna de concreto empotrada-articulada

**Datos de entrada:** módulo de elasticidad 25e9 Pa, momento de inercia 0.0054 m⁴, longitud 4.5 m, apoyo empotrado-articulado.

1. Entra en **Carrera → Ingeniería Civil → Carga Crítica de Euler**.
2. Escribe `25e9`, `0.0054` y `4.5` en los tres campos.
3. En **Condición de apoyo** elige **Empotrada-Articulada (K=0.7)**.
4. Pulsa **Calcular**.

**Resultado obtenido:** `1.3428e+08` N.

### Ejemplo 3 — Carga de diseño de un entrepiso

**Datos de entrada:** carga muerta 120.5 kN y carga viva 80.25 kN.

1. Entra en **Carrera → Ingeniería Civil → Combinación de cargas**.
2. En **Carga muerta** escribe `120.5` y en **Carga viva** escribe `80.25`.
3. Pulsa **Calcular**.

**Resultado obtenido:** `Carga última de diseño: 273.00 kN`.

### Ejemplo 4 — Pendiente y peralte de un tramo de carretera

**Datos de entrada:** el tramo sube de la elevación 100 m a la 105 m en 200 m horizontales; la curva tiene 120 m de radio, velocidad de diseño 60 km/h y fricción 0.15.

1. Entra en **Carrera → Ingeniería Civil → Diseño Vial**.
2. Escribe `100`, `105`, `200`, `60` y `120` en los cinco primeros campos.
3. Deja la **Fricción lateral** en `0.15`.
4. Pulsa **Calcular**.

**Resultado obtenido:** `PENDIENTE: 2.50% | PERALTE: 0.0860` (pendiente de 2,5 % y peralte de 8,6 %).

### Ejemplo 5 — Tramo en bajada

**Datos de entrada:** el tramo baja de 350 m a 342 m en 160 m, con velocidad 80 km/h, radio 250 m y fricción 0.12.

1. En **Diseño Vial**, escribe `350`, `342`, `160`, `80` y `250`.
2. En **Fricción lateral** escribe `0.12`.
3. Pulsa **Calcular**.

**Resultado obtenido:** `PENDIENTE: -5.00% | PERALTE: 0.0814`. El signo negativo indica que el tramo baja.

## 4. Errores frecuentes y consejos prácticos

Los mensajes aparecen en rojo debajo de los campos. Si hay un error, el resultado queda vacío.

| Problema | Mensaje o síntoma | Qué hacer |
|---|---|---|
| Dejaste un campo vacío en Euler. | «Error: el campo modulo_elasticidad es obligatorio.» (o `momento_inercia`, o `longitud`) | Completa los tres campos antes de pulsar **Calcular**. |
| Escribiste texto o coma decimal en Euler (por ejemplo `8,33e-6`). | «Error: «8,33e-6» no es un número válido.» | Usa **punto** decimal: `8.33e-6`. |
| Escribiste 0 o un número negativo en Euler. | «Error: el valor de modulo_elasticidad debe ser positivo.» (o `momento_inercia`, o `longitud`) | Los tres valores deben ser mayores que cero. |
| Dejaste vacío un campo de Diseño Vial. | «Error: El campo 'radio_curva' es obligatorio.» (o el campo que falte) | Completa todos los campos. Solo la fricción puede quedar vacía. |
| Escribiste texto en un campo de Diseño Vial. | «Error: El campo 'velocidad_diseno' debe contener un número válido.» | Escribe solo números, con punto decimal. |
| Distancia, velocidad o radio igual a 0 o negativos en Diseño Vial. | «Error: El valor de 'distancia_horizontal' debe ser mayor que cero.» (o `radio_curva`, o `velocidad_diseno`) | Usa valores mayores que cero. |
| Fricción lateral negativa. | «Error: El valor de 'friccion_lateral' no puede ser menor que 0.0 (valor recibido: -0.1).» | Usa 0 o un valor positivo. |

**Consejos:**

- En Euler, el módulo de elasticidad va en **pascales**, no en GPa ni MPa. Si escribes `200` pensando en GPa, la herramienta **no muestra error** y el resultado sale 1 000 000 000 veces más pequeño. Escribe `200e9` para 200 GPa.
- El momento de inercia va en **m⁴**. Si lo tienes en cm⁴, divídelo entre 100 000 000 (`1e8`).
- El resultado de Euler es la carga a la que ocurre el pandeo, no una carga de trabajo. Para usarla en un diseño, aplica los factores de seguridad que pida tu norma.
- En Combinación de cargas, no escribas valores negativos: el campo no los acepta. Si superas 100 000 kN, el campo se queda en ese máximo.
- Recuerda que el peralte de Diseño Vial es un decimal: `0.0860` es 8.6 %.

## 5. Limitaciones actuales

El código de ChuspaCalc incluye cálculos de **terreno**, **área de sección** y **volumen de excavación**, pero **no están registrados como herramientas**, así que no se pueden abrir desde los menús de la ventana. Por eso este capítulo documenta solo las herramientas disponibles.

Además, **la línea de comandos todavía no ejecuta las herramientas de la carrera Civil**. Si escribes, por ejemplo:

```bash
python -m chuspacalc "Carga Crítica de Euler"
```

el programa responde que la herramienta «aún está en construcción y no está disponible». Lo mismo ocurre con **Combinación de cargas** y **Diseño Vial**. Por ahora, usa la ventana gráfica.

Puedes ver qué herramientas existen para esta carrera con:

```bash
python -m chuspacalc listar --carrera civil
```

Este comando muestra el título **Ingeniería Civil** con tres herramientas: Carga Crítica de Euler, Combinación de cargas y Diseño Vial.

## 6. Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 8 — Módulo Civil: estructuras](../08-modulo-civil-estructuras/README.md)
- [Capítulo siguiente: 10 — Módulo Eléctrica: básica](../10-modulo-electrica-basica/README.md)
