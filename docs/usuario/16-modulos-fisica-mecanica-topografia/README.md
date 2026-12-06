# Capítulo 16 — Módulos de Física, Mecánica y Topografía

> **Estado de este capítulo:** las fórmulas de **Física** (8), la de **Densidad** (Mecánica) y la de **Desnivel** (Topografía) ya existen en el código de ChuspaCalc, pero **todavía no aparecen en la ventana principal ni en el comando `listar`**. Por eso este capítulo las usa desde **Python**, en la terminal, y las capturas son de esa terminal. Los detalles están en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica diez cálculos sencillos de física, mecánica y topografía. En él aprenderás a:

1. Saber qué calcula cada fórmula, qué datos necesita y en qué unidades del Sistema Internacional (SI) se escriben.
2. Llamar a cada cálculo desde Python.
3. Leer el resultado y reconocer los mensajes de error y cómo solucionarlos.

**Requisitos previos**

- Tener ChuspaCalc instalado y funcionando (capítulo 01).
- Poder abrir una terminal en la carpeta del proyecto.
- Usar el Python donde está instalado ChuspaCalc. En los ejemplos aparece como `python`; si en tu equipo usas otra ruta, escríbela en su lugar.

## 2. Explicación detallada paso a paso

### 2.1 Cómo se usa cualquier cálculo

Cada cálculo es una función que recibe números y devuelve un número. Se usa con un comando de esta forma:

```text
python -c "from RUTA import FUNCION; print(FUNCION(dato1, dato2))"
```

- Usa el punto como separador decimal (`9.8`, no `9,8`).
- Los datos deben ser números, no texto entre comillas.
- Los datos van en el orden de las tablas de abajo.
- El programa **no convierte unidades** ni las revisa: tú escribes los datos ya en las unidades indicadas y el resultado sale en la unidad de salida de la tabla.

### 2.2 Las 8 fórmulas de Física

Las rutas empiezan con `chuspacalc.modulos.fisica.` seguida del nombre del archivo.

| Cálculo | Archivo → función | Fórmula |
|---|---|---|
| Dilatación lineal | `dilatacion_lineal` → `calcular_dilatacion_lineal` | longitud inicial × coeficiente × cambio de temperatura |
| Energía cinética | `energia_cinetica` → `calcular_energia_cinetica` | (masa × velocidad²) / 2 |
| Fuerza elástica | `fuerza_elastica` → `calcular_fuerza_elastica` | −constante × deformación |
| Fuerza peso | `fuerza_peso` → `calcular_fuerza_peso` | masa × gravedad |
| Presión hidrostática | `presion_hidrostatica` → `calcular_presion_hidrostatica` | densidad × gravedad × profundidad |
| Torque | `torque` → `calcular_torque` | fuerza × distancia × seno(ángulo) |
| Trabajo mecánico | `trabajo_mecanico` → `calcular_trabajo_mecanico` | fuerza × desplazamiento × coseno(ángulo) |
| Velocidad media | `velocidad_media` → `calcular_velocidad_media` | desplazamiento / tiempo |

**Unidades de entrada y de salida (SI)**

| Cálculo | Datos de entrada, en orden | Resultado |
|---|---|---|
| Dilatación lineal | longitud inicial (m), coeficiente de dilatación (1/°C), cambio de temperatura (°C) | variación de longitud (m) |
| Energía cinética | masa (kg), velocidad (m/s) | energía (J) |
| Fuerza elástica | constante del resorte (N/m), deformación (m) | fuerza (N) |
| Fuerza peso | masa (kg), gravedad (m/s²) | fuerza (N) |
| Presión hidrostática | densidad (kg/m³), gravedad (m/s²), profundidad (m) | presión (Pa) |
| Torque | fuerza (N), distancia (m), ángulo (grados) | torque (N·m) |
| Trabajo mecánico | fuerza (N), desplazamiento (m), ángulo (grados) | trabajo (J) |
| Velocidad media | desplazamiento (m), tiempo (s) | velocidad (m/s) |

Puntos importantes:

- **Los ángulos van en grados**, aunque el SI use radianes. Se comprobó con el torque: fuerza 10, distancia 2 y ángulo 90 dan `20.0`.
- **La fuerza elástica sale negativa a propósito:** indica que la fuerza del resorte se opone a la deformación.
- Los valores deben ser finitos. Cada cálculo rechaza además algunos valores, como se ve en la sección 4.

### 2.3 Densidad (Mecánica)

- Se importa con `from chuspacalc.modulos.mecanica.densidad import calcular_densidad`.
- Fórmula: **masa / volumen**.
- **Entrada:** masa (kg) y volumen (m³), en ese orden. **Salida:** densidad (kg/m³).
- La masa puede ser 0, pero no negativa. El volumen debe ser mayor que 0.

### 2.4 Desnivel (Topografía)

- Se importa con `from chuspacalc.modulos.topografia.desnivel import calcular_desnivel`.
- Fórmula: **cota final − cota inicial**. Se escribe primero la cota inicial.
- **Entrada:** cota inicial (m) y cota final (m). **Salida:** desnivel (m).
- El resultado es positivo si subes y **negativo si bajas**.

### 2.5 Captura 1: tres cálculos de física

![Terminal con el comando que calcula fuerza peso, torque y energía cinética, y debajo tres resultados: 98.0, 20.0 y 45.0](./captura-01-fisica.png)

**Qué ves en la captura:**

- La terminal con el comando que importa tres funciones de Física y las ejecuta.
- Debajo, tres líneas de resultado:
  - `Fuerza peso: 98.0`
  - `Torque: 20.0`
  - `Energia cinetica: 45.0`

### 2.6 Captura 2: densidad y desnivel

![Terminal con el comando que calcula densidad y desnivel, y debajo dos resultados: 250.0 y -50](./captura-02-densidad-desnivel.png)

**Qué ves en la captura:**

- La terminal con el comando que importa Densidad y Desnivel y las ejecuta.
- Debajo, dos líneas de resultado:
  - `Densidad: 250.0`
  - `Desnivel: -50`

## 3. Ejemplos completos de principio a fin

### Ejemplo 1 — Peso, torque y energía cinética

**Datos de entrada**

| Cálculo | Datos |
|---|---|
| Fuerza peso | masa = 10 kg, gravedad = 9.8 m/s² |
| Torque | fuerza = 10 N, distancia = 2 m, ángulo = 90° |
| Energía cinética | masa = 10 kg, velocidad = 3 m/s |

**Pasos**

1. Abre una terminal en la carpeta del proyecto.
2. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.fisica.fuerza_peso import calcular_fuerza_peso as p; from chuspacalc.modulos.fisica.torque import calcular_torque as t; from chuspacalc.modulos.fisica.energia_cinetica import calcular_energia_cinetica as e; print('Fuerza peso:', p(10, 9.8)); print('Torque:', t(10, 2, 90)); print('Energia cinetica:', e(10, 3))"
```

3. Lee las tres líneas que aparecen (captura 1).

**Resultado exacto**

| Cálculo | Resultado |
|---|---|
| Fuerza peso | `98.0` N |
| Torque | `20.0` N·m |
| Energía cinética | `45.0` J |

### Ejemplo 2 — Densidad de un cuerpo y desnivel entre dos puntos

**Datos de entrada**

| Cálculo | Datos |
|---|---|
| Densidad | masa = 500 kg, volumen = 2 m³ |
| Desnivel | cota inicial = 2500 m, cota final = 2450 m |

**Pasos**

1. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as d; from chuspacalc.modulos.topografia.desnivel import calcular_desnivel as h; print('Densidad:', d(500, 2)); print('Desnivel:', h(2500, 2450))"
```

2. Lee las dos líneas que aparecen (captura 2).

**Resultado exacto**

| Cálculo | Resultado |
|---|---|
| Densidad | `250.0` kg/m³ |
| Desnivel | `-50` m (el segundo punto está 50 m más abajo) |

### Ejemplo 3 — Las otras cinco fórmulas de Física

En este ejemplo se calculan, una por una, las cinco fórmulas de Física que no aparecen en los ejemplos 1 y 2: dilatación lineal, fuerza elástica, presión hidrostática, trabajo mecánico y velocidad media.

**3a. Dilatación lineal de una barra**

- **Datos:** longitud inicial = 2 m, coeficiente = 0.000012 1/°C, cambio de temperatura = 50 °C.

1. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.fisica.dilatacion_lineal import calcular_dilatacion_lineal; print(calcular_dilatacion_lineal(2, 0.000012, 50))"
```

2. Lee la línea que aparece.

- **Resultado exacto:** `0.0012000000000000001` m. El valor real es 0.0012 m (1.2 mm); los decimales de más son un redondeo normal del computador.

**3b. Fuerza de un resorte**

- **Datos:** constante del resorte = 200 N/m, deformación = 0.1 m.

1. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.fisica.fuerza_elastica import calcular_fuerza_elastica; print(calcular_fuerza_elastica(200, 0.1))"
```

2. Lee la línea que aparece.

- **Resultado exacto:** `-20.0` N. El signo negativo indica que la fuerza se opone a la deformación.

**3c. Presión a cierta profundidad**

- **Datos:** densidad = 1000 kg/m³, gravedad = 9.8 m/s², profundidad = 5 m.

1. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.fisica.presion_hidrostatica import calcular_presion_hidrostatica; print(calcular_presion_hidrostatica(1000, 9.8, 5))"
```

2. Lee la línea que aparece.

- **Resultado exacto:** `49000.0` Pa.

**3d. Trabajo de una fuerza inclinada**

- **Datos:** fuerza = 10 N, desplazamiento = 5 m, ángulo = 60° (en grados).

1. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.fisica.trabajo_mecanico import calcular_trabajo_mecanico; print(calcular_trabajo_mecanico(10, 5, 60))"
```

2. Lee la línea que aparece.

- **Resultado exacto:** `25.000000000000007` J. El valor real es 25 J; los decimales de más son un redondeo normal del computador.

**3e. Velocidad media**

- **Datos:** desplazamiento = 100 m, tiempo = 20 s.

1. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.fisica.velocidad_media import calcular_velocidad_media; print(calcular_velocidad_media(100, 20))"
```

2. Lee la línea que aparece.

- **Resultado exacto:** `5.0` m/s.

**Resumen del Ejemplo 3**

| Cálculo | Datos | Resultado exacto |
|---|---|---|
| Dilatación lineal | 2 m, 0.000012 1/°C, 50 °C | `0.0012000000000000001` m |
| Fuerza elástica | 200 N/m, 0.1 m | `-20.0` N |
| Presión hidrostática | 1000 kg/m³, 9.8 m/s², 5 m | `49000.0` Pa |
| Trabajo mecánico | 10 N, 5 m, 60° | `25.000000000000007` J |
| Velocidad media | 100 m, 20 s | `5.0` m/s |

## 4. Errores frecuentes y consejos prácticos

Si algún dato no es válido, Python muestra el nombre del error y un mensaje. Estos son los casos probados:

| Problema | Qué haces | Mensaje que sale | Cómo solucionarlo |
|---|---|---|---|
| Masa igual a 0 en Fuerza peso | `calcular_fuerza_peso(0, 9.8)` | `ValueError`: La masa y la gravedad deben ser positivas. | Escribe una masa y una gravedad mayores que 0, por ejemplo `calcular_fuerza_peso(10, 9.8)`. |
| Escribir un dato como texto | `calcular_fuerza_peso('10', 9.8)` | `TypeError`: La masa y la gravedad deben ser numéricas. | Quita las comillas: escribe `10`, no `'10'`. |
| Tiempo igual a 0 en Velocidad media | `calcular_velocidad_media(100, 0)` | `ValueError`: El tiempo debe ser positivo. | Escribe un tiempo mayor que 0 segundos, por ejemplo `calcular_velocidad_media(100, 20)`. |
| Volumen igual a 0 en Densidad | `calcular_densidad(500, 0)` | `ErrorValidacion`: El volumen debe ser positivo. | Escribe un volumen mayor que 0 m³, por ejemplo `calcular_densidad(500, 2)`. |
| Profundidad negativa en Presión hidrostática | `calcular_presion_hidrostatica(1000, 9.8, -5)` | `ErrorValidacion`: El valor de 'profundidad' no puede ser menor que 0 (valor recibido: -5.0). | Escribe la profundidad como un número positivo (o 0), por ejemplo `calcular_presion_hidrostatica(1000, 9.8, 5)`. |

**Consejos:**

- Escribe los datos con punto decimal y sin comillas.
- Usa siempre las unidades SI indicadas en la sección 2 en todos los datos de un cálculo.
- Los ángulos se escriben en **grados**, no en radianes.
- No todos los cálculos aceptan el 0: Fuerza peso exige valores mayores que 0, mientras que Presión hidrostática y Densidad (masa) sí aceptan 0.
- Si ves `ModuleNotFoundError`, estás usando un Python que no tiene ChuspaCalc instalado: usa el mismo Python con el que abres el programa.

## 5. Limitaciones actuales

1. **No hay menú ni ventana para estas herramientas.** El comando `python -m chuspacalc listar` solo muestra las carreras Ingeniería Civil, Ingeniería Eléctrica, Geometría, Matemáticas e Ingeniería de Sistemas e Informática. No aparecen Física, Mecánica ni Topografía.
2. **El comando de la terminal no ejecuta herramientas.** Por ejemplo, `python -m chuspacalc "Ley de Ohm"` responde: «La herramienta 'Ley de Ohm' aún está en construcción y no está disponible.». Por eso estos cálculos se usan desde Python, como en los ejemplos.
3. **Las capturas son de la terminal**, porque no existe una ventana para estas herramientas.

## 6. Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 15 — Módulo de Sistemas](../15-modulo-sistemas/README.md)
- [Capítulo siguiente: 17 — Módulos de Química, Estadística e I/O](../17-modulos-quimica-estadistica-io/README.md)