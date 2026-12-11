# Capítulo 11 — Módulo Eléctrica: potencia AC

> **Nota sobre este capítulo:** en la versión actual de ChuspaCalc, las herramientas de este capítulo que puedes abrir desde la ventana son **Potencia Trifásica** y **Conversión de unidades eléctricas**. Los cálculos de potencia monofásica, corrección del factor de potencia, circuitos RC/RL y transformadores existen en el código, pero **no aparecen en la interfaz** ni en la línea de comandos. Más detalles en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica cómo calcular la potencia de un sistema trifásico y cómo convertir entre unidades de potencia y de energía.

En este capítulo aprenderás a:

1. Calcular la potencia activa, reactiva y aparente de un sistema trifásico.
2. Entender qué significan la tensión de línea, la corriente de línea y el factor de potencia.
3. Convertir potencias (W, kW, MW, HP, CV) y energías (J, kJ, Wh, kWh, MJ).
4. Reconocer y resolver los mensajes de error más comunes.

**Requisitos previos**

- Tener ChuspaCalc instalado y funcionando (capítulo 01).
- Conocer la ventana principal y sus menús (capítulo 02).
- Haber leído el capítulo 10 (módulo eléctrica: básica), donde se explican magnitudes como voltaje, corriente y resistencia.

**Cómo abrir cada herramienta.** Primero abre la ventana con:

```bash
python -m chuspacalc.app
```

Después, hay dos caminos, y los dos llevan a la misma pantalla:

- **Carrera → Ingeniería Eléctrica →** nombre de la herramienta.
- **Herramientas →** nombre de la herramienta.

## 2. Explicación detallada paso a paso

### 2.1 Conceptos que necesitas

- **Tensión de línea (V):** es la tensión que se mide entre dos de los tres conductores (fases) del sistema. Es la que pide la herramienta. En una conexión en estrella, la tensión de cada fase es la de línea dividida entre √3 (aproximadamente 1,732).
- **Corriente de línea (A):** es la corriente que circula por cada uno de los conductores de línea.
- **Factor de potencia (cos φ):** un número entre 0 y 1 que indica qué parte de la potencia aparente se aprovecha como potencia útil. Un valor cercano a 1 es mejor.
- **Potencia activa (P, en W):** la potencia que realmente se convierte en trabajo útil, calor o luz.
- **Potencia reactiva (Q, en VAR):** la potencia que va y viene entre la fuente y las bobinas o capacitores, sin convertirse en trabajo.
- **Potencia aparente (S, en VA):** la combinación de las dos anteriores. Es la que debe soportar la instalación.

La herramienta muestra los resultados en W, VAR y VA. Para pasarlos a kW, kVAR o kVA, divide el resultado entre 1000 (o usa la herramienta de conversión de la sección 2.3, que cubre W y kW).

### 2.2 Potencia Trifásica

Ruta: **Carrera → Ingeniería Eléctrica → Potencia Trifásica**.

![Herramienta Potencia Trifásica con 400 V, 10 A y factor de potencia 0.8 en conexión Estrella, con los tres resultados calculados](./captura-01-potencia-trifasica.png)

**Qué ves en la captura:**

- **Texto de ayuda** en la parte superior: indica que debes ingresar el voltaje de línea, la corriente de línea y el factor de potencia.
- **Tres campos de entrada**, uno debajo del otro:
  - **Voltaje de línea (V)** (ejemplo en gris: «Ej: 400»). Aquí está escrito `400`.
  - **Corriente de línea (A)** (ejemplo en gris: «Ej: 10»). Aquí está escrito `10`.
  - **Factor de potencia** (ejemplo en gris: «0.0 - 1.0»). Aquí está escrito `0.8`.
- **Tipo de conexión:** una lista desplegable con dos opciones: **Estrella (Y)** (la que aparece al abrir) y **Triángulo (Δ)**.
- **Dos botones:** **Calcular** y **Limpiar**.
- **Tres campos de resultado**, de solo lectura (muestran «—» mientras no hay cálculo):
  - **Potencia Activa (W):** `5542.5626`
  - **Potencia Reactiva (VAR):** `4156.9219`
  - **Potencia Aparente (VA):** `6928.2032`
- Debajo de los resultados hay una línea reservada para mensajes de error, en rojo. Está vacía cuando todo salió bien.

**Cómo usarla:**

1. Escribe el **Voltaje de línea (V)**. Debe ser mayor que 0.
2. Escribe la **Corriente de línea (A)**. Debe ser mayor que 0.
3. Escribe el **Factor de potencia**, un número entre 0 y 1 (ambos incluidos).
4. Elige el **Tipo de conexión**.
5. Pulsa **Calcular**. Los tres resultados se muestran redondeados a 4 decimales.
6. Para empezar de nuevo, pulsa **Limpiar**: borra las entradas, los resultados y los errores, y vuelve la conexión a **Estrella (Y)**.

> **Nota:** el resultado es el mismo con **Estrella (Y)** y con **Triángulo (Δ)**, porque la herramienta trabaja con la tensión y la corriente de **línea**, y con esos valores la fórmula no cambia.

Las fórmulas que usa son:

- Potencia aparente: S = √3 · V · I
- Potencia activa: P = S · cos φ
- Potencia reactiva: Q = S · sen φ

donde V es la tensión de línea, I la corriente de línea y φ el ángulo que corresponde al factor de potencia.

### 2.3 Conversión de unidades eléctricas

Ruta: **Carrera → Ingeniería Eléctrica → Conversión de unidades eléctricas**.

![Herramienta Conversión de unidades eléctricas con la categoría Potencia, de HP a kW, con el valor 5 y el resultado 3.7285](./captura-02-conversion-unidades-electricas.png)

**Qué ves en la captura:**

- **Categoría:** lista desplegable con **Potencia** y **Energía**.
- **De unidad:** lista desplegable con la unidad de origen. Aquí está elegida **HP**.
- **A unidad:** lista desplegable con la unidad de destino. Aquí está elegida **kW**.
- **Valor:** campo para escribir el número (ejemplo en gris: «Ingrese el valor numérico»). Aquí está escrito `5`.
- **Convertir:** el botón que realiza la conversión.
- **Resultado:** campo de solo lectura (muestra «—» mientras no hay conversión). Aquí aparece `3.7285`.
- Debajo hay una línea reservada para mensajes de error, en rojo, vacía cuando todo salió bien.

**Unidades disponibles:**

| Categoría | Unidades |
|---|---|
| Potencia | W, kW, MW, HP, CV |
| Energía | J, kJ, Wh, kWh, MJ |

**Cómo usarla:**

1. Elige la **Categoría**. Al cambiarla, las listas de unidades se actualizan, el resultado se borra y desaparece cualquier error. Al abrir la herramienta, el valor inicial es **Potencia**, de **W** a **kW**.
2. Elige la unidad en **De unidad** y la unidad en **A unidad**.
3. Escribe el **Valor**.
4. Pulsa **Convertir**. El resultado se redondea a 6 decimales.

> **Nota:** esta herramienta solo convierte dentro de la misma categoría. No puedes pasar de W a kWh, porque una es potencia y la otra es energía.

Para estas conversiones el programa usa los valores 1 HP = 745,7 W y 1 CV = 735,5 W.

## 3. Ejemplos completos de principio a fin

### Ejemplo 1 — Potencia de un motor trifásico en estrella

**Datos de entrada:** red de 400 V de línea, corriente de línea de 10 A, factor de potencia 0.8, conexión en estrella.

1. Abre la ventana con `python -m chuspacalc.app`.
2. Entra en **Carrera → Ingeniería Eléctrica → Potencia Trifásica**.
3. En **Voltaje de línea (V)** escribe `400`.
4. En **Corriente de línea (A)** escribe `10`.
5. En **Factor de potencia** escribe `0.8`.
6. Deja **Tipo de conexión** en **Estrella (Y)**.
7. Pulsa **Calcular**.

**Resultado obtenido:**

| Campo | Valor |
|---|---|
| Potencia Activa (W) | `5542.5626` |
| Potencia Reactiva (VAR) | `4156.9219` |
| Potencia Aparente (VA) | `6928.2032` |

**Interpretación:** el motor consume unos 5,54 kW de potencia útil y la instalación debe soportar unos 6,93 kVA.

### Ejemplo 2 — Carga trifásica en triángulo

**Datos de entrada:** 380 V de línea, 25 A de línea, factor de potencia 0.85, conexión en triángulo.

1. Entra en **Carrera → Ingeniería Eléctrica → Potencia Trifásica**.
2. Escribe `380` en **Voltaje de línea (V)**, `25` en **Corriente de línea (A)** y `0.85` en **Factor de potencia**.
3. En **Tipo de conexión** elige **Triángulo (Δ)**.
4. Pulsa **Calcular**.

**Resultado obtenido:**

| Campo | Valor |
|---|---|
| Potencia Activa (W) | `13986.3103` |
| Potencia Reactiva (VAR) | `8667.9366` |
| Potencia Aparente (VA) | `16454.4827` |

**Interpretación:** la carga consume unos 13,99 kW de potencia útil, con una potencia aparente de unos 16,45 kVA.

### Ejemplo 3 — Convertir la potencia de un motor de HP a kW

**Datos de entrada:** un motor de 5 HP.

1. Entra en **Carrera → Ingeniería Eléctrica → Conversión de unidades eléctricas**.
2. En **Categoría** deja **Potencia**.
3. En **De unidad** elige **HP** y en **A unidad** elige **kW**.
4. En **Valor** escribe `5`.
5. Pulsa **Convertir**.

**Resultado obtenido:** `3.7285` (es decir, 3,7285 kW).

### Ejemplo 4 — Convertir energía de kWh a J

**Datos de entrada:** un consumo de 2.5 kWh.

1. En **Categoría** elige **Energía**.
2. En **De unidad** elige **kWh** y en **A unidad** elige **J**.
3. En **Valor** escribe `2.5`.
4. Pulsa **Convertir**.

**Resultado obtenido:** `9000000.0` (es decir, 9 000 000 J).

## 4. Errores frecuentes y consejos prácticos

Los mensajes aparecen en rojo debajo de los campos de cada herramienta. Si hay un error, los campos de resultado quedan vacíos.

| Problema | Mensaje o síntoma | Qué hacer |
|---|---|---|
| Dejaste un campo vacío en Potencia Trifásica. | «Error: El campo voltaje es obligatorio.» (o `corriente`, o `factor_potencia`, según el campo vacío) | Completa los tres campos antes de pulsar **Calcular**. |
| Escribiste texto o usaste coma decimal (por ejemplo `0,8`). | «Error: El valor «0,8» de factor_potencia no es un número válido.» | Escribe el número con **punto** decimal: `0.8`. |
| Escribiste voltaje o corriente igual a 0 o negativos. | «Error: El valor de voltaje debe ser mayor que cero.» | Usa un valor mayor que 0. |
| El factor de potencia es mayor que 1 (o menor que 0). | «Error: El valor de 'factor_potencia' no puede ser mayor que 1.0 (valor recibido: 1.5).» | El factor de potencia va de 0 a 1. Si te dan un porcentaje (85 %), escríbelo como `0.85`. |
| Pulsaste **Convertir** sin escribir nada. | «Error: ingrese un valor numérico.» | Escribe el valor que quieres convertir. |
| Escribiste texto en **Valor** de la conversión. | «Error: «abc» no es un número válido.» | Escribe solo números, con punto decimal. |

**Consejos:**

- En Potencia Trifásica, usa la tensión **de línea**, no la de fase. Si solo tienes la de fase en una conexión en estrella, multiplícala por √3 (≈ 1,732).
- Los resultados están en W, VAR y VA. Divide entre 1000 para obtener kW, kVAR y kVA.
- Pulsa **Limpiar** antes de un cálculo nuevo para no arrastrar valores anteriores.
- En la conversión, cambia primero la **Categoría** y después las unidades: al cambiar la categoría se reinician las listas.

## 5. Limitaciones actuales

El código de ChuspaCalc incluye cálculos de **potencia monofásica**, **corrección del factor de potencia con banco de capacitores**, **circuitos RC y RL** (constante de tiempo y carga del capacitor) y **transformadores monofásicos**, pero **no están registrados como herramientas**, así que no se pueden abrir desde los menús de la ventana. Por eso este capítulo documenta solo las herramientas disponibles.

Además, **la línea de comandos todavía no ejecuta las herramientas de la carrera Eléctrica**. Si escribes, por ejemplo:

## Conceptos de apoyo: frecuencia, factor de potencia y RC/RL

> **Nota:** estos cálculos (corrección del factor de potencia y circuitos RC/RL) aún no están disponibles como herramientas de ChuspaCalc; se explican aquí para que entiendas los conceptos. Consulta la sección "5. Limitaciones actuales".

### Frecuencia (Hz) en circuitos de corriente alterna

La frecuencia indica cuántos ciclos completos de la onda de tensión ocurren en un segundo y se mide en hercios (Hz). En Bolivia y en gran parte del mundo la red eléctrica trabaja a **50 Hz**; en otros países, como Estados Unidos, a **60 Hz**.

- La frecuencia **no cambia** el cálculo de potencia trifásica con tensión, corriente y factor de potencia (P = √3 · V · I · cos φ). Por eso la herramienta Potencia Trifásica no la pide.
- La frecuencia **sí importa** cuando hay bobinas o capacitores, porque determina su reactancia:
  - Reactancia inductiva: X_L = 2π · f · L (aumenta con la frecuencia).
  - Reactancia capacitiva: X_C = 1 / (2π · f · C) (disminuye con la frecuencia).
- Ejemplo: un capacitor de 100 µF a 50 Hz tiene X_C = 1 / (2π · 50 · 0.0001) ≈ **31.83 Ω**; a 60 Hz baja a ≈ **26.53 Ω**.

### Cómo interpretar la corrección del factor de potencia

Un factor de potencia bajo (por ejemplo 0.8) significa que parte de la corriente solo "va y viene" para alimentar motores o transformadores (potencia reactiva) y no produce trabajo útil. Eso obliga a usar cables y transformadores más grandes y puede generar recargos en la factura.

Un **banco de capacitores** aporta potencia reactiva y reduce lo que se toma de la red. La potencia reactiva que debe aportar el banco es:

Q_c = P · (tan φ₁ − tan φ₂)

Ejemplo con la carga del capítulo (P = 5542.56 W, cos φ₁ = 0.8) para llevarla a cos φ₂ = 0.95:

- tan φ₁ = 0.75 y tan φ₂ ≈ 0.3287
- Q_c ≈ 5542.56 · (0.75 − 0.3287) ≈ **2335 VAR**

Interpretación: con un banco de unos 2.3 kVAR, la potencia aparente baja de 6928 VA a unos 5834 VA, así que la misma potencia útil se entrega con menos corriente. Si se corrige de más (factor de potencia adelantado) también aparecen problemas, por lo que conviene no pasarse de ≈ 0.95–0.98.

### Cómo interpretar la constante de tiempo en circuitos RC y RL

La constante de tiempo **τ** (tau) indica qué tan rápido responde un circuito a un cambio brusco de tensión:

- Circuito RC: τ = R · C. Ejemplo: 10 kΩ y 100 µF → τ = 1 s.
- Circuito RL: τ = L / R. Ejemplo: 0.5 H y 100 Ω → τ = 5 ms.

| Tiempo transcurrido | Avance del proceso (carga del capacitor o corriente en la bobina) |
|---|---|
| 1 τ | ≈ 63.2 % del valor final |
| 2 τ | ≈ 86.5 % |
| 3 τ | ≈ 95.0 % |
| 5 τ | ≈ 99.3 % (se considera régimen estable) |

Un τ grande significa un circuito "lento"; uno pequeño, un circuito "rápido". En el ejemplo RC, el capacitor tarda unos 5 s (5 τ) en cargarse casi por completo.

```bash
python -m chuspacalc "Potencia Trifásica"
```

el programa responde que la herramienta «aún está en construcción y no está disponible». Por ahora, usa la ventana gráfica.

Evidencia: el comando `python -m chuspacalc listar --carrera electrica` muestra las herramientas que hoy existen para esta carrera:

```bash
python -m chuspacalc listar --carrera electrica
```

![Terminal con el comando listar --carrera electrica y las herramientas disponibles de Ingeniería Eléctrica](./captura-03-listar-electrica.png)

**Qué ves en la captura:**

- El comando escrito en la terminal.
- Debajo, el título **Ingeniería Eléctrica** subrayado con una línea.
- Una lista de herramientas con su descripción corta: Conversión de unidades eléctricas, Divisor de tensión, Ley de Ohm y Potencia Trifásica.
- No aparece ninguna herramienta de corrección del factor de potencia, circuitos RC/RL ni transformadores.

Divisor de tensión y Ley de Ohm se explican en el capítulo 10.

## 6. Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 10 — Módulo Eléctrica: básica](../10-modulo-electrica-basica/README.md)
- [Capítulo siguiente: 12 — Módulo de Geometría](../12-modulo-geometria/README.md)
