# Capítulo 17 — Módulos de Química, Estadística e Investigación Operativa

> **Estado de este capítulo:** las fórmulas de **Química** (11), **Estadística** (5 cálculos) y **Punto de equilibrio** ya existen en el código de ChuspaCalc, pero **todavía no aparecen en la ventana principal ni en el comando `listar`**. Por eso este capítulo las usa desde **Python**, en la terminal, y las capturas son de esa terminal. Los detalles están en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica cálculos sencillos de química, estadística y economía. En él aprenderás a:

1. Saber qué calcula cada fórmula, qué datos necesita y en qué orden.
2. Llamar a cada cálculo desde Python.
3. Leer el resultado y reconocer los mensajes de error.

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
- El programa **no convierte unidades**: usa las mismas unidades en todos los datos de un cálculo.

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

Puntos importantes:

- **Leyes de Boyle y Charles:** usa la misma unidad para las dos presiones o los dos volúmenes. En Charles, la temperatura va en una escala absoluta (kelvin).
- **Dilución:** el volumen final no puede ser menor que el inicial.
- **Porcentaje en masa y ppm:** las dos masas deben estar en la misma unidad y el soluto no puede superar la masa total.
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

Puntos importantes:

- **La moda devuelve una lista.** Con `[1, 2, 2, 3]` devuelve `[2]`. Si hay empate, como en `[1, 1, 2, 2]`, devuelve `[1, 2]`.
- **Media ponderada:** las dos listas deben tener la misma longitud y los pesos no pueden ser negativos.
- Ninguna lista puede estar vacía.

### 2.4 Punto de equilibrio

- Se importa con `from chuspacalc.modulos.investigacion_operativa.punto_equilibrio import calcular_punto_equilibrio`.
- Datos, en orden: **costos fijos, precio unitario, costo variable**.
- Fórmula: costos fijos / (precio unitario − costo variable). El resultado son las unidades que hay que vender para no ganar ni perder.
- Los costos fijos pueden ser 0 pero no negativos, y el precio debe ser mayor que el costo variable.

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

Con estos datos, el programa devolvió:

| Cálculo | Datos | Resultado exacto |
|---|---|---|
| Dilución | 2, 100, 400 | `0.5` |
| Ley de Charles | 10, 300, 600 | `20.0` |
| Calorimetría | 100, 4.18, 20 | `8360.0` |
| Calor específico | 8360, 100, 20 | `4.18` |
| Concentración ppm | 5, 1000000 | `5.0` |
| Número de partículas | 2 | `1.204428152e+24` |
| Porcentaje en masa | 20, 100 | `20.0` |
| Rendimiento porcentual | 8, 10 | `80.0` |
| Mediana | [3, 1, 4, 1, 5] | `3` |
| Moda | [1, 2, 2, 3] | `[2]` |
| Rango | [4, 9, 1, 7] | `8` |

## 4. Errores frecuentes y consejos prácticos

Si algún dato no es válido, Python muestra el nombre del error y un mensaje. Estos son los casos probados:

| Problema | Qué haces | Mensaje que sale |
|---|---|---|
| Volumen igual a 0 en Molaridad | `calcular_molaridad(2, 0)` | `ErrorValidacion`: El volumen debe ser mayor que cero. |
| Volumen final menor que el inicial en Dilución | `calcular_concentracion_diluida(2, 400, 100)` | `ValueError`: El volumen final no puede ser menor que el volumen inicial. |
| Concentración 0 en pOH | `calcular_poh(0)` | `ValueError`: La concentración debe ser positiva y mayor que cero. |
| Lista vacía en Mediana | `calcular_mediana([])` | `ValueError`: La lista de datos no puede estar vacía. |
| Listas de distinto largo en Media ponderada | `calcular_media_ponderada([80, 90], [1])` | `ValueError`: Las listas deben tener la misma longitud. |
| Precio menor que el costo variable en Punto de equilibrio | `calcular_punto_equilibrio(1000, 10, 15)` | `ErrorValidacion`: El precio unitario debe ser mayor que el costo variable. |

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

## 6. Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 16 — Módulos de Física, Mecánica y Topografía](../16-modulos-fisica-mecanica-topografia/README.md)
- [Capítulo siguiente: 18 — Solución de problemas y preguntas frecuentes](../18-solucion-de-problemas-y-faq/README.md)