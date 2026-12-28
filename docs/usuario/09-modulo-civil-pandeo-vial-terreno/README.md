# Capítulo 09 — Módulo civil: pandeo, diseño vial y terreno

## 1. Propósito y qué aprenderás

Este capítulo explica las herramientas y funciones de cálculo de Ingeniería Civil disponibles en ChuspaCalc para estudiar el pandeo de columnas, combinar cargas, calcular parámetros básicos de diseño vial, obtener propiedades geométricas de secciones y estimar volúmenes de movimiento de tierras.

Al terminar sabrás:

- Calcular la carga crítica de pandeo de una columna mediante la fórmula de Euler.
- Identificar cómo influye la condición de apoyo en la carga crítica.
- Obtener combinaciones simplificadas de cargas mediante LRFD y ASD.
- Calcular la pendiente entre dos puntos y el peralte básico de una curva horizontal.
- Calcular áreas de secciones rectangulares, circulares y perfiles I y T.
- Calcular el momento de inercia de secciones y el radio de giro.
- Estimar volúmenes mediante el método de áreas extremas promedio y excavaciones rectangulares.
- Reconocer los errores de entrada y las limitaciones de las herramientas.

**Requisitos previos:**

- Haber instalado ChuspaCalc y tener el entorno virtual activo.
- Conocer la interfaz gráfica principal.
- Tener conocimientos básicos de estructuras, geometría y movimiento de tierras.

> **Importante:** este módulo contiene tres herramientas gráficas: Carga Crítica de Euler, Combinación de cargas y Diseño Vial. Las funciones de áreas, secciones, terreno y excavación se utilizan desde Python en la terminal; no tienen una ventana independiente en el menú.


## Navegación del manual

Este capítulo forma parte del [Manual de Usuario de ChuspaCalc](../README.md).

Para complementar su contenido, puedes consultar:

- [Capítulo 03 — Modo CLI y comandos](../03-modo-cli-y-comandos/README.md): uso de ChuspaCalc desde la terminal.
- [Capítulo 08 — Módulo civil: estructuras](../08-modulo-civil-estructuras/README.md): otras herramientas de Ingeniería Civil.
- [Capítulo 10 — Capítulo siguiente: eléctrica básica](../10-modulo-electrica-basica/README.md).
- [Capítulo 18 — Solución de problemas y FAQ](../18-solucion-de-problemas-y-faq/README.md): solución de errores frecuentes.

## 2. Cómo abrir las herramientas

### 2.1 Abrir la aplicación gráfica

Desde la raíz del proyecto, activa el entorno virtual y ejecuta:

```bash
source .venv/Scripts/activate
PYTHONPATH=src python -m chuspacalc.app
```

### 2.2 Consultar las herramientas civiles disponibles

Para consultar las herramientas registradas en la carrera Civil, ejecuta el siguiente comando desde la raíz del proyecto:

```bash
PYTHONPATH=src python -m chuspacalc listar --carrera civil
```

Actualmente se muestran las siguientes herramientas:

| Herramienta | Función |
|---|---|
| Carga Crítica de Euler | Calcula la carga crítica de pandeo de una columna. |
| Combinación de Cargas | Permite realizar la combinación de cargas estructurales mediante LRFD. |
| Diseño Vial | Calcula la pendiente y el peralte de una curva vial. |

### 2.3 Consideraciones generales

- Ejecutar los comandos desde la carpeta raíz del proyecto.
- Tener instalado Python y las dependencias necesarias.
- Activar el entorno virtual antes de ejecutar la aplicación.
- Utilizar valores numéricos válidos y respetar las unidades indicadas.
- Las capturas incluidas en esta documentación corresponden a pruebas realizadas en la aplicación gráfica.


### 2.4 Consulta de las herramientas desde la terminal (CLI)

Las herramientas civiles también aparecen en el listado de comandos de ChuspaCalc. Sin embargo, su presencia en la CLI no significa que permitan ejecutar cálculos mediante argumentos desde la terminal.

Para consultar las herramientas disponibles en la carrera Civil, ejecuta:

```bash
PYTHONPATH=src python -m chuspacalc listar --carrera civil
```

También puedes consultar la descripción de cada herramienta:

```bash
PYTHONPATH=src python -m chuspacalc "Carga Crítica de Euler"
PYTHONPATH=src python -m chuspacalc "Combinación de cargas"
PYTHONPATH=src python -m chuspacalc "Diseño Vial"
```

Estos comandos muestran el nombre y la descripción de cada herramienta.

**Importante:** actualmente, los cálculos de Carga Crítica de Euler, Combinación de cargas y Diseño Vial se realizan desde la aplicación gráfica. La CLI permite consultar estas herramientas, pero no ejecutar sus cálculos mediante parámetros.

Para conocer el funcionamiento general de la línea de comandos y las herramientas que sí permiten realizar cálculos desde ella, consulta el [Capítulo 03 — Modo CLI y comandos](../03-modo-cli-y-comandos/README.md).

## 3. Carga crítica de Euler (pandeo de columnas)

### 3.1 ¿Qué calcula?

La herramienta permite calcular la carga crítica de una columna antes de que se produzca el fenómeno de pandeo.

El cálculo utiliza la fórmula de Euler:

$$
P_{cr}=\frac{\pi^2EI}{(KL)^2}
$$

Donde:

- $P_{cr}$: carga crítica de pandeo, expresada en Newtons (N).
- $E$: módulo de elasticidad del material, expresado en Pa.
- $I$: momento de inercia de la sección transversal, expresado en m⁴.
- $L$: longitud de la columna, expresada en metros (m).
- $K$: factor de longitud efectiva, según las condiciones de apoyo.

### 3.2 Condiciones de apoyo

La herramienta contempla cuatro condiciones de apoyo:

| Condición de apoyo | Factor K |
|---|---:|
| Biarticulada | 1.0 |
| Empotrada - libre | 2.0 |
| Empotrada - empotrada | 0.5 |
| Empotrada - articulada | 0.7 |

El factor K modifica la longitud efectiva de la columna y, por tanto, influye directamente en el valor de la carga crítica.

### 3.3 Uso de la herramienta

Para utilizar la herramienta desde la aplicación gráfica:

1. Abrir la aplicación de ChuspaCalc.
2. En el menú **Carrera → Ingeniería Civil**, seleccionar **Carga Crítica de Euler**.
3. Introducir el módulo de elasticidad del material en Pa.
4. Introducir el momento de inercia en m⁴.
5. Introducir la longitud de la columna en metros.
6. Seleccionar la condición de apoyo correspondiente.
7. Presionar el botón **Calcular**.
8. Revisar el resultado obtenido en Newtons (N).

Para realizar una nueva operación, se puede utilizar el botón **Limpiar**.

### 3.4 Ejemplo práctico

Se desea calcular la carga crítica de una columna de acero con las siguientes características:

| Parámetro | Valor |
|---|---:|
| Módulo de elasticidad (E) | 200 × 10⁹ Pa |
| Momento de inercia (I) | 1 × 10⁻⁴ m⁴ |
| Longitud (L) | 4 m |
| Condición de apoyo | Biarticulada |
| Factor K | 1.0 |

Aplicando la fórmula de Euler:

$$
P_{cr}=\frac{\pi^2(200\times10^9)(1\times10^{-4})}{(1.0\times4)^2}
$$

**Resultado obtenido:**

$$
P_{cr}=1.2337\times10^7\ N
$$

La carga crítica calculada es aproximadamente 12.337.000 N (la aplicación muestra 1.2337e+07).

### 3.5 Resultado en la aplicación gráfica

La siguiente imagen muestra el resultado obtenido al introducir los valores del ejemplo anterior:

![Ventana de Carga Crítica de Euler con E = 200e9, I = 1e-4, L = 4 y resultado 1.2337e+07 N](./captura-01-euler-biarticulada.png)

En la captura se ven los campos de módulo de elasticidad, momento de inercia y longitud, la condición de apoyo, los botones **Calcular** y **Limpiar**, y el resultado 1.2337e+07 en **Carga crítica (N)**.

## 4. Combinación de cargas (LRFD y ASD)

### 4.1 ¿Qué calcula?

La herramienta permite realizar combinaciones básicas de cargas estructurales para estimar los efectos de las cargas permanentes y variables sobre una estructura.

Se consideran dos métodos de combinación:

- **LRFD (Load and Resistance Factor Design):** utiliza factores de mayoración para las cargas.
- **ASD (Allowable Stress Design):** utiliza una combinación básica de cargas sin factores de mayoración.

Donde:

- $D$: carga muerta o permanente.
- $L$: carga viva o variable.

### 4.2 Métodos de combinación

**a) Método LRFD**

La combinación implementada utiliza la siguiente expresión:

$$
U=1.2D+1.6L
$$

Donde:

- $U$: carga última combinada.
- $D$: carga muerta.
- $L$: carga viva.

**b) Método ASD**

La combinación básica implementada utiliza:

$$
U=D+L
$$

Este método suma directamente las cargas muerta y viva.

**Importante:** estas expresiones corresponden a las combinaciones simplificadas implementadas en ChuspaCalc y no representan todas las combinaciones exigidas por las normas de diseño estructural.

### 4.3 Uso de la herramienta gráfica

La herramienta gráfica permite realizar la combinación de cargas mediante el método LRFD.

Para utilizarla:

1. Abrir la aplicación gráfica de ChuspaCalc.
2. En el menú **Carrera → Ingeniería Civil**, seleccionar **Combinación de cargas**.
3. Introducir el valor de la carga muerta (D), en kN.
4. Introducir el valor de la carga viva (L), en kN.
5. Presionar el botón **Calcular**.
6. Revisar el resultado de la combinación en kN.

Para un nuevo cálculo, cambia los valores y presiona **Calcular** otra vez.

### 4.4 Ejemplo práctico

Se desea calcular la combinación de cargas de una estructura que presenta los siguientes valores:

| Parámetro | Valor |
|---|---:|
| Carga muerta (D) | 100 kN |
| Carga viva (L) | 50 kN |

**a) Cálculo mediante LRFD**

Aplicando la fórmula:

$$
U=1.2D+1.6L
$$

Reemplazando los valores:

$$
U=1.2(100)+1.6(50)
$$

$$
U=120+80
$$

$$
\boxed{U=200\ kN}
$$

**b) Cálculo mediante ASD**

Aplicando la fórmula:

$$
U=D+L
$$

Reemplazando los valores:

$$
U=100+50
$$

$$
\boxed{U=150\ kN}
$$

**Resultados obtenidos:**

| Método | Carga combinada |
|---|---:|
| LRFD | 200 kN |
| ASD | 150 kN |

### 4.5 Resultado en la aplicación gráfica

La siguiente imagen muestra el resultado obtenido en la aplicación gráfica utilizando el método LRFD y los valores del ejemplo anterior:

![Ventana de Combinación de cargas con 100 kN de carga muerta, 50 kN de carga viva y resultado de 200 kN](./captura-02-combinacion-cargas.png)

En la captura se ven los campos **Carga muerta** (100,00 kN) y **Carga viva** (50,00 kN), el botón **Calcular** y el texto «Carga última de diseño: 200.00 kN».

### 4.6 Consideraciones y limitaciones

- Los valores de carga deben introducirse en kN cuando se utiliza la interfaz gráfica.
- Las cargas deben ser valores numéricos no negativos.
- La herramienta gráfica implementa la combinación LRFD.
- El método ASD está disponible como función de cálculo desde Python, pero no cuenta con una ventana independiente en la aplicación gráfica.
- Las combinaciones implementadas son simplificadas y no sustituyen un análisis estructural completo ni la aplicación de todas las combinaciones de una normativa específica.

## 5. Diseño vial

### 5.1 ¿Qué calcula?

La herramienta de Diseño Vial permite realizar cálculos básicos relacionados con el diseño geométrico de una vía, considerando la pendiente longitudinal del terreno y el peralte de una curva horizontal.

Los parámetros calculados son:

- **Pendiente:** representa la inclinación del terreno entre dos puntos.
- **Peralte:** representa la inclinación transversal que se aplica en una curva horizontal para ayudar a contrarrestar el efecto de la fuerza centrífuga sobre los vehículos.

### 5.2 Fórmulas utilizadas

**a) Cálculo de la pendiente**

La pendiente se calcula mediante la diferencia entre la elevación final y la elevación inicial, dividida entre la distancia horizontal:

$$
P=\frac{H_f-H_i}{D}\times100
$$

Donde:

- $P$: pendiente expresada en porcentaje (%).
- $H_f$: elevación final, en metros.
- $H_i$: elevación inicial, en metros.
- $D$: distancia horizontal, en metros.

**b) Cálculo del peralte**

La herramienta convierte la velocidad de km/h a m/s y aplica:

Donde:

- $e$: peralte calculado.
- $v$: velocidad de diseño, en km/h.
- $R$: radio de la curva horizontal, en metros.
- $f$: factor de fricción lateral.

$$
e=\frac{(v/3.6)^2}{9.81R}-f
$$

### 5.3 Uso de la herramienta gráfica

Para utilizar la herramienta:

1. Abrir la aplicación gráfica de ChuspaCalc.
2. En el menú **Carrera → Ingeniería Civil**, seleccionar **Diseño Vial**.
3. Introducir la elevación inicial, en metros.
4. Introducir la elevación final, en metros.
5. Introducir la distancia horizontal, en metros.
6. Introducir la velocidad de diseño, en km/h.
7. Introducir el radio de la curva, en metros.
8. Verificar el factor de fricción lateral (por defecto, 0.15).
9. Presionar el botón **Calcular**.
10. Revisar los resultados de pendiente y peralte.

El botón **Limpiar** permite borrar los datos introducidos para realizar un nuevo cálculo.

### 5.4 Ejemplo práctico

Se desea calcular la pendiente de un tramo de carretera y el peralte de una curva horizontal con los siguientes datos:

| Parámetro | Valor |
|---|---:|
| Elevación inicial | 100 m |
| Elevación final | 105 m |
| Distancia horizontal | 200 m |
| Velocidad de diseño | 60 km/h |
| Radio de la curva | 120 m |
| Factor de fricción lateral | 0.15 |

**a) Cálculo de la pendiente**

Aplicando la fórmula:

$$
P=\frac{H_f-H_i}{D}\times100
$$

Reemplazando los valores:

$$
P=\frac{105-100}{200}\times100
$$

$$
P=\frac{5}{200}\times100
$$

$$
\boxed{P=2.50\%}
$$

**b) Cálculo del peralte**

Aplicando la fórmula:

$$
e=\frac{(v/3.6)^2}{9.81R}-f
$$

Reemplazando los valores:

$$
e=\frac{(60/3.6)^2}{9.81(120)}-0.15
$$

$$
\boxed{e\approx0.0860}
$$

**Resultados obtenidos:**

| Parámetro | Resultado |
|---|---:|
| Pendiente | 2.50 % |
| Peralte | 0.0860 |

### 5.5 Resultado en la aplicación gráfica

La siguiente imagen muestra el resultado obtenido al introducir los valores del ejemplo anterior:

![Ventana de Diseño Vial con pendiente 2.50 % y peralte 0.0860](./captura-03-diseno-vial.png)

En la captura se ven los seis campos de datos, los botones **Calcular** y **Limpiar**, y el resultado «PENDIENTE: 2.50% | PERALTE: 0.0860».

### 5.6 Consideraciones y limitaciones

- Las elevaciones y la distancia horizontal deben expresarse en metros.
- La distancia horizontal debe ser mayor que cero.
- La velocidad de diseño debe introducirse en km/h.
- El radio de la curva debe ser mayor que cero.
- El factor de fricción lateral tiene un valor predeterminado de 0.15.
- La pendiente puede ser positiva o negativa, dependiendo de si el terreno asciende o desciende.
- El peralte calculado puede resultar negativo cuando los parámetros introducidos producen ese resultado. Esto debe interpretarse como una limitación del cálculo simplificado y no como una recomendación de diseño.
- Los resultados son orientativos y no sustituyen un diseño vial completo conforme a la normativa técnica correspondiente.

## 6. Cálculo de áreas y propiedades geométricas

### 6.1 ¿Qué calcula?

ChuspaCalc dispone de funciones para calcular áreas de secciones geométricas y propiedades utilizadas en el análisis de elementos estructurales.

Estas funciones permiten trabajar con:

- Secciones rectangulares.
- Secciones circulares.
- Secciones circulares huecas.
- Perfiles estructurales tipo I.
- Perfiles estructurales tipo T.
- Momentos de inercia.
- Radios de giro.

**Importante:** estas funciones se utilizan desde Python en la terminal. No cuentan con una ventana independiente en la aplicación gráfica.

### 6.2 Cálculo de áreas

**a) Área rectangular**

Permite calcular el área de una sección rectangular mediante su base y altura.

$$
A=b\times h
$$

Donde:

- $A$: área de la sección.
- $b$: base.
- $h$: altura.

**b) Área circular**

Calcula el área de una sección circular a partir de su radio.

$$
A=\pi r^2
$$

Donde:

- $A$: área circular.
- $r$: radio de la sección.

**c) Área circular hueca**

Permite calcular el área de una sección circular que tiene un espacio vacío en su interior.

$$
A=\pi(R^2-r^2)
$$

Donde:

- $R$: radio exterior.
- $r$: radio interior.

**d) Área de perfil I**

Calcula el área de un perfil estructural tipo I mediante la suma de las áreas de sus dos alas y su alma.

$$
A=2(b_a e_a)+h_a e_a'
$$

Donde:

- $b_a$: ancho de las alas.
- $e_a$: espesor de las alas.
- $h_a$: altura del alma.
- $e_a'$: espesor del alma.

**e) Área de perfil T**

Calcula el área de un perfil tipo T mediante la suma del área del ala y del alma.

$$
A=b_a e_a+h_a e_a'
$$

### 6.3 Momento de inercia y radio de giro

**a) Momento de inercia rectangular**

La función permite calcular el momento de inercia de un rectángulo respecto a su eje centroidal horizontal:

$$
I=\frac{bh^3}{12}
$$

Donde:

- $I$: momento de inercia.
- $b$: base.
- $h$: altura.

**b) Momento de inercia de perfil I**

La función calcula el momento de inercia de un perfil I considerando el alma, las dos alas y la distancia de cada ala al eje centroidal.

Para ello utiliza el teorema de ejes paralelos:

$$
I=I_{\text{alma}}+2(I_{\text{ala}}+A_{\text{ala}}d^2)
$$

Donde:

- $I_{\text{alma}}$: momento de inercia del alma.
- $I_{\text{ala}}$: momento de inercia de una de las alas.
- $A_{\text{ala}}$: área de una de las alas.
- $d$: distancia entre el centroide del ala y el eje centroidal del perfil.

**c) Radio de giro**

Permite calcular el radio de giro de una sección a partir de su momento de inercia y su área:

$$
r_g=\sqrt{\frac{I}{A}}
$$

Donde:

- $r_g$: radio de giro.
- $I$: momento de inercia.
- $A$: área de la sección.

### 6.4 Ejemplo práctico

Se desea calcular el área, el momento de inercia y el radio de giro de una sección rectangular con los siguientes datos:

| Parámetro | Valor |
|---|---:|
| Base | 0.20 m |
| Altura | 0.40 m |

**a) Cálculo del área**

$$
A=b\times h
$$

$$
A=0.20\times0.40
$$

$$
\boxed{A=0.08\ m^2}
$$

**b) Cálculo del momento de inercia**

$$
I=\frac{bh^3}{12}
$$

$$
I=\frac{0.20(0.40)^3}{12}
$$

$$
\boxed{I=0.00106667\ m^4}
$$

**c) Cálculo del radio de giro**

$$
r_g=\sqrt{\frac{I}{A}}
$$

$$
r_g=\sqrt{\frac{0.00106667}{0.08}}
$$

$$
\boxed{r_g\approx0.11547\ m}
$$

**Resultados obtenidos:**

| Propiedad | Resultado |
|---|---:|
| Área | 0.08 m² |
| Momento de inercia | 0.00106667 m⁴ |
| Radio de giro | 0.11547 m |

### 6.5 Uso de las funciones desde Python

Para utilizar estas funciones, primero activa el entorno virtual desde la raíz del proyecto:

```bash
source .venv/Scripts/activate
```

Después puedes ejecutar el siguiente ejemplo:

```bash
PYTHONPATH=src python -c "from chuspacalc.modulos.civil.area_seccion import area_rectangular, momento_inercia_rectangular, radio_giro; A=area_rectangular(0.20, 0.40); I=momento_inercia_rectangular(0.20, 0.40); print('Área:', A); print('Momento de inercia:', I); print('Radio de giro:', radio_giro(I, A))"
```

El comando realiza los tres cálculos utilizando las dimensiones del ejemplo anterior.

**Nota:** los valores de entrada deben expresarse en metros para obtener áreas en m² y momentos de inercia en m⁴.

### 6.6 Consideraciones y limitaciones

- Las dimensiones deben ser valores numéricos positivos.
- El radio interior de una sección circular hueca debe ser menor que el radio exterior.
- Las funciones trabajan con las dimensiones proporcionadas por el usuario.
- El momento de inercia depende del eje respecto al cual se realiza el cálculo.
- El radio de giro requiere un área positiva y un momento de inercia válido.
- Los resultados corresponden a propiedades geométricas y no representan por sí solos un análisis estructural completo.

## 7. Cálculo de volúmenes de terreno y excavación

### 7.1 ¿Qué calcula?

ChuspaCalc dispone de funciones que permiten estimar volúmenes relacionados con el movimiento de tierras y las excavaciones.

Estas funciones son:

- **Volumen por áreas extremas promedio:** calcula el volumen entre dos secciones transversales separadas por una distancia.
- **Volumen de excavación rectangular:** calcula el volumen de una excavación a partir de su longitud, ancho y profundidad.

**Importante:** estas funciones se ejecutan desde Python en la terminal y no cuentan con una ventana independiente en la aplicación gráfica.

### 7.2 Método de áreas extremas promedio

Este método permite estimar el volumen de terreno comprendido entre dos secciones transversales, utilizando sus áreas y la distancia que las separa.

La fórmula utilizada es:

$$
V=\frac{A_1+A_2}{2}\times L
$$

Donde:

- $V$: volumen de terreno, expresado en m³.
- $A_1$: área de la primera sección transversal, expresada en m².
- $A_2$: área de la segunda sección transversal, expresada en m².
- $L$: distancia entre las dos secciones, expresada en metros.

### 7.3 Ejemplo práctico: volumen por áreas extremas

Se desea calcular el volumen de terreno entre dos secciones transversales con los siguientes datos:

| Parámetro | Valor |
|---|---:|
| Área de la primera sección (A₁) | 12 m² |
| Área de la segunda sección (A₂) | 18 m² |
| Distancia entre secciones (L) | 20 m |

Aplicando la fórmula:

$$
V=\frac{A_1+A_2}{2}\times L
$$

Reemplazando los valores:

$$
V=\frac{12+18}{2}\times20
$$

$$
V=15\times20
$$

$$
\boxed{V=300\ m^3}
$$

**Resultado obtenido:** el volumen estimado de terreno es de 300 m³.

### 7.4 Volumen de excavación rectangular

Esta función permite calcular el volumen de una excavación con forma de prisma rectangular.

La fórmula utilizada es:

$$
V=L\times A\times P
$$

Donde:

- $V$: volumen de excavación, expresado en m³.
- $L$: longitud de la excavación, en metros.
- $A$: ancho de la excavación, en metros.
- $P$: profundidad de la excavación, en metros.

### 7.5 Ejemplo práctico: volumen de excavación

Se desea calcular el volumen de una excavación rectangular con las siguientes dimensiones:

| Parámetro | Valor |
|---|---:|
| Longitud | 10 m |
| Ancho | 4 m |
| Profundidad | 2.5 m |

Aplicando la fórmula:

$$
V=L\times A\times P
$$

Reemplazando los valores:

$$
V=10\times4\times2.5
$$

$$
\boxed{V=100\ m^3}
$$

**Resultado obtenido:** el volumen de excavación es de 100 m³.

### 7.6 Uso de las funciones desde Python

Para utilizar estas funciones, activa el entorno virtual desde la raíz del proyecto:

```bash
source .venv/Scripts/activate
```

**a) Calcular el volumen por áreas extremas promedio**

```bash
PYTHONPATH=src python -c "from chuspacalc.modulos.civil.terreno import volumen_areas_extremas; print(volumen_areas_extremas(12, 18, 20))"
```

Resultado esperado:

```text
300.0
```

**b) Calcular el volumen de excavación**

```bash
PYTHONPATH=src python -c "from chuspacalc.modulos.civil.volumen_excavacion import calcular_volumen_excavacion; print(calcular_volumen_excavacion(10, 4, 2.5))"
```

Resultado esperado:

```text
100.0
```

### 7.7 Consideraciones y limitaciones

- Las áreas deben expresarse en m².
- Las longitudes, anchos y profundidades deben expresarse en metros.
- Las áreas no deben ser negativas.
- La distancia entre secciones debe ser mayor que cero.
- Las dimensiones de una excavación deben ser mayores que cero.
- El método de áreas extremas promedio proporciona una estimación del volumen entre dos secciones.
- El cálculo de excavación considera una geometría rectangular uniforme.
- Los resultados no contemplan factores adicionales como esponjamiento, compactación, irregularidades del terreno o pérdidas de material.
- Para proyectos reales se deben realizar mediciones y verificaciones topográficas correspondientes.


## 8. Errores frecuentes, validaciones y limitaciones

### 8.1 Errores frecuentes al introducir datos

Al utilizar las herramientas y funciones de ChuspaCalc pueden presentarse errores cuando los datos introducidos no cumplen las condiciones necesarias para realizar los cálculos.

Los errores más frecuentes son:

| Error | Causa | Solución |
|---|---|---|
| Introducir una longitud igual a cero | La longitud no permite realizar el cálculo correspondiente. | Introducir una longitud mayor que cero. |
| Introducir valores negativos en dimensiones | Las dimensiones geométricas no pueden ser negativas. | Verificar y corregir las dimensiones. |
| Utilizar un radio interior mayor o igual al exterior | La geometría de la sección circular hueca no es válida. | Introducir un radio interior menor que el exterior. |
| Introducir áreas negativas | Las áreas representan superficies y no deben ser negativas. | Utilizar valores de área iguales o mayores que cero. |
| Introducir valores no numéricos | El cálculo requiere datos numéricos. | Introducir números válidos. |
| Utilizar unidades incorrectas | Los resultados pueden ser incorrectos si no se respetan las unidades esperadas. | Verificar las unidades indicadas en cada herramienta. |

### 8.2 Validaciones de las funciones

Las funciones del módulo civil realizan diferentes comprobaciones sobre los datos recibidos.

| Herramienta o función | Validaciones principales |
|---|---|
| Carga crítica de Euler | Comprueba que los parámetros numéricos sean válidos y que las dimensiones utilizadas sean positivas. |
| Combinación de cargas | Comprueba que las cargas muerta y viva sean valores numéricos finitos y no negativos. |
| Diseño vial | Comprueba que la distancia horizontal sea positiva y que los datos numéricos sean válidos. |
| Áreas y propiedades geométricas | Comprueba que las dimensiones sean positivas y que el radio interior sea menor que el exterior. |
| Volumen por áreas extremas | Comprueba que las áreas no sean negativas y que la distancia entre secciones sea positiva. |
| Volumen de excavación | Comprueba que las dimensiones sean valores numéricos positivos. |

**Nota:** las validaciones pueden variar entre la interfaz gráfica y las funciones utilizadas directamente desde Python.

### 8.3 Limitaciones conocidas

El módulo civil contiene herramientas de cálculo básico y presenta las siguientes limitaciones:

- La herramienta de Euler utiliza la fórmula clásica de pandeo y no contempla todos los factores que intervienen en el diseño real de una columna.
- La combinación LRFD implementada utiliza la expresión simplificada $U=1.2D+1.6L$.
- La combinación ASD está disponible como función de Python, pero no cuenta con una ventana gráfica independiente.
- Los factores de mayoración de la función LRFD no cuentan actualmente con una validación específica para comprobar que sean positivos.
- El diseño vial realiza cálculos básicos de pendiente y peralte, pero no constituye un diseño geométrico vial completo.
- Las funciones de áreas, perfiles, momentos de inercia y radio de giro no cuentan con una interfaz gráfica independiente.
- El cálculo de volúmenes no contempla automáticamente factores de esponjamiento, compactación ni irregularidades del terreno.
- Las herramientas no sustituyen la revisión de un profesional ni la aplicación de las normas técnicas correspondientes a un proyecto real.

### 8.4 Recomendaciones para evitar errores

Para obtener resultados correctos se recomienda:

1. Verificar los datos antes de realizar cada cálculo.
2. Utilizar las unidades indicadas en cada herramienta.
3. Evitar introducir dimensiones iguales a cero o negativas cuando se requieren valores positivos.
4. Comprobar que los radios y las dimensiones correspondan a la geometría de la sección.
5. Revisar las fórmulas utilizadas y comparar los resultados con cálculos manuales.
6. Utilizar valores de entrada adecuados para el problema que se desea resolver.
7. No utilizar los resultados simplificados como único criterio para tomar decisiones en proyectos reales.

### 8.5 Resultados de las pruebas manuales

Durante las pruebas manuales del módulo civil se ejecutaron 34 casos de prueba, con los siguientes resultados:

| Estado de las pruebas | Cantidad |
|---|---:|
| Pruebas aprobadas | 31 |
| Pruebas fallidas | 2 |
| Pruebas bloqueadas | 1 |
| **Total** | **34** |

Las observaciones principales fueron:

- **Pruebas fallidas:** se identificaron dos casos relacionados con la falta de validación de los factores de la combinación LRFD.
- **Prueba bloqueada:** correspondió a una combinación de cargas sísmicas que todavía no se encuentra implementada.

Estos resultados permiten identificar aspectos que deben mejorarse en futuras versiones del módulo.

## 9. Conclusiones y documentación complementaria

### 9.1 Conclusiones

El módulo civil de ChuspaCalc reúne herramientas y funciones que permiten realizar cálculos básicos relacionados con la ingeniería civil.

A través de este capítulo se explicó el funcionamiento de las herramientas y los procedimientos necesarios para utilizarlas.

Los principales aprendizajes son:

- Aplicar la fórmula de Euler para calcular la carga crítica de pandeo de una columna.
- Comprender la influencia de las condiciones de apoyo sobre la carga crítica.
- Realizar combinaciones simplificadas de cargas mediante los métodos LRFD y ASD.
- Calcular la pendiente longitudinal y el peralte básico de una curva horizontal.
- Obtener áreas y propiedades geométricas de diferentes secciones estructurales.
- Calcular momentos de inercia y radios de giro.
- Estimar volúmenes de terreno mediante el método de áreas extremas promedio.
- Calcular volúmenes de excavaciones rectangulares.
- Identificar errores de entrada, validaciones y limitaciones de las funciones.

Las herramientas facilitan la realización de cálculos básicos y permiten comprobar resultados mediante ejemplos prácticos. Sin embargo, sus resultados deben interpretarse considerando las limitaciones de cada función y las normas técnicas aplicables.

### 9.2 Archivos relacionados

Para consultar el funcionamiento y las pruebas del módulo civil, se pueden revisar los siguientes recursos del proyecto:

| Recurso | Descripción |
|---|---|
| `src/chuspacalc/modulos/civil/` | Contiene las funciones y módulos de cálculo civil. |
| `tests/` | Contiene las pruebas automatizadas del proyecto. |
| `tests/reportes/ejecucion-modulo-civil-pandeo-vial-terreno.md` | Contiene los casos de prueba manuales, sus resultados y las observaciones identificadas. |
| `docs/usuario/09-modulo-civil-pandeo-vial-terreno/` | Contiene las capturas utilizadas en este capítulo. |

### 9.3 Recomendaciones finales

- Consultar las unidades antes de introducir los datos.
- Comprobar los resultados mediante operaciones manuales cuando sea necesario.
- Revisar las condiciones de apoyo y los parámetros utilizados en cada cálculo.
- Mantener actualizada la documentación cuando se incorporen nuevas funciones.
- Realizar pruebas después de modificar el código para comprobar que las herramientas continúen funcionando correctamente.

### 9.4 Referencia a las pruebas del módulo

Los resultados de las pruebas manuales del módulo civil se encuentran documentados en el informe:

`tests/reportes/ejecucion-modulo-civil-pandeo-vial-terreno.md`

Este documento contiene los casos ejecutados, los resultados obtenidos y las observaciones identificadas durante la revisión del módulo.

