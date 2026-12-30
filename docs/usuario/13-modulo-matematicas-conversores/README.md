# Capítulo 13 — Conversores de unidades

> **Estado de este capítulo:** la ventana **Conversión de unidades** (Carrera → Matemáticas) tiene 4 categorías: Longitud, Masa, Tiempo y Temperatura. Los conversores de **presión, energía, velocidad y ángulo** ya existen en el código, pero **todavía no tienen ventana ni comando**: se usan desde Python, en la terminal. El comando de la terminal muestra la herramienta, pero **no recibe datos para convertir**. Los detalles están en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica cómo pasar un valor de una unidad a otra, por ejemplo de kilómetros a metros o de grados Celsius a Kelvin. En él aprenderás a:

1. Usar la ventana de Conversión de unidades.
2. Saber qué unidades acepta cada categoría.
3. Entender el límite del cero absoluto en temperatura.
4. Usar desde Python los conversores que no están en la ventana.
5. Reconocer los mensajes de error y cómo solucionarlos.

**Requisitos previos**

- Tener ChuspaCalc instalado y funcionando (capítulo 01).
- Para la ventana: abrir el programa con `python -m chuspacalc.app`.
- Para los conversores de Python: poder abrir una terminal en la carpeta del proyecto. En los ejemplos aparece `python`; si en tu equipo usas otra ruta, escríbela en su lugar.

## 2. Explicación detallada paso a paso

### 2.1 Unidades de la ventana

La ventana tiene 4 categorías:

| Categoría | Unidades que acepta |
|---|---|
| Longitud | `m`, `km`, `cm`, `mm`, `in`, `ft`, `mi` |
| Masa | `kg`, `g`, `lb`, `oz`, `t` |
| Tiempo | `s`, `min`, `h`, `d` |
| Temperatura | `°C`, `°F`, `K` |

### 2.2 Cómo convertir en la ventana

1. Abre el programa con `python -m chuspacalc.app`.
2. En el menú de arriba presiona **Carrera → Matemáticas → Conversión de unidades**.
3. En **Categoría** elige la magnitud (Longitud, Masa, Tiempo o Temperatura).
4. En **De unidad** elige la unidad en la que tienes el dato.
5. En **A unidad** elige la unidad a la que quieres convertir.
6. En **Valor** escribe el número. Usa punto como separador decimal (`2.5`, no `2,5`).
7. Lee el resultado en **Resultado**.

Puntos importantes:

- **No hay botón Calcular.** El resultado aparece solo mientras escribes el valor.
- **Si cambias solo la unidad de origen (De unidad) o la de destino (A unidad), el resultado no se actualiza por sí solo.** Para que se actualice, vuelve a introducir el valor en **Valor**.
- El campo **Resultado** es de solo lectura: no se puede escribir en él.
- Al cambiar de categoría, el valor se mantiene y el resultado se borra.
- Al abrir una categoría, **De unidad** queda en la primera unidad de la lista y **A unidad** en la segunda. En Temperatura quedan `°C` y `°F`.
- El resultado se redondea a 10 decimales.

### 2.2.1 Captura 1: longitud

![Ventana de Conversión de unidades con Categoría Longitud, De unidad km, A unidad m, Valor 2.5 y Resultado 2500.0](./captura-01-longitud.png)

**Qué ves en la captura:**

- Categoría: `Longitud`.
- De unidad: `km`. A unidad: `m`.
- Valor: `2.5`.
- Resultado: `2500.0`.

### 2.2.2 Captura 2: temperatura

![Ventana de Conversión de unidades con Categoría Temperatura, De unidad °C, A unidad K, Valor 25 y Resultado 298.15](./captura-02-temperatura.png)

**Qué ves en la captura:**

- Categoría: `Temperatura`.
- De unidad: `°C`. A unidad: `K`.
- Valor: `25`.
- Resultado: `298.15`.

### 2.3 El cero absoluto

El cero absoluto es la temperatura más baja posible. No existe nada más frío. Sus valores son:

| Escala | Cero absoluto |
|---|---|
| Kelvin (K) | 0 K |
| Celsius (°C) | −273.15 °C |
| Fahrenheit (°F) | −459.67 °F |

Si escribes una temperatura por debajo de ese límite, la ventana no da resultado y muestra un mensaje en rojo (captura 3).

### 2.3.1 Captura 3: error por debajo del cero absoluto

![Ventana de Conversión de unidades con Temperatura, De unidad °C, A unidad K, Valor -300 y un mensaje de error en rojo](./captura-03-error-cero-absoluto.png)

**Qué ves en la captura:**

- Categoría: `Temperatura`. De unidad: `°C`. A unidad: `K`.
- Valor: `-300`.
- El campo **Resultado** vacío.
- Debajo, en rojo: `Error en la conversión: La temperatura no puede ser menor al cero absoluto: -300.0 °C`.

### 2.4 Conversores que se usan desde Python

Estos conversores no están en la ventana. Se usan con un comando de esta forma:

```text
python -c "from RUTA import FUNCION; print(FUNCION(valor, 'unidad_origen', 'unidad_destino'))"
```

Las rutas empiezan con `chuspacalc.modulos.matematicas.` seguida del nombre del archivo.

| Magnitud | Archivo → función | Unidades que acepta |
|---|---|---|
| Longitud | `conversor_longitud` → `convertir` | `m`, `cm`, `mm`, `km`, `in`, `ft` |
| Masa | `conversor_masa` → `convertir_masa` | `kg`, `g`, `mg`, `lb`, `oz`, `t`, `slug` |
| Presión | `conversor_presion` → `convertir_presion` | `Pa`, `kPa`, `MPa`, `bar`, `mbar`, `atm`, `psi`, `mmHg`, `torr` |
| Energía | `conversor_energia` → `convertir_energia` | `J`, `kJ`, `MJ`, `Wh`, `kWh`, `cal`, `kcal`, `BTU`, `eV` |
| Velocidad | `conversor_velocidad` → `convertir_velocidad` | `m/s`, `km/h`, `mph`, `nudos`, `ft/s` |
| Ángulo | `conversor_angulo` → `convertir_angulo` | `grados`, `radianes`, `gradianes` |
| Temperatura | `conversor_temperatura` | funciones `celsius_a_fahrenheit`, `fahrenheit_a_celsius`, `celsius_a_kelvin`, `kelvin_a_celsius` (solo reciben el valor, sin unidades) |

Puntos importantes:

- **Mayúsculas:** en masa, presión, energía y velocidad escribe las unidades exactamente como están en la tabla (`kPa`, no `kpa`). En longitud y ángulo se aceptan mayúsculas y espacios.
- **Valores negativos:** longitud, masa, presión, energía y velocidad **no aceptan** valores negativos. Ángulo sí los acepta.
- **Qué devuelve:** longitud devuelve un diccionario con el valor original, la unidad original, el valor convertido y la unidad de destino. Las demás devuelven solo el número.
- **Diferencias con la ventana:** la ventana tiene `mi` en longitud y acepta valores negativos en longitud y masa; los conversores de Python no. El conversor de masa tiene `mg` y `slug`, que la ventana no tiene.

### 2.5 Captura 4: el comando de la terminal

El comando `python -m chuspacalc "Conversión de unidades"` **muestra la herramienta, pero no convierte**: no recibe ningún dato (su ayuda solo tiene la opción `-h`). Por eso no hay forma de pasarle un valor ni unidades desde la terminal. Las conversiones se hacen en la ventana (sección 2.2) o desde Python (sección 2.4).

Hay dos formas de ejecutarlo:

| Comando | Qué muestra |
|---|---|
| `python -m chuspacalc "Conversión de unidades"` | El nombre y la descripción de la herramienta. |
| `python -m chuspacalc --json "Conversión de unidades"` | La misma información en formato JSON. |

![Terminal con los comandos python -m chuspacalc "Conversión de unidades" y python -m chuspacalc --json "Conversión de unidades", cada uno con su salida: la descripción de la herramienta y un JSON con parametros vacío y resultado null](./captura-04-cli.png)

**Qué ves en la captura:**

- El primer comando, `python -m chuspacalc "Conversión de unidades"`, y debajo su salida: `Conversión de unidades: Convierte valores entre unidades de longitud, masa, tiempo y temperatura.`
- El segundo comando, `python -m chuspacalc --json "Conversión de unidades"`, y debajo su salida en JSON:
  - `"herramienta": "Conversi\u00f3n de unidades"` (el `\u00f3` es la letra ó escrita en código).
  - `"parametros": {}`, que está vacío porque el comando no recibe datos.
  - `"resultado": null`, que significa que no se calculó ninguna conversión.

### 2.6 Ejemplos cotidianos de ingeniería

Estos casos usan los mismos datos de los ejemplos del capítulo:

- **Longitud de un cable:** si un plano indica un tendido de 2.5 km y necesitas el dato en metros, conviertes de `km` a `m` y obtienes `2500.0`.
- **Distancias en millas:** si una ficha técnica da una distancia en millas, la ventana convierte `mi` a `m`. Una milla equivale a `1609.34` m.
- **Temperatura de trabajo:** una temperatura ambiente de 25 °C equivale a `298.15` K. Muchas fórmulas de física y química piden la temperatura en kelvin.
- **Peso de una pieza:** una pieza de 2 kg equivale a `4.409248840367555` lb (conversor de masa en Python).
- **Presión de un equipo:** 1 atm equivale a `101.325` kPa (conversor de presión en Python).
- **Energía de la factura de luz:** 1 kWh equivale a `3600.0` kJ (conversor de energía en Python).
- **Velocidad en carretera:** 90 km/h equivalen a `25.0` m/s (conversor de velocidad en Python).
- **Ángulos en cálculos:** 180 grados equivalen a `3.141592653589793` radianes (conversor de ángulo en Python).

## 3. Ejemplos completos de principio a fin

### Ejemplo 1 — Kilómetros a metros (ventana)

**Datos de entrada:** 2.5 km.

**Pasos**

1. Abre el programa con `python -m chuspacalc.app`.
2. Presiona **Carrera → Matemáticas → Conversión de unidades**.
3. En **Categoría** deja `Longitud`.
4. En **De unidad** elige `km` y en **A unidad** elige `m`.
5. En **Valor** escribe `2.5`.

**Resultado exacto:** `2500.0` (captura 1).

### Ejemplo 2 — Celsius a Kelvin (ventana)

**Datos de entrada:** 25 °C.

**Pasos**

1. En **Categoría** elige `Temperatura`.
2. Deja **De unidad** en `°C`.
3. En **A unidad** elige `K`.
4. En **Valor** escribe `25`.

**Resultado exacto:** `298.15` (captura 2).

### Ejemplo 3 — Los conversores de Python

**Datos de entrada**

| Conversión | Datos |
|---|---|
| Masa | 2 kg a lb |
| Presión | 1 atm a kPa |
| Energía | 1 kWh a kJ |
| Velocidad | 90 km/h a m/s |
| Ángulo | 180 grados a radianes |

**Pasos**

1. Abre una terminal en la carpeta del proyecto.
2. Pega este comando y presiona Enter:

```text
python -c "from chuspacalc.modulos.matematicas.conversor_masa import convertir_masa as M; from chuspacalc.modulos.matematicas.conversor_presion import convertir_presion as P; from chuspacalc.modulos.matematicas.conversor_energia import convertir_energia as E; from chuspacalc.modulos.matematicas.conversor_velocidad import convertir_velocidad as V; from chuspacalc.modulos.matematicas.conversor_angulo import convertir_angulo as A; print(M(2,'kg','lb')); print(P(1,'atm','kPa')); print(E(1,'kWh','kJ')); print(V(90,'km/h','m/s')); print(A(180,'grados','radianes'))"
```

3. Lee las cinco líneas que aparecen.

**Resultado exacto**

| Conversión | Resultado |
|---|---|
| 2 kg a lb | `4.409248840367555` |
| 1 atm a kPa | `101.325` |
| 1 kWh a kJ | `3600.0` |
| 90 km/h a m/s | `25.0` |
| 180 grados a radianes | `3.141592653589793` |

## 4. Errores frecuentes y consejos prácticos

**En la ventana**

| Problema | Qué haces | Mensaje que sale | Cómo solucionarlo |
|---|---|---|---|
| Temperatura bajo el cero absoluto | Temperatura, °C a K, valor `-300` | `Error en la conversión: La temperatura no puede ser menor al cero absoluto: -300.0 °C` | Escribe una temperatura igual o mayor que −273.15 °C, −459.67 °F o 0 K. |
| Texto en vez de número en Valor | Escribir `abc` en **Valor** | `Error: ingrese un valor numérico válido.` | Escribe solo números, con punto decimal. |
| El resultado no cambia al elegir otra unidad | Cambiar solo **De unidad** o **A unidad** sin tocar **Valor** | No sale ningún mensaje: el resultado se queda con la conversión anterior. | Vuelve a introducir el valor en **Valor** para que el resultado se actualice. |

**En los conversores de Python**

| Problema | Qué haces | Mensaje que sale | Cómo solucionarlo |
|---|---|---|---|
| Longitud negativa | `convertir(-1, 'm', 'km')` | `ErrorValidacion`: La longitud no puede ser negativa (valor recibido: -1) | Escribe un valor de 0 o más. |
| Unidad que no existe en longitud | `convertir(1, 'm', 'xx')` | `ErrorValidacion`: Unidad destino no reconocida: xx | Usa una unidad de la tabla 2.4. |
| Celsius bajo el cero absoluto | `celsius_a_kelvin(-300)` | `ErrorValidacion`: La temperatura -300.0°C está por debajo del cero absoluto (-273.15°C) | Escribe una temperatura de −273.15 °C o más. |
| Kelvin negativo | `kelvin_a_celsius(-1)` | `ErrorValidacion`: La temperatura -1.0K no puede ser negativa (cero absoluto es 0K) | Escribe un valor de 0 K o más. |
| Unidad que no existe en masa | `convertir_masa(1, 'kg', 'xx')` | `ErrorValidacion`: Unidad desconocida: xx. Unidades válidas: ['kg', 'g', 'mg', 'lb', 'oz', 't', 'slug'] | Usa una de las unidades que muestra el mensaje. |
| Presión negativa | `convertir_presion(-1, 'Pa', 'atm')` | `ErrorValidacion`: El valor debe ser mayor o igual a 0 | Escribe un valor de 0 o más. |
| Unidad que no existe en energía | `convertir_energia(1, 'J', 'xx')` | `ErrorValidacion`: Unidad de destino desconocida: xx | Usa una unidad de la tabla 2.4, con las mayúsculas exactas. |
| Velocidad negativa | `convertir_velocidad(-5, 'm/s', 'km/h')` | `ErrorValidacion`: La velocidad no puede ser negativa | Escribe un valor de 0 o más. |
| Unidad que no existe en ángulo | `convertir_angulo(1, 'grados', 'xx')` | `ErrorValidacion`: Unidad de destino inválida: xx | Usa `grados`, `radianes` o `gradianes`. |

**Consejos:**

- Usa punto como separador decimal.
- Revisa que **De unidad** y **A unidad** sean las que quieres. Si las dos son iguales, el resultado es el mismo valor.
- Si cambias una unidad, vuelve a escribir el valor para actualizar el resultado.
- En los conversores de Python, escribe las unidades entre comillas y con las mayúsculas exactas de la tabla.
- Si ves `ModuleNotFoundError`, estás usando un Python que no tiene ChuspaCalc instalado: usa el mismo Python con el que abres el programa.

## 5. Limitaciones actuales

1. **La ventana solo tiene 4 categorías:** Longitud, Masa, Tiempo y Temperatura. Presión, energía, velocidad y ángulo no aparecen en la ventana.
2. **El comando de la terminal no convierte.** `python -m chuspacalc "Conversión de unidades"` muestra el nombre y la descripción de la herramienta, y con `--json` muestra un JSON con `"parametros": {}` y `"resultado": null`. No recibe valores ni unidades (su ayuda solo tiene `-h`). Por eso las conversiones se hacen en la ventana, y los conversores de presión, energía, velocidad y ángulo se usan desde Python.
3. **En la ventana, el resultado no se actualiza al cambiar solo una unidad.** Hay que volver a introducir el valor.
4. **La ventana y los conversores de Python tienen reglas distintas.** Por ejemplo, la ventana tiene `mi` y acepta valores negativos en longitud y masa, y los conversores de Python no.
5. **Hay un conversor de longitud extendido** (`conversor_longitud_extendido.py`) con cuatro unidades más: `ua`, `al`, `mn` y `pc`. No se usa en la ventana y no se explica en este capítulo.

## 6. Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 12 — Módulo de Geometría](../12-modulo-geometria/README.md)
- [Capítulo siguiente: 14 — Módulo de Matemáticas avanzadas](../14-modulo-matematicas-avanzadas/README.md)