# Capítulo 17 — Módulos de Química, Estadística e Investigación Operativa

> **Estado de este capítulo:** las fórmulas de **Química** (11), **Estadística** (5 cálculos) y **Punto de equilibrio** ya existen en el código de ChuspaCalc, pero **todavía no aparecen en la ventana principal ni en el comando `listar`**. Por eso este capítulo las usa desde **Python**, en la terminal, y las capturas son de esa terminal. Los detalles están en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica cálculos sencillos de química, estadística y economía. En él aprenderás a:

1. Saber qué calcula cada fórmula, qué datos necesita, en qué orden, en qué unidades y qué restricciones tiene.
2. Llamar a cada cálculo desde Python.
3. Leer el resultado y reconocer los mensajes de error y cómo solucionarlos.

**Requisitos previos**

- Tener ChuspaCalc instalado y funcionando (capítulo 01).
- Poder abrir una terminal en la carpeta del proyecto.
- Usar el Python donde está instalado ChuspaCalc. En los ejemplos aparece como `python`; si en tu equipo usas otra ruta, escríbela en su lugar.

## 2. Explicación detallada paso a paso

### 2.1 Cómo se usa cualquier cálculo

Cada cálculo es una función que recibe datos y devuelve un resultado. Se usa con un comando de esta forma:

```text
python -c "from RUTA import FUNCION; print(FUNCION(dato1, dato2))"
```

- Usa el punto como separador decimal (`4.18`, no `4,18`).
- Los datos deben ser números, no texto entre comillas.
- En estadística, los datos se escriben entre corchetes y separados por comas: `[3, 1, 4, 1, 5]`.
- El programa **no convierte unidades**: usa las mismas unidades en todos los datos de un cálculo. Cuando el código fija una unidad, se indica en las tablas de abajo.

### 2.2 Química

Las rutas empiezan con `chuspacalc.modulos.quimica.` seguida del nombre del archivo.

| Cálculo | Archivo → función | Fórmula | Datos, en orden |
|---|---|---|---|
| Molaridad | `molaridad` → `calcular_molaridad` | moles / volumen | moles, volumen en litros |
| Dilución | `dilucion` → `calcular_concentracion_diluida` | C2 = (C1 × V1) / V2 | concentración inicial, volumen inicial, volumen final |
| Ley de Boyle | `ley_boyle` → `calcular_volumen_boyle` | volumen final a temperatura constante | presión inicial, volumen inicial, presión final |
| Ley de Charles | `ley_charles` → `calcular_volumen_charles` | volumen final a presión constante | volumen inicial, temperatura inicial, temperatura final |
| Calorimetría | `calorimetria` → `calcular_calor` | masa × calor específico × cambio de temperatura | masa, calor específico, cambio de temperatura |
| Calor específico | `calor_especifico` → `calcular_calor_especifico` | calor / (masa × cambio de temperatura) | calor, masa, cambio de temperatura |
| Concentración ppm | `concentracion_ppm` → `calcular_concentracion_ppm` | partes por millón | masa del soluto, masa total |
| Número de partículas | `numero_particulas` → `calcular_numero_particulas` | moles × número de Avogadro | moles |
| pOH | `poh` → `calcular_poh` | −log₁₀ de la concentración de OH | concentración de OH |
| Porcentaje en masa | `porcentaje_masa` → `calcular_porcentaje_masa` | (soluto / total) × 100 | masa del soluto, masa total |
| Rendimiento porcentual | `rendimiento_porcentual` → `calcular_rendimiento_porcentual` | (real / teórico) × 100 | rendimiento real, rendimiento teórico |

**Unidades y restricciones de cada cálculo**

| Cálculo | Unidades de entrada | Unidad del resultado | Restricciones de los datos |
|---|---|---|---|
| Molaridad | moles en mol, volumen en litros (L) | mol/L | moles no negativos; volumen mayor que 0 |
| Dilución | las dos primeras como indiques; los dos volúmenes en la misma unidad | concentración en la misma unidad que la inicial | todos los valores positivos; el volumen final no puede ser menor que el inicial |
| Ley de Boyle | las dos presiones en la misma unidad; volumen en la unidad que prefieras | volumen en la misma unidad que el volumen inicial | presiones y volumen positivos |
| Ley de Charles | volumen en la unidad que prefieras; temperaturas en kelvin (K) | volumen en la misma unidad que el volumen inicial | volumen y temperaturas positivos |
| Calorimetría | masa, calor específico y cambio de temperatura en unidades compatibles | calor (ver nota abajo) | masa y calor específico positivos |
| Calor específico | calor en julios (J); masa y cambio de temperatura en unidades compatibles | calor específico | masa positiva; cambio de temperatura distinto de 0 |
| Concentración ppm | las dos masas en la misma unidad | ppm | masa total positiva; masa del soluto no negativa y sin superar la masa total |
| Número de partículas | moles en mol | número de partículas | moles no negativos |
| pOH | concentración de OH en mol/L | pOH (sin unidad) | concentración positiva y mayor que 0 |
| Porcentaje en masa | las dos masas en la misma unidad | porcentaje, entre 0 y 100 | masas positivas; el soluto no puede superar la masa total |
| Rendimiento porcentual | real y teórico en la misma unidad | porcentaje | teórico mayor que 0; real no negativo |

Puntos importantes:

- **Unidades que fija el programa:** litros en Molaridad, kelvin en Charles, mol/L en pOH, julios para el calor en Calor específico y mol en Número de partículas. En los demás cálculos el programa no fija una unidad: tú eliges, pero debes usar la misma en los datos que se comparan.
- **Calorimetría:** el programa no fija unidades. En el Ejemplo 3, con masa 100, calor específico 4.18 y cambio de temperatura 20, el resultado es `8360.0`, que equivale a julios si usas el calor específico en J/(g·°C) y la masa en gramos.
- **Leyes de Boyle y Charles:** usa la misma unidad para las dos presiones y para los volúmenes. En Charles, la temperatura va en kelvin.
- **Dilución:** el volumen final no puede ser menor que el inicial.
- **Porcentaje en masa y ppm:** las dos masas deben estar en la misma unidad y el soluto no puede superar la masa total. En porcentaje en masa las dos masas deben ser positivas; en ppm el soluto sí puede ser 0.
- **Número de partículas:** el resultado sale en notación científica. `1.204428152e+24` significa 1.204428152 × 10²⁴.

### 2.3 Estadística

Las rutas empiezan con `chuspacalc.modulos.estadistica.`.

| Cálculo | Archivo → función | Qué calcula | Datos |
|---|---|---|---|
| Mediana | `mediana` → `calcular_mediana` | el valor central de los datos ordenados | una lista |
| Media ponderada | `media_ponderada` → `calcular_media_ponderada` | promedio donde cada valor tiene un peso | lista de valores y lista de pesos |
| Moda | `moda` → `calcular_moda` | el valor que más se repite | una lista |
| Rango | `rango` → `calcular_rango` | mayor valor menos menor valor | una lista |
| Varianza poblacional | `varianza_poblacional` → `calcular_varianza_poblacional` | qué tan dispersos están los datos | una lista |

**Unidades y restricciones de cada cálculo**

| Cálculo | Unidad del resultado | Restricciones de los datos |
|---|---|---|
| Mediana | la misma unidad de los datos | lista o tupla no vacía, solo números finitos |
| Media ponderada | la misma unidad de los valores | dos listas no vacías de igual largo; números finitos; pesos no negativos; la suma de los pesos debe ser mayor que 0 |
| Moda | la misma unidad de los datos (devuelve una lista) | lista o tupla no vacía, solo números finitos |
| Rango | la misma unidad de los datos | lista o tupla no vacía, solo números finitos |
| Varianza poblacional | la unidad de los datos elevada al cuadrado | lista o tupla no vacía, solo números finitos |

Puntos importantes:

- **La moda devuelve una lista.** Con `[1, 2, 2, 3]` devuelve `[2]`. Si hay empate, como en `[1, 1, 2, 2]`, devuelve `[1, 2]`.
- **Media ponderada:** las dos listas deben tener la misma longitud y los pesos no pueden ser negativos.
- Ninguna lista puede estar vacía.

### 2.4 Punto de equilibrio

- Se importa con `from chuspacalc.modulos.investigacion_operativa.punto_equilibrio import calcular_punto_equilibrio`.
- Datos, en orden: **costos fijos, precio unitario, costo variable**.
- Fórmula: costos fijos / (precio unitario − costo variable). El resultado son las unidades que hay que vender para no ganar ni perder.

**Unidades y restricciones**

| Dato | Unidad | Restricción |
|---|---|---|
| Costos fijos | dinero (la moneda que uses) | 0 o más; no puede ser negativo |
| Precio unitario | dinero por unidad, en la misma moneda | número; debe ser mayor que el costo variable |
| Costo variable | dinero por unidad, en la misma moneda | número; debe ser menor que el precio unitario |
| Resultado | unidades a vender | — |

### 2.5 Captura 1: tres cálculos de química

![Terminal con el comando que calcula molaridad, volumen por la ley de Boyle y pOH, y debajo tres resultados: 0.5, 5.0 y 3.0](./captura-01-quimica.png)

**Qué ves en la captura:**

- La terminal con el comando que importa tres funciones de Química y las ejecuta.
- Debajo, tres líneas de resultado:
  - `Molaridad: 0.5`
  - `Volumen Boyle: 5.0`
  - `pOH: 3.0`

### 2.6 Captura 2: estadística y punto de equilibrio

![Terminal con el comando que calcula media ponderada, varianza y punto de equilibrio, y debajo tres resultados: 87.5, 4.0 y 100.0](./captura-02-estadistica-equilibrio.png)

**Qué ves en la captura:**

- La terminal con el comando que importa dos funciones de Estadística y la de Punto de equilibrio, y las ejecuta.
- Debajo, tres líneas de resultado:
  - `Media ponderada: 87.5`
  - `Varianza: 4.0`
  - `Punto de equilibrio: 100.0`

## 3. Ejemplos completos de principio a fin

### Ejemplo 1 — Molaridad, ley de Boyle y pOH

**Datos de entrada**

| Cálculo | Datos |
|---|---|
| Molaridad | 2 moles en 4 litros |
| Ley de Boyle | presión inicial = 2, volumen inicial = 10, presión final = 4 |
| pOH | concentración de OH = 0.001 |

**Pasos**

1. Abre una terminal en la carpeta del proyecto.
2. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.quimica.molaridad import calcular_molaridad as a; from chuspacalc.modulos.quimica.ley_boyle import calcular_volumen_boyle as c; from chuspacalc.modulos.quimica.poh import calcular_poh as f; print('Molaridad:', a(2, 4)); print('Volumen Boyle:', c(2, 10, 4)); print('pOH:', f(0.001))"
```

3. Lee las tres líneas que aparecen (captura 1).

**Resultado exacto**

| Cálculo | Resultado |
|---|---|
| Molaridad | `0.5` mol/L |
| Volumen final (Boyle) | `5.0` (al duplicar la presión, el volumen baja a la mitad) |
| pOH | `3.0` |

### Ejemplo 2 — Media ponderada, varianza y punto de equilibrio

**Datos de entrada**

| Cálculo | Datos |
|---|---|
| Media ponderada | valores = [80, 90], pesos = [1, 3] |
| Varianza poblacional | datos = [2, 4, 4, 4, 5, 5, 7, 9] |
| Punto de equilibrio | costos fijos = 1000, precio unitario = 25, costo variable = 15 |

**Pasos**

1. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.estadistica.media_ponderada import calcular_media_ponderada as g; from chuspacalc.modulos.estadistica.varianza_poblacional import calcular_varianza_poblacional as j; from chuspacalc.modulos.investigacion_operativa.punto_equilibrio import calcular_punto_equilibrio as k; print('Media ponderada:', g([80, 90], [1, 3])); print('Varianza:', j([2, 4, 4, 4, 5, 5, 7, 9])); print('Punto de equilibrio:', k(1000, 25, 15))"
```

2. Lee las tres líneas que aparecen (captura 2).

**Resultado exacto**

| Cálculo | Resultado |
|---|---|
| Media ponderada | `87.5` |
| Varianza poblacional | `4.0` |
| Punto de equilibrio | `100.0` unidades (margen de 10 por unidad: 1000 / 10) |

### Ejemplo 3 — Los demás cálculos

**Datos de entrada**

| Cálculo | Datos |
|---|---|
| Dilución | 2, 100, 400 |
| Ley de Charles | 10, 300, 600 |
| Calorimetría | 100, 4.18, 20 |
| Calor específico | 8360, 100, 20 |
| Concentración ppm | 5, 1000000 |
| Número de partículas | 2 |
| Porcentaje en masa | 20, 100 |
| Rendimiento porcentual | 8, 10 |
| Mediana | [3, 1, 4, 1, 5] |
| Moda | [1, 2, 2, 3] |
| Rango | [4, 9, 1, 7] |

**Pasos**

1. Pega este comando de Química y presiona Enter:

```text
python -c "from chuspacalc.modulos.quimica.dilucion import calcular_concentracion_diluida as a; from chuspacalc.modulos.quimica.ley_charles import calcular_volumen_charles as b; from chuspacalc.modulos.quimica.calorimetria import calcular_calor as c; from chuspacalc.modulos.quimica.calor_especifico import calcular_calor_especifico as d; from chuspacalc.modulos.quimica.concentracion_ppm import calcular_concentracion_ppm as e; from chuspacalc.modulos.quimica.numero_particulas import calcular_numero_particulas as f; from chuspacalc.modulos.quimica.porcentaje_masa import calcular_porcentaje_masa as g; from chuspacalc.modulos.quimica.rendimiento_porcentual import calcular_rendimiento_porcentual as h; print('Dilucion:', a(2, 100, 400)); print('Charles:', b(10, 300, 600)); print('Calorimetria:', c(100, 4.18, 20)); print('Calor especifico:', d(8360, 100, 20)); print('ppm:', e(5, 1000000)); print('Particulas:', f(2)); print('Porcentaje en masa:', g(20, 100)); print('Rendimiento:', h(8, 10))"
```

2. Pega este comando de Estadística y presiona Enter:

```text
python -c "from chuspacalc.modulos.estadistica.mediana import calcular_mediana as i; from chuspacalc.modulos.estadistica.moda import calcular_moda as j; from chuspacalc.modulos.estadistica.rango import calcular_rango as k; print('Mediana:', i([3, 1, 4, 1, 5])); print('Moda:', j([1, 2, 2, 3])); print('Rango:', k([4, 9, 1, 7]))"
```

3. Lee las líneas que aparecen y compáralas con la tabla.

**Resultado exacto**

| Cálculo | Resultado exacto |
|---|---|
| Dilución | `0.5` |
| Ley de Charles | `20.0` |
| Calorimetría | `8360.0` |
| Calor específico | `4.18` |
| Concentración ppm | `5.0` |
| Número de partículas | `1.204428152e+24` |
| Porcentaje en masa | `20.0` |
| Rendimiento porcentual | `80.0` |
| Mediana | `3` |
| Moda | `[2]` |
| Rango | `8` |

## 4. Errores frecuentes y consejos prácticos

Si algún dato no es válido, Python muestra el nombre del error y un mensaje. Estos son los casos probados:

| Problema | Qué haces | Mensaje que sale | Cómo solucionarlo |
|---|---|---|---|
| Volumen igual a 0 en Molaridad | `calcular_molaridad(2, 0)` | `ErrorValidacion`: El volumen debe ser mayor que cero. | Escribe un volumen en litros mayor que 0. |
| Volumen final menor que el inicial en Dilución | `calcular_concentracion_diluida(2, 400, 100)` | `ValueError`: El volumen final no puede ser menor que el volumen inicial. | Revisa el orden de los datos: concentración inicial, volumen inicial, volumen final. El volumen final debe ser igual o mayor que el inicial. |
| Concentración 0 en pOH | `calcular_poh(0)` | `ValueError`: La concentración debe ser positiva y mayor que cero. | Escribe una concentración de OH mayor que 0, en mol/L. |
| Lista vacía en Mediana | `calcular_mediana([])` | `ValueError`: La lista de datos no puede estar vacía. | Escribe al menos un número entre los corchetes. |
| Lista vacía en Moda | `calcular_moda([])` | `ValueError`: La lista de datos no puede estar vacía. | Escribe al menos un número entre los corchetes. |
| Listas de distinto largo en Media ponderada | `calcular_media_ponderada([80, 90], [1])` | `ValueError`: Las listas deben tener la misma longitud. | Escribe un peso por cada valor. |
| Precio menor que el costo variable en Punto de equilibrio | `calcular_punto_equilibrio(1000, 10, 15)` | `ErrorValidacion`: El precio unitario debe ser mayor que el costo variable. | Revisa que el precio unitario sea mayor que el costo variable y que los pongas en ese orden: costos fijos, precio, costo variable. |
| Costos fijos negativos en Punto de equilibrio | `calcular_punto_equilibrio(-1, 25, 15)` | `ErrorValidacion`: El valor de 'costos_fijos' no puede ser menor que 0 (valor recibido: -1.0). | Escribe costos fijos de 0 o más. |
| Texto en vez de número en Punto de equilibrio | `calcular_punto_equilibrio(1000, 'a', 15)` | `ErrorValidacion`: El valor de 'precio_unitario' debe ser un número entero o decimal. | Escribe el dato como número, sin comillas. |
| Masa total 0 en ppm | `calcular_concentracion_ppm(5, 0)` | `ValueError`: La masa total debe ser positiva. | Escribe una masa total mayor que 0. |
| Soluto mayor que la masa total en ppm | `calcular_concentracion_ppm(10, 5)` | `ValueError`: La masa del soluto no puede superar la masa total. | Revisa el orden de los datos (primero el soluto, luego el total) y que las dos masas estén en la misma unidad. |

**Consejos:**

- Escribe los datos con punto decimal y sin comillas.
- Usa las mismas unidades en todos los datos de un cálculo.
- En estadística, escribe las listas entre corchetes y separa con comas.
- No todos los cálculos aceptan el 0: pOH y Dilución exigen valores mayores que 0, mientras que los costos fijos del punto de equilibrio sí pueden ser 0.
- Si ves `ModuleNotFoundError`, estás usando un Python que no tiene ChuspaCalc instalado: usa el mismo Python con el que abres el programa.

## 5. Limitaciones actuales

1. **No hay menú ni ventana para estas herramientas.** El comando `python -m chuspacalc listar` solo muestra las carreras Ingeniería Civil, Ingeniería Eléctrica, Geometría, Matemáticas e Ingeniería de Sistemas e Informática. No aparecen Química, Estadística ni Investigación operativa.
2. **El comando de la terminal no ejecuta herramientas.** Por ejemplo, `python -m chuspacalc "Ley de Ohm"` responde: «La herramienta 'Ley de Ohm' aún está en construcción y no está disponible.». Por eso estos cálculos se usan desde Python, como en los ejemplos.
3. **Hay dos archivos de rango** (`rango.py` y `rango_estadistico.py`). Con los mismos datos dan el mismo resultado; este capítulo usa `rango.py`.
4. **Las capturas son de la terminal**, porque no existe una ventana para estas herramientas.
5. **Varias unidades no están fijadas por el programa** (masas, presiones, volúmenes en Boyle y Dilución, calor específico, cambio de temperatura). Tú eliges la unidad y debes mantenerla igual en los datos que se comparan.

## 6. Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 16 — Módulos de Física, Mecánica y Topografía](../16-modulos-fisica-mecanica-topografia/README.md)
- [Capítulo siguiente: 18 — Solución de problemas y preguntas frecuentes](../18-solucion-de-problemas-y-faq/README.md)