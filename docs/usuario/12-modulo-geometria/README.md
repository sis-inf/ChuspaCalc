# Capítulo 12 — Módulo geometría

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica las herramientas del módulo de Geometría de ChuspaCalc: el cálculo de áreas de figuras básicas, la resolución de triángulos con la ley de cosenos y la ley de senos, las transformaciones geométricas de un punto en el plano (rotar, trasladar y escalar) y las figuras compuestas. Para cada una verás qué calcula, qué datos se escriben, en qué unidad y cómo leer el resultado.

**Al terminar sabrás:**

- Calcular el área de un triángulo, un círculo, un rectángulo o un trapecio.
- Hallar los ángulos de un triángulo a partir de sus tres lados.
- Rotar un punto del plano alrededor de un centro y leer sus nuevas coordenadas.
- Saber qué reglas debe cumplir la lista de figuras de una figura compuesta.
- Reconocer los mensajes de error más comunes y corregirlos.

**Requisitos previos:**

- Haber completado el [Capítulo 01](../01-instalacion-y-primer-inicio/README.md): ChuspaCalc instalado y entorno virtual activo.
- Conocer la [interfaz gráfica principal](../02-interfaz-grafica-principal/README.md).
- Conocer, a nivel básico, qué son el área, un ángulo y las coordenadas X e Y de un punto.

> **Nota importante:** las cuatro herramientas de este capítulo tienen ventana propia. Se abren desde el menú **Carrera > Geometría** y no necesitan comandos en la terminal.

## 2. Explicación detallada paso a paso

### 2.1 Cómo abrir las herramientas

Con el entorno virtual activo, abre la ventana de ChuspaCalc con:

```text
python -m chuspacalc.app
```

En la barra de menús (**Archivo**, **Carrera**, **Herramientas**, **Ayuda**) entra en **Carrera > Geometría** y elige una de las herramientas:

| Herramienta | Qué hace |
|---|---|
| Cálculo de áreas | Calcula el área de un triángulo, un círculo, un rectángulo o un trapecio. |
| Resolución de triángulos | Calcula triángulos usando la ley de cosenos y la ley de senos. |
| Transformaciones Geométricas | Rota, traslada y escala puntos en el plano cartesiano. |
| Figuras compuestas | Calcula el área y el volumen de una figura formada por varias figuras. |

El formulario de la herramienta aparece en la ventana. En la barra inferior se lee el texto «Herramienta activa: …» con el nombre de la herramienta abierta.

### 2.2 Unidades

| Magnitud | Unidad | Dónde se usa |
|---|---|---|
| Longitud (base, altura, radio) | metros (m) | Cálculo de áreas |
| Área (resultado) | metros cuadrados (m²) | Cálculo de áreas |
| Ángulo | grados (°) | Resolución de triángulos y transformaciones |
| Coordenadas X e Y | sin unidad | Transformaciones |

> **Advertencia:** los ángulos se escriben y se leen en **grados**, no en radianes.

### 2.3 Cálculo de áreas

Esta herramienta calcula el área de una figura a partir de sus medidas. En la ventana verás:

- La lista desplegable **Figura:** con cuatro opciones: **Triángulo**, **Círculo**, **Rectángulo** y **Trapecio**.
- Las casillas de datos de la figura elegida, todas en metros:

| Figura | Datos que se escriben |
|---|---|
| Triángulo | Base (m) y Altura (m) |
| Círculo | Radio (m) |
| Rectángulo | Base (m) y Altura (m) |
| Trapecio | Base mayor (m), Base menor (m) y Altura (m) |

- El botón **Calcular área**.
- La casilla **Resultado:**, con la unidad **m²** a su derecha.

**Cómo usarla:**

1. Elige la figura en la lista desplegable.
2. Escribe los datos que pide la figura.
3. Pulsa **Calcular área**.
4. Lee el área en **Resultado:**, que se muestra con 6 decimales.

![Ventana de ChuspaCalc con la herramienta Cálculo de áreas: figura Círculo, radio 5 m y resultado 78.540000 m²](./captura-01-calculo-areas.png)

*Captura 1: herramienta Cálculo de áreas con un círculo de radio 5 m.*

**Qué ves en pantalla:**

- Arriba, la barra de título **ChuspaCalc** y los menús **Archivo**, **Carrera**, **Herramientas** y **Ayuda**.
- La lista **Figura:** con «Círculo» elegido.
- La casilla **Radio (m):** con el valor `5`.
- El botón **Calcular área** a todo lo ancho.
- Abajo, **Resultado:** `78.540000` y, a la derecha, la unidad `m²`.

El resultado se comprueba así: π × 5² = π × 25 ≈ 78.54 m².

### 2.4 Resolución de triángulos

Esta herramienta calcula los ángulos de un triángulo. En la ventana verás:

- Una lista desplegable con dos modos:
  - «Tres lados (ley de cosenos)»
  - «Un lado y dos ángulos (ley de senos)»
- Tres casillas para escribir los datos.
- El botón **Resolver**.
- Debajo, el resultado.

**Cómo usarla con tres lados:**

1. Elige «Tres lados (ley de cosenos)» en la lista.
2. Escribe la longitud de los tres lados, uno en cada casilla.
3. Pulsa **Resolver**.
4. Lee los tres ángulos, **Ángulo A**, **Ángulo B** y **Ángulo C**, en grados.

El ángulo más grande siempre queda frente al lado más largo. Los tres ángulos de un triángulo suman 180°.

El segundo modo, «Un lado y dos ángulos (ley de senos)», se usa igual: se elige en la lista, se escriben los datos en las casillas y se pulsa **Resolver**.

![Ventana de ChuspaCalc con la herramienta Resolución de triángulos: lados 3, 4 y 5 y ángulos A 36.87°, B 53.13° y C 90.0°](./captura-02-resolucion-triangulos.png)

*Captura 2: resolución de un triángulo con lados 3, 4 y 5.*

**Qué ves en pantalla:**

- Arriba, la lista desplegable con el modo «Tres lados (ley de cosenos)».
- Debajo, tres casillas con los valores `3`, `4` y `5`.
- El botón **Resolver** a todo lo ancho.
- Abajo, el resultado: **Ángulo A:** `36.87°`, **Ángulo B:** `53.13°` y **Ángulo C:** `90.0°`.

Se comprueba así: 36.87° + 53.13° + 90° = 180°. El triángulo de lados 3, 4 y 5 es un triángulo rectángulo, y su ángulo recto queda frente al lado más largo.

### 2.5 Transformaciones geométricas

Esta herramienta transforma un punto del plano cartesiano. Permite **rotar**, **trasladar** y **escalar** puntos.

En la ventana verás:

- Las casillas **Coordenada X:** y **Coordenada Y:** con el punto de partida.
- La lista **Transformación:** para elegir el tipo de transformación.
- Los datos propios de la transformación elegida. Para **Rotar** son **Ángulo (grados):**, **Centro X:** y **Centro Y:**.
- El botón **Aplicar transformación**.
- Debajo, el resultado con las nuevas coordenadas: `Resultado: X = …, Y = …`.

**Cómo rotar un punto:**

1. Escribe las coordenadas del punto en **Coordenada X:** y **Coordenada Y:**.
2. En **Transformación:** elige **Rotar**.
3. Escribe el ángulo de giro en **Ángulo (grados):**.
4. Escribe el punto alrededor del cual gira en **Centro X:** y **Centro Y:**. Con el centro en `0` y `0` el punto gira alrededor del origen.
5. Pulsa **Aplicar transformación**.
6. Lee las nuevas coordenadas en **Resultado:**.

Las casillas numéricas muestran 4 decimales (por ejemplo `90,0000`) y el resultado también se muestra con 4 decimales. La herramienta rechaza los valores fuera de rango: las coordenadas tienen un límite de 1 000 000 y el ángulo, de 360 000 grados.

![Ventana de ChuspaCalc con la herramienta Transformaciones: punto (1, 0), rotación de 90 grados con centro (0, 0) y resultado X = 0.0000, Y = 1.0000](./captura-03-transformaciones.png)

*Captura 3: rotación del punto (1, 0) en 90° alrededor del origen.*

**Qué ves en pantalla:**

- Las casillas **Coordenada X:** `1,0000` y **Coordenada Y:** `0,0000`.
- La lista **Transformación:** con «Rotar» elegido.
- Los datos de la rotación: **Ángulo (grados):** `90,0000`, **Centro X:** `0,0000` y **Centro Y:** `0,0000`.
- El botón **Aplicar transformación**.
- Abajo, el resultado: `Resultado: X = 0.0000, Y = 1.0000`.
- En la barra inferior, «Herramienta activa: HerramientaTransformaciones», que indica qué herramienta está abierta.

El punto (1, 0) girado 90° alrededor del origen queda en (0, 1). Un ángulo positivo gira en sentido antihorario.

### 2.6 Figuras compuestas

Esta herramienta calcula el área y el volumen de una figura formada por varias figuras simples. Cada figura de la lista puede **sumarse** a la figura total o **restarse** de ella (por ejemplo, un agujero).

Cada figura se describe con tres datos:

| Dato | Qué es | Regla |
|---|---|---|
| `tipo` | El nombre de la figura | Debe ser un texto. |
| `parametros` | Las medidas de la figura | No puede estar vacío; cada medida debe ser un número finito **mayor que cero**. |
| `operacion` | Qué se hace con la figura | `sumar` o `restar`. Es opcional: si no se escribe, se usa `sumar`. |

La lista debe tener **al menos una figura**.

## 3. Ejemplos completos de principio a fin

### Ejemplo 1: área de un círculo de radio 5 m

**Datos:** un círculo de 5 m de radio. ¿Qué área tiene?

1. Activa el entorno virtual y ejecuta `python -m chuspacalc.app`.
2. Abre **Carrera > Geometría > Cálculo de áreas**.
3. En la lista **Figura:** elige **Círculo**.
4. En **Radio (m):** escribe `5`.
5. Pulsa **Calcular área**.

**Resultado exacto:** en **Resultado:** aparece `78.540000` m².

**Cómo leerlo:** el círculo ocupa unos 78.54 metros cuadrados. (Ver la Captura 1.)

### Ejemplo 2: ángulos de un triángulo de lados 3, 4 y 5

**Datos:** un triángulo cuyos lados miden 3, 4 y 5. ¿Cuánto miden sus ángulos?

1. Con la ventana abierta, entra en **Carrera > Geometría > Resolución de triángulos**.
2. En la lista elige «Tres lados (ley de cosenos)».
3. Escribe `3` en la primera casilla, `4` en la segunda y `5` en la tercera.
4. Pulsa **Resolver**.

**Resultado exacto:**

```text
Ángulo A: 36.87°
Ángulo B: 53.13°
Ángulo C: 90.0°
```

**Cómo leerlo:** el triángulo tiene un ángulo recto (90°), frente al lado más largo, y dos ángulos agudos que completan los 180°. (Ver la Captura 2.)

### Ejemplo 3: rotar el punto (1, 0) en 90° alrededor del origen

**Datos:** el punto (1, 0) se gira 90° alrededor del origen (0, 0). ¿Dónde queda?

1. Con la ventana abierta, entra en **Carrera > Geometría > Transformaciones Geométricas**.
2. En **Coordenada X:** escribe `1` y en **Coordenada Y:** escribe `0`.
3. En la lista **Transformación:** elige **Rotar**.
4. En **Ángulo (grados):** escribe `90`.
5. Deja **Centro X:** y **Centro Y:** en `0`.
6. Pulsa **Aplicar transformación**.

**Resultado exacto:** `Resultado: X = 0.0000, Y = 1.0000`.

**Cómo leerlo:** el punto pasó de (1, 0) a (0, 1): giró un cuarto de vuelta en sentido antihorario. (Ver la Captura 3.)

## 4. Errores frecuentes y consejos prácticos

| Problema | Causa | Solución |
|---|---|---|
| `ModuleNotFoundError: No module named 'chuspacalc'`, o la ventana no se abre | El entorno virtual no está activo. | Actívalo como en el Capítulo 01. |
| El punto no queda donde esperabas al rotarlo | El ángulo está en **grados** y un valor positivo gira en sentido antihorario; además, el giro es alrededor del centro indicado. | Revisa el signo del ángulo y los valores de **Centro X:** y **Centro Y:**. |
| `Debe haber al menos una figura.` (figuras compuestas) | La lista de figuras está vacía. | Agrega al menos una figura. |
| `Figura 0: falta la clave 'tipo'.` o `Figura 0: falta la clave 'parametros'.` | Una figura no tiene todos sus datos. El número indica cuál figura falla (la primera es la 0). | Completa los datos de esa figura. |
| `Figura 0: 'parametros' debe ser un mapeo no vacío.` | La figura no tiene medidas. | Escribe al menos una medida. |
| `... debe ser mayor que cero ...` | Una medida vale 0 o es negativa. | Escribe un valor positivo. |
| `Figura 0: operación no válida '...'. Use una de: sumar, restar.` | La operación no es `sumar` ni `restar`. | Escribe `sumar` o `restar`. |

**Consejos:**

- Escribe las longitudes siempre en metros y los ángulos en grados.
- Comprueba un triángulo con una cuenta rápida: los tres ángulos deben sumar 180°.
- Comprueba un círculo con π × radio²: con radio 5 debe dar cerca de 78.54.
- Para probar la rotación, gira el punto (1, 0) en 90° alrededor del origen: debe quedar en (0, 1).

## 5. Navegación del manual

- Índice del manual: [../README.md](../README.md)
- Capítulo anterior: [11 — Módulo eléctrica: potencia AC](../11-modulo-electrica-potencia-ac/README.md)
- Capítulo siguiente: [13 — Módulo matemáticas y conversores](../13-modulo-matematicas-conversores/README.md)
