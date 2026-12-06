# Capítulo 16 — Módulos de Física, Mecánica y Topografía

> **Estado de este capítulo:** las fórmulas de **Física** (8), la de **Densidad** (Mecánica) y la de **Desnivel** (Topografía) ya existen en el código de ChuspaCalc, pero **todavía no aparecen en la ventana principal ni en el comando `listar`**. Por eso este capítulo las usa desde **Python**, en la terminal, y las capturas son de esa terminal. Los detalles están en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica diez cálculos sencillos de física, mecánica y topografía. En él aprenderás a:

1. Saber qué calcula cada fórmula y qué datos necesita.
2. Llamar a cada cálculo desde Python.
3. Leer el resultado y reconocer los mensajes de error.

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
- El programa **no convierte unidades**: escribe todos los datos en las unidades del cuadro de abajo.

### 2.2 Las 8 fórmulas de Física

| Cálculo | Función (en `chuspacalc.modulos.fisica.…`) | Fórmula | Datos, en orden |
|---|---|---|---|
| Dilatación lineal | `dilatacion_lineal` → `calcular_dilatacion_lineal` | longitud inicial × coeficiente × cambio de temperatura | longitud inicial, coeficiente, cambio de temperatura |
| Energía cinética | `energia_cinetica` → `calcular_energia_cinetica` | (masa × velocidad²) / 2 | masa (kg), velocidad (m/s) |
| Fuerza elástica | `fuerza_elastica` → `calcular_fuerza_elastica` | −constante × deformación | constante del resorte, deformación |
| Fuerza peso | `fuerza_peso` → `calcular_fuerza_peso` | masa × gravedad | masa (kg), gravedad (m/s²) |
| Presión hidrostática | `presion_hidrostatica` → `calcular_presion_hidrostatica` | densidad × gravedad × profundidad | densidad (kg/m³), gravedad (m/s²), profundidad (m) |
| Torque | `torque` → `calcular_torque` | fuerza × distancia × seno(ángulo) | fuerza, distancia, ángulo |
| Trabajo mecánico | `trabajo_mecanico` → `calcular_trabajo_mecanico` | fuerza × desplazamiento × coseno(ángulo) | fuerza, desplazamiento, ángulo |
| Velocidad media | `velocidad_media` → `calcular_velocidad_media` | desplazamiento / tiempo | desplazamiento, tiempo |

Resultados en unidades del Sistema Internacional cuando los datos también lo están: fuerza peso en newtons (N), energía cinética y trabajo en joules (J), presión en pascales (Pa), torque en N·m y velocidad en m/s.

Puntos importantes:

- **Los ángulos van en grados.** Se comprobó con el torque: fuerza 10, distancia 2 y ángulo 90 dan `20.0`.
- **La fuerza elástica sale negativa a propósito:** indica que la fuerza del resorte se opone a la deformación.
- Los valores deben ser finitos. Cada cálculo rechaza además algunos valores, como se ve en la sección 4.

### 2.3 Densidad (Mecánica)

- Se importa con `from chuspacalc.modulos.mecanica.densidad import calcular_densidad`.
- Fórmula: **masa / volumen**. Si la masa está en kg y el volumen en m³, el resultado está en kg/m³.
- La masa puede ser 0, pero no negativa. El volumen debe ser mayor que 0.

### 2.4 Desnivel (Topografía)

- Se importa con `from chuspacalc.modulos.topografia.desnivel import calcular_desnivel`.
- Fórmula: **cota final − cota inicial**. Se escribe primero la cota inicial.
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
| Densidad | masa = 500, volumen = 2 |
| Desnivel | cota inicial = 2500, cota final = 2450 |

**Pasos**

1. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as d; from chuspacalc.modulos.topografia.desnivel import calcular_desnivel as h; print('Densidad:', d(500, 2)); print('Desnivel:', h(2500, 2450))"
```

2. Lee las dos líneas que aparecen (captura 2).

**Resultado exacto**

| Cálculo | Resultado |
|---|---|
| Densidad | `250.0` |
| Desnivel | `-50` (el segundo punto está 50 unidades más abajo) |

### Ejemplo 3 — Las otras siete fórmulas

Con estos datos, el programa devolvió:

| Cálculo | Datos | Resultado exacto |
|---|---|---|
| Dilatación lineal | 2, 0.000012, 50 | `0.0012000000000000001` |
| Fuerza elástica | 200, 0.1 | `-20.0` |
| Presión hidrostática | 1000, 9.8, 5 | `49000.0` |
| Trabajo mecánico | 10, 5, 60° | `25.000000000000007` |
| Velocidad media | 100, 20 | `5.0` |

Los números con muchos decimales (`...0001`, `...007`) son un redondeo normal del computador: el valor real es 0.0012 y 25.

## 4. Errores frecuentes y consejos prácticos

Si algún dato no es válido, Python muestra el nombre del error y un mensaje. Estos son los casos probados:

| Problema | Qué haces | Mensaje que sale |
|---|---|---|
| Masa igual a 0 en Fuerza peso | `calcular_fuerza_peso(0, 9.8)` | `ValueError`: La masa y la gravedad deben ser positivas. |
| Escribir un dato como texto | `calcular_fuerza_peso('10', 9.8)` | `TypeError`: La masa y la gravedad deben ser numéricas. |
| Tiempo igual a 0 en Velocidad media | `calcular_velocidad_media(100, 0)` | `ValueError`: El tiempo debe ser positivo. |
| Volumen igual a 0 en Densidad | `calcular_densidad(500, 0)` | `ErrorValidacion`: El volumen debe ser positivo. |
| Profundidad negativa en Presión hidrostática | `calcular_presion_hidrostatica(1000, 9.8, -5)` | `ErrorValidacion`: El valor de 'profundidad' no puede ser menor que 0 (valor recibido: -5.0). |

**Consejos:**

- Escribe los datos con punto decimal y sin comillas.
- Usa siempre las mismas unidades en todos los datos de un cálculo.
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