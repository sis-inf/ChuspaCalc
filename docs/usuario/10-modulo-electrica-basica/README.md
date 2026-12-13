# Capítulo 10 — Módulo eléctrica: básica

## 1. Propósito y qué aprenderás en este capítulo

Este capítulo explica las herramientas básicas de Ingeniería Eléctrica de ChuspaCalc: la Ley de Ohm, el divisor de tensión, la resistencia equivalente de circuitos en serie y en paralelo, y la caída de tensión en un conductor. Para cada una verás qué calcula, en qué unidad se escribe cada dato, qué valores se aceptan y cómo leer el resultado.

**Al terminar sabrás:**

- Calcular el voltaje, la corriente o la resistencia con la Ley de Ohm, desde la ventana y desde la terminal.
- Calcular la tensión de salida de un divisor de tensión, o la resistencia que necesitas para obtener una tensión concreta.
- Obtener la resistencia equivalente de varias resistencias en serie o en paralelo.
- Saber si la caída de tensión de un cable está dentro del límite admisible.
- Reconocer los mensajes de error más comunes y corregirlos.

**Requisitos previos:**

- Haber completado el [Capítulo 01](../01-instalacion-y-primer-inicio/README.md): ChuspaCalc instalado y entorno virtual activo.
- Conocer la [interfaz gráfica principal](../02-interfaz-grafica-principal/README.md) y el [modo CLI](../03-modo-cli-y-comandos/README.md).
- Conocer, a nivel básico, qué son el voltaje, la corriente y la resistencia.

> **Nota importante:** solo la **Ley de Ohm** y el **Divisor de tensión** tienen ventana propia, en el menú **Carrera > Ingeniería Eléctrica**. Los cálculos de **serie/paralelo** y de **caída de tensión** no tienen botón ni subcomando: se piden escribiendo una línea de Python en la terminal, como se explica en las secciones 2.6 y 2.7.

## 2. Explicación detallada paso a paso

### 2.1 Cómo abrir las herramientas

Con el entorno virtual activo, abre la ventana de ChuspaCalc con:

```text
python -m chuspacalc.app
```

En la barra de menús (**Archivo**, **Carrera**, **Herramientas**, **Ayuda**) entra en **Carrera > Ingeniería Eléctrica** y elige **Ley de Ohm** o **Divisor de tensión**. El formulario de la herramienta aparece en el centro de la ventana.

> **Nota:** en Windows, si PowerShell no deja activar el entorno virtual («la ejecución de scripts está deshabilitada en este sistema»), escribe primero `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force`. Solo afecta a esa ventana de PowerShell.

### 2.2 Unidades

Escribe todos los datos en estas unidades. ChuspaCalc **no convierte unidades**: usa el número tal como lo escribes.

| Magnitud | Símbolo | Unidad | Equivalencias útiles |
|---|---|---|---|
| Voltaje o tensión | V | voltios (V) | 1 kV = 1 000 V |
| Corriente | I | amperios (A) | 1 mA = 0.001 A |
| Resistencia | R | ohmios (Ω) | 1 kΩ = 1 000 Ω |
| Potencia (resultado) | P | vatios (W) | 1 kW = 1 000 W |
| Longitud de un cable | L | metros (m) | 1 km = 1 000 m |
| Sección de un cable | S | milímetros cuadrados (mm²) | — |

> **Advertencia:** usa **punto** para los decimales (`0.5`, no `0,5`). Si escribes `2,2k` o `2k2` en lugar de `2200`, el valor no se acepta.

### 2.3 Ley de Ohm (ventana)

La Ley de Ohm relaciona las tres magnitudes: **V = I × R**. Conociendo dos de ellas, ChuspaCalc calcula la tercera y, además, la potencia **P = V × I**.

En la ventana verás:

- La ayuda «Ingresa dos valores y deja vacío el tercero para calcularlo.»
- Tres casillas: **Voltaje (V)**, **Corriente (A)** y **Resistencia (Ω)**. Cuando están vacías muestran el texto gris «Dejar vacío para calcular».
- Los botones **Calcular** y **Limpiar**.
- La casilla **Potencia (W):**, que solo muestra el resultado (no se puede escribir en ella).

**Cómo usarla:**

1. Escribe dos de las tres magnitudes.
2. Deja **vacía** la que quieres calcular.
3. Pulsa **Calcular**. Las tres casillas se rellenan con los valores finales y la potencia aparece en **Potencia (W):**. Los resultados se redondean a 4 decimales.
4. Pulsa **Limpiar** para borrar todo y empezar otro cálculo.

**Validaciones:** si algo no es correcto, aparece un mensaje en **rojo** debajo de la potencia:

| Mensaje | Qué significa |
|---|---|
| `Error: «abc» no es un número válido.` | Escribiste letras u otro texto que no es un número. |
| `Error: el valor de V debe ser positivo.` (o de `I`, o de `R`) | Escribiste un número negativo. |
| `Deja vacío el campo que deseas calcular.` | Llenaste las tres casillas. |
| `Ingresa exactamente dos valores.` | Llenaste una sola casilla o ninguna. |

Tampoco se puede dividir entre cero: la resistencia no puede ser 0 cuando calculas la corriente, ni la corriente puede ser 0 cuando calculas la resistencia.

![Ventana de ChuspaCalc con la herramienta Ley de Ohm: voltaje 12.0, corriente 3.0 calculada, resistencia 4.0 y potencia 36.0 W](./captura-01-ley-de-ohm.png)

*Captura 1: herramienta Ley de Ohm con un resultado.*

**Qué ves en pantalla:**

- Arriba, la barra de título **ChuspaCalc** y los menús **Archivo**, **Carrera**, **Herramientas** y **Ayuda**.
- Debajo, la frase de ayuda «Ingresa dos valores y deja vacío el tercero para calcularlo.».
- Las tres casillas ya calculadas: **Voltaje (V)** `12.0`, **Corriente (A)** `3.0` y **Resistencia (Ω)** `4.0`. Se escribieron 12 y 4, se dejó la corriente vacía y ChuspaCalc calculó 3 A.
- Los botones **Calcular** y **Limpiar**, uno junto al otro.
- Abajo, **Potencia (W):** `36.0`, es decir, 12 V × 3 A = 36 W.

### 2.4 Ley de Ohm (terminal)

La Ley de Ohm también tiene un subcomando en el CLI. El nombre lleva espacios, así que va **entre comillas**. Indica solo las **dos** magnitudes que conoces:

```text
python -m chuspacalc "Ley de Ohm" --voltaje 12 --resistencia 4
```

Resultado:

```text
{'voltaje': 12.0, 'unidad_v': 'V', 'corriente': 3.0, 'unidad_i': 'A', 'resistencia': 4.0, 'unidad_r': 'Ω'}
```

Las opciones son `--voltaje` (V), `--corriente` (A) y `--resistencia` (Ω). La magnitud que no escribes es la que se calcula. En la terminal no se muestra la potencia.

> **Nota:** en PowerShell, si ves letras raras en lugar de `Ω`, escribe antes `$env:PYTHONIOENCODING = "utf-8"`.

### 2.5 Divisor de tensión (ventana)

Un divisor de tensión son dos resistencias en serie, **R1** y **R2**, conectadas a una tensión de entrada **V_in**. Entre las dos resistencias se obtiene una tensión de salida menor, **V_out**:

**V_out = V_in × R2 / (R1 + R2)**

En la ventana verás:

- Una **lista desplegable** con tres modos:
  - «Calcular V_out conociendo V_in, R1 y R2»
  - «Calcular R2 conociendo V_in, V_out y R1»
  - «Calcular R1 conociendo V_in, V_out y R2»
- Un pequeño esquema del circuito: `V_in ─[R1]─┬─[R2]─ GND`, con `V_out` en el punto de unión.
- Cuatro casillas: **V_in (V)**, **V_out (V)**, **R1 (Ω)** y **R2 (Ω)**.
- El botón **Calcular**.

**Cómo usarla:**

1. Elige el modo en la lista desplegable. La casilla del valor que se va a calcular queda **bloqueada** (no se puede escribir en ella).
2. Escribe los otros tres valores.
3. Pulsa **Calcular**. El resultado aparece en la casilla bloqueada, con **2 decimales**.

**Validaciones:** si algo no es correcto, se abre una ventana titulada **Error** con la explicación. Ciérrala con **OK**, corrige el dato y vuelve a calcular. Las reglas son:

- R1 y R2 deben ser **mayores que cero**.
- Todas las casillas que usa el modo deben tener un número. Si alguna queda vacía o tiene texto, aparece el aviso de error.
- Para calcular R2: `V_in debe ser mayor que V_out.`
- Para calcular R1: `V_out debe ser mayor que cero.` y `V_out no puede ser mayor que V_in.`

En el CLI, `python -m chuspacalc "Divisor de tensión"` solo muestra la descripción de la herramienta; el cálculo se hace en la ventana.

![Ventana de ChuspaCalc con la herramienta Divisor de tensión: V_in 12, R1 1000, R2 2000 y V_out calculado 8.00](./captura-02-divisor-tension.png)

*Captura 2: Divisor de tensión calculando V_out.*

**Qué ves en pantalla:**

- Arriba, la lista desplegable con el modo «Calcular V_out conociendo V_in, R1 y R2».
- Debajo, el esquema del circuito con `V_in`, `[R1]`, `[R2]`, `GND` y la salida `V_out`.
- Las casillas: **V_in (V)** `12`, **V_out (V)** `8.00` (el resultado), **R1 (Ω)** `1000` y **R2 (Ω)** `2000`.
- El botón **Calcular** a todo lo ancho.
- En la barra inferior, el texto «Herramienta activa: HerramientaDivisorTension», que indica qué herramienta está abierta.

El resultado se comprueba así: 12 × 2000 / (1000 + 2000) = 12 × 2/3 = 8 V.

### 2.6 Resistencias en serie y en paralelo (terminal)

Estos cálculos no tienen ventana. Se escriben en la terminal, con el entorno virtual activo y en **una sola línea**.

**En serie** (las resistencias se suman: R = R1 + R2 + …):

```text
python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_serie; print(resistencia_serie(100, 220, 330))"
```

**En paralelo** (1/R = 1/R1 + 1/R2 + …):

```text
python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_paralelo; print(resistencia_paralelo(100, 220, 330))"
```

- Escribe los valores en **ohmios**, separados por comas, entre los paréntesis.
- Se necesitan **al menos 2 resistencias**, y todas deben ser **mayores que 0**.
- El resultado es un solo número, en ohmios.

También existe otro cálculo de paralelo que recibe los valores dentro de **corchetes** (una lista):

```text
python -c "from chuspacalc.modulos.electricidad.resistencia_paralelo import calcular_resistencia_paralelo; print(calcular_resistencia_paralelo([100, 100]))"
```

Con este, los corchetes son obligatorios y la lista no puede estar vacía.

![Terminal PowerShell con tres cálculos: resistencia en serie 650.0, resistencia en paralelo 56.89655172413793 y paralelo con lista 50.0](./captura-03-serie-paralelo.png)

*Captura 3: resistencias en serie y en paralelo calculadas en la terminal.*

**Qué ves en pantalla:**

- La ventana de **Windows PowerShell** con el entorno activo: cada línea empieza con `(.venv)`.
- Primer comando: `resistencia_serie(100, 220, 330)`. Debajo aparece `650.0`: 100 + 220 + 330 = 650 Ω.
- Segundo comando: `resistencia_paralelo(100, 220, 330)`. Debajo aparece `56.89655172413793`: unos 56.9 Ω, menos que la resistencia más pequeña, como ocurre siempre en paralelo.
- Tercer comando: `calcular_resistencia_paralelo([100, 100])`. Debajo aparece `50.0`: dos resistencias iguales en paralelo dan la mitad de una de ellas.
- Los comandos largos se ven partidos en dos líneas solo por el ancho de la ventana; se escriben en una sola.

### 2.7 Caída de tensión en un conductor (terminal)

Calcula cuántos voltios se pierden en un cable de ida y vuelta (circuito monofásico) e indica si la pérdida es aceptable:

**ΔV = 2 × ρ × L × I / S**

```text
python -c "from chuspacalc.modulos.electrica.caida_tension import calcular_caida; print(calcular_caida(30, 10, 4))"
```

Los datos van en este orden:

| Dato | Significado | Unidad | Restricción |
|---|---|---|---|
| `longitud` | Largo del cable (solo ida) | m | Mayor que 0 |
| `corriente` | Corriente que circula | A | Mayor que 0 |
| `seccion` | Sección del cable | mm² | Mayor que 0 |
| `material` (opcional) | `'cobre'` (por omisión) o `'aluminio'` | — | Solo esos dos valores |
| `tension` (opcional) | Tensión de referencia | V | Mayor que 0; por omisión 220 |
| `factor_potencia` (opcional) | Factor de potencia de la carga | — | Entre 0 y 1; por omisión 1 |

Para indicar un dato opcional, escríbelo con su nombre, por ejemplo `calcular_caida(30, 10, 4, material='aluminio')`.

El resultado muestra `caida_v` (voltios perdidos), `porcentaje` (respecto a la tensión de referencia), `admisible` (`True` si la caída es del 3 % o menos; `False` si la supera) y `tension_v` (la tensión de referencia usada).

## 3. Ejemplos completos de principio a fin

### Ejemplo 1: corriente y potencia de una carga de 4 Ω a 12 V (ventana)

**Datos:** una resistencia de 4 Ω conectada a 12 V. ¿Qué corriente circula y qué potencia consume?

1. Activa el entorno virtual y ejecuta `python -m chuspacalc.app`.
2. Abre **Carrera > Ingeniería Eléctrica > Ley de Ohm**.
3. En **Voltaje (V)** escribe `12`.
4. Deja **Corriente (A)** vacía.
5. En **Resistencia (Ω)** escribe `4`.
6. Pulsa **Calcular**.

**Resultado exacto:** Voltaje `12.0`, Corriente `3.0`, Resistencia `4.0` y Potencia (W) `36.0`.

**Cómo leerlo:** circulan 3 A y la carga consume 36 W. (Ver la Captura 1.)

**El mismo cálculo en la terminal:**

```text
python -m chuspacalc "Ley de Ohm" --voltaje 12 --resistencia 4
```

```text
{'voltaje': 12.0, 'unidad_v': 'V', 'corriente': 3.0, 'unidad_i': 'A', 'resistencia': 4.0, 'unidad_r': 'Ω'}
```

### Ejemplo 2: tensión de salida de un divisor (ventana)

**Datos:** una fuente de 12 V con R1 = 1000 Ω y R2 = 2000 Ω. ¿Qué tensión sale entre las dos resistencias?

1. Con la ventana abierta, entra en **Carrera > Ingeniería Eléctrica > Divisor de tensión**.
2. En la lista desplegable deja «Calcular V_out conociendo V_in, R1 y R2».
3. En **V_in (V)** escribe `12`.
4. En **R1 (Ω)** escribe `1000`.
5. En **R2 (Ω)** escribe `2000`.
6. Pulsa **Calcular**.

**Resultado exacto:** en **V_out (V)** aparece `8.00`.

**Cómo leerlo:** la salida es de 8 V, dos tercios de la entrada, porque R2 es dos tercios de la resistencia total. (Ver la Captura 2.)

**Para obtener una tensión concreta:** si necesitas 5 V a partir de 12 V con R1 = 1000 Ω, elige «Calcular R2 conociendo V_in, V_out y R1», escribe V_in `12`, V_out `5` y R1 `1000`, y pulsa **Calcular**. En **R2 (Ω)** aparece `714.29`.

### Ejemplo 3: tres resistencias en serie y en paralelo (terminal)

**Datos:** resistencias de 100 Ω, 220 Ω y 330 Ω.

1. Abre la terminal en la carpeta del proyecto y activa el entorno virtual.
2. Para la conexión en serie, escribe y pulsa Enter:

   ```text
   python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_serie; print(resistencia_serie(100, 220, 330))"
   ```

3. Para la conexión en paralelo, escribe y pulsa Enter:

   ```text
   python -c "from chuspacalc.modulos.electrica.circuito_serie_paralelo import resistencia_paralelo; print(resistencia_paralelo(100, 220, 330))"
   ```

**Resultado exacto:**

```text
650.0
56.89655172413793
```

**Cómo leerlo:** en serie la resistencia total es de 650 Ω; en paralelo baja a unos 56.9 Ω. (Ver la Captura 3.)

### Ejemplo 4: caída de tensión en un cable de cobre (terminal)

**Datos:** un cable de cobre de 30 m y 4 mm² que lleva 10 A, en una instalación de 220 V.

1. Escribe y pulsa Enter:

   ```text
   python -c "from chuspacalc.modulos.electrica.caida_tension import calcular_caida; print(calcular_caida(30, 10, 4))"
   ```

**Resultado exacto:**

```text
{'caida_v': 2.58, 'porcentaje': 1.1727, 'admisible': True, 'tension_v': 220.0}
```

**Cómo leerlo:** el cable pierde 2.58 V, un 1.17 % de 220 V. Como no pasa del 3 %, la caída es **admisible** (`True`).

## 4. Errores frecuentes y consejos prácticos

| Problema | Causa | Solución |
|---|---|---|
| `Ingresa exactamente dos valores.` (Ley de Ohm) | Llenaste solo una casilla o ninguna. | Escribe dos magnitudes y deja vacía la tercera. |
| `Deja vacío el campo que deseas calcular.` (Ley de Ohm) | Llenaste las tres casillas. | Pulsa **Limpiar** y escribe solo dos valores. |
| `Error: el valor de R debe ser positivo.` (Ley de Ohm) | Escribiste un número negativo. | Escribe el valor sin signo menos. |
| Ventana **Error** al calcular el divisor | Una casilla necesaria está vacía, tiene texto, o R1/R2 valen 0 o menos. | Revisa que las tres casillas del modo tengan números y que las resistencias sean positivas. |
| `V_in debe ser mayor que V_out.` (divisor) | Pediste una salida igual o mayor que la entrada. | Un divisor solo **reduce** la tensión: usa una V_out menor que V_in. |
| `ErrorValidacion: Se requieren al menos 2 resistencias.` | En serie o paralelo escribiste una sola resistencia. | Escribe dos o más valores separados por comas. |
| `ErrorValidacion: Todas las resistencias deben ser mayores que 0 (...)` | Alguna resistencia vale 0 o es negativa. | Revisa el valor indicado entre paréntesis. |
| `ErrorValidacion: Las resistencias deben proporcionarse en una lista.` | Usaste `calcular_resistencia_paralelo` sin corchetes. | Escribe los valores entre corchetes: `([100, 100])`. |
| `ValueError: Material '...' no reconocido...` (caída de tensión) | Escribiste un material distinto de cobre o aluminio. | Usa `'cobre'` o `'aluminio'`. |
| `ModuleNotFoundError: No module named 'chuspacalc'`, o la ventana no se abre | El entorno virtual no está activo. | Actívalo como en el Capítulo 01. |
| «la ejecución de scripts está deshabilitada» al activar el entorno | Política de seguridad de PowerShell. | Ejecuta `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force` y vuelve a activarlo. |
| `chuspacalc: error: argument herramienta: invalid choice: 'Ley' ...` en el CLI | Escribiste `Ley de Ohm` sin comillas. | Pon el nombre entre comillas: `"Ley de Ohm"`. |

En la terminal, cuando hay un error aparecen varias líneas de aviso: la **última línea** es la que explica la causa.

**Consejos:**

- Antes de calcular, convierte todo a V, A, Ω, m y mm² (por ejemplo, 2.2 kΩ = 2200 Ω).
- Comprueba el resultado con una cuenta rápida: en serie el total siempre es mayor que la resistencia más grande; en paralelo, siempre menor que la más pequeña.
- En el divisor de tensión, V_out siempre debe quedar entre 0 y V_in.
- Si la caída de tensión sale `admisible: False`, prueba con una sección mayor: al doblar la sección, la caída se reduce a la mitad.

## 5. Navegación del manual

- Índice del manual: [../README.md](../README.md)
- Capítulo anterior: [09 — Módulo civil: pandeo, vial y terreno](../09-modulo-civil-pandeo-vial-terreno/README.md)
- Capítulo siguiente: [11 — Módulo eléctrica: potencia AC](../11-modulo-electrica-potencia-ac/README.md)
