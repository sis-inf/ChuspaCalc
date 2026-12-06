# Capítulo 15 — Módulo de Sistemas

> **Nota sobre este capítulo:** en la versión actual de ChuspaCalc, la carrera **Ingeniería de Sistemas e Informática** tiene **5 herramientas**: Complemento a 2, Conversión de bases, Mapas de Karnaugh, Tabla ASCII y Tablas de verdad. Las herramientas de subredes, paridad y color **no aparecen en la interfaz**. Más detalles en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

El módulo de Sistemas reúne herramientas para trabajar con números en distintas bases, lógica booleana y códigos de caracteres.

En este capítulo aprenderás a:

1. Convertir números entre decimal, binario, octal y hexadecimal.
2. Pasar un número con signo a complemento a 2 y volver a decimal.
3. Generar la tabla de verdad de una expresión booleana.
4. Simplificar una expresión con un mapa de Karnaugh.
5. Consultar el código ASCII de un carácter y listar rangos de la tabla.

**Requisitos previos**

- Tener ChuspaCalc instalado y funcionando (capítulo 01).
- Conocer la ventana principal y sus menús (capítulo 02).

**Cómo abrir cada herramienta.** Hay dos caminos, los dos llevan a la misma pantalla:

- **Carrera → Ingeniería de Sistemas e Informática →** nombre de la herramienta.
- **Herramientas →** nombre de la herramienta (están al final de la lista).

## 2. Explicación detallada paso a paso

### 2.1 Conversión de bases

Ruta: **Carrera → Ingeniería de Sistemas e Informática → Conversión de bases**.

![Herramienta Conversión de bases con el valor 255 convertido: Binario 11111111, Octal 377 y Hexadecimal FF](./captura-01-conversion-bases.png)

**Qué ves en la captura:**

- Cuatro campos: **Decimal**, **Binario**, **Octal** y **Hexadecimal**. Vacíos, muestran un ejemplo en gris: `Ej: 255`, `Ej: 11111111`, `Ej: 377` y `Ej: FF`.
- Dos botones: **Convertir** y **Limpiar**.
- En la captura se escribió `255` en Decimal y se presionó Convertir: los otros tres campos se llenaron solos.

**Cómo se usa:**

1. Escribe el número en **un solo campo**, el que corresponda a su base.
2. Presiona **Convertir**. También convierte al presionar Enter o al cambiar de campo.
3. Los otros tres campos se llenan con el resultado.
4. Presiona **Limpiar** para empezar de nuevo.

**Formato de entrada:**

| Campo | Qué puedes escribir |
|---|---|
| Decimal | Dígitos del 0 al 9. |
| Binario | Solo `0` y `1`. |
| Octal | Dígitos del 0 al 7. |
| Hexadecimal | Dígitos del 0 al 9 y letras de la A a la F. |

- Puedes poner un signo `+` o `-` al inicio.
- **No** se aceptan prefijos como `0b` o `0x`: escribe solo los dígitos.
- Si vacías un campo y conviertes, los demás se limpian.
- El hexadecimal calculado por el programa sale en mayúsculas (`FF`). Si tú escribes `ff` en minúsculas, ese campo se queda tal cual lo escribiste, y los demás se llenan igual (255, 11111111 y 377).

### 2.2 Complemento a 2

Ruta: **Carrera → Ingeniería de Sistemas e Informática → Complemento a 2**.

![Herramienta Complemento a 2 con 8 bits: el decimal -5 convertido a 11111011](./captura-02-complemento-a-2.png)

**Qué ves en la captura:**

- Arriba, el selector **Bits:** con las opciones 4, 8, 16 y 32. Por defecto está en **4**.
- Debajo, una etiqueta con el rango permitido. Con 4 bits dice «Rango con 4 bits: -8 a 7», y con 8 bits dice «Rango con 8 bits: -128 a 127».
- La sección **Número decimal** con el botón **Decimal → Complemento a 2**.
- La sección **Número binario** con el botón **Complemento a 2 → Decimal**.
- Los cuadros de resultado son de solo lectura: no se escribe en ellos.

**Cómo se usa:**

1. Elige primero la cantidad de **Bits**.
2. Para pasar a binario: escribe un decimal (ejemplo `-5`) y presiona **Decimal → Complemento a 2**.
3. Para volver a decimal: escribe un binario con **exactamente** esa cantidad de bits (ejemplo `11111011` con 8 bits) y presiona **Complemento a 2 → Decimal**.

### 2.3 Tablas de verdad

Ruta: **Carrera → Ingeniería de Sistemas e Informática → Tablas de verdad**.

![Herramienta Tablas de verdad con la expresión A AND (B OR C) y su tabla de 8 filas](./captura-03-tablas-de-verdad.png)

**Qué ves en la captura:**

- Arriba, el texto de ayuda con los operadores aceptados y el ejemplo `A AND (B OR C)`.
- Un campo para escribir la expresión y el botón **Generar tabla**.
- La tabla generada: una columna por cada variable (A, B, C) y una última columna **Resultado**, con 8 filas.
- Abajo, el botón **Copiar tabla al portapapeles**. Está en gris hasta que generas una tabla. Al usarlo, muestra «Tabla copiada al portapapeles.».

**Cómo escribir la expresión:**

| Operación | Cómo se escribe |
|---|---|
| Y (AND) | `AND`, `&`, `*` o `∧` |
| O (OR) | `OR`, `\|`, `+` o `∨` |
| NO (NOT) | `NOT`, `!`, `~` o `¬` |
| O exclusivo (XOR) | `XOR` o `^` |

- Las variables son letras **mayúsculas** de la A a la Z, hasta **4 variables**.
- Las únicas constantes permitidas son `0` y `1`.
- Usa paréntesis para agrupar, como en `A AND (B OR C)`.

### 2.4 Mapas de Karnaugh

Ruta: **Carrera → Ingeniería de Sistemas e Informática → Mapas de Karnaugh**.

![Herramienta Mapas de Karnaugh con 3 variables y minterms 0,1,2,5,6,7: tabla de una fila y expresión simplificada A'B' + AC + BC'](./captura-05-mapas-de-karnaugh.png)

**Qué ves en la captura:**

- Un selector **N° variables (2-4):**, que por defecto está en 3.
- Un campo **Minterms** donde escribes los números separados por comas.
- El botón **Generar Mapa**.
- Una tabla de **una sola fila** con una columna por cada minterm, en orden (columna 1 = minterm 0, columna 2 = minterm 1, y así). Vale `1` si escribiste ese minterm y `0` si no.
- Debajo de la tabla, la línea **Expresión simplificada:**.

**Cómo leer la expresión:**

- `A` es la variable más significativa.
- El apóstrofo significa «no»: `A'` es «no A».
- La suma `+` separa los términos: `A'B' + AC` significa «(no A y no B) o (A y C)».
- Si la salida es `0`, la función siempre es falsa. Si es `1`, siempre es verdadera.
- Los minterms fuera del rango de las variables elegidas se ignoran sin avisar.

### 2.5 Tabla ASCII

Ruta: **Carrera → Ingeniería de Sistemas e Informática → Tabla ASCII**.

![Herramienta Tabla ASCII con el rango 65 a 70 listado en la tabla inferior](./captura-04-tabla-ascii.png)

**Qué ves en la captura:**

- Tres secciones y el botón **Limpiar todo** al final.
- **Carácter → ASCII:** escribe un solo carácter (también acepta el espacio) y presiona **Convertir**. Muestra Decimal, Hex, Octal y Binario.
- **Código ASCII → Carácter:** escribe un código de 0 a 127 y presiona **Convertir**. Muestra el carácter, Hex, Octal y Binario.
- **Listar rango ASCII:** escribe **Desde** y **Hasta** (de 0 a 127) y presiona **Listar**. Llena una tabla con las columnas Carácter, Decimal, Hexadecimal, Octal y Binario.
- En esta herramienta, Hex, Octal y Binario salen **con prefijo**: `0x`, `0o` y `0b`. Es distinto a Conversión de bases, donde salen sin prefijo.
- En la parte baja de la ventana aparece un texto que empieza con «Herramienta activa:». Es un aviso interno del programa y puedes ignorarlo.

## 3. Ejemplos completos de principio a fin

### Ejemplo 1 — Convertir 255 a todas las bases

**Datos:** decimal `255`.

1. Abre **Carrera → Ingeniería de Sistemas e Informática → Conversión de bases**.
2. Escribe `255` en el campo **Decimal**.
3. Presiona **Convertir**.

**Resultado exacto:**

| Campo | Valor |
|---|---|
| Binario | `11111111` |
| Octal | `377` |
| Hexadecimal | `FF` |

### Ejemplo 2 — El número -5 en complemento a 2 con 8 bits

**Datos:** decimal `-5`, con 8 bits.

1. Abre **Carrera → Ingeniería de Sistemas e Informática → Complemento a 2**.
2. En **Bits:** elige **8**. La etiqueta dice «Rango con 8 bits: -128 a 127».
3. En **Número decimal** escribe `-5`.
4. Presiona **Decimal → Complemento a 2**. El resultado es `11111011`.
5. Para comprobar, en **Número binario** escribe `11111011` y presiona **Complemento a 2 → Decimal**.

**Resultado exacto:**

| Dirección | Entrada | Resultado |
|---|---|---|
| Decimal → Complemento a 2 | `-5` | `11111011` |
| Complemento a 2 → Decimal | `11111011` | `-5` |

### Ejemplo 3 — Tabla de verdad de A AND (B OR C)

**Datos:** expresión `A AND (B OR C)`.

1. Abre **Carrera → Ingeniería de Sistemas e Informática → Tablas de verdad**.
2. Escribe `A AND (B OR C)` en el campo.
3. Presiona **Generar tabla**.

**Resultado exacto:**

| Fila | A | B | C | Resultado |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 1 | 0 |
| 3 | 0 | 1 | 0 | 0 |
| 4 | 0 | 1 | 1 | 0 |
| 5 | 1 | 0 | 0 | 0 |
| 6 | 1 | 0 | 1 | 1 |
| 7 | 1 | 1 | 0 | 1 |
| 8 | 1 | 1 | 1 | 1 |

El resultado vale 1 solo cuando A es 1 y, además, B o C es 1.

### Ejemplo 4 — Simplificar con un mapa de Karnaugh

**Datos:** 3 variables y minterms `0,1,2,5,6,7`.

1. Abre **Carrera → Ingeniería de Sistemas e Informática → Mapas de Karnaugh**.
2. Deja **N° variables** en 3.
3. En **Minterms** escribe `0,1,2,5,6,7`.
4. Presiona **Generar Mapa**.

**Resultado exacto:**

- Tabla (una fila, columnas 1 a 8): `1, 1, 1, 0, 0, 1, 1, 1`. Valen 0 solo los minterms 3 y 4.
- Expresión simplificada: `A'B' + AC + BC'`

### Ejemplo 5 — Ver el código ASCII de un carácter y de un rango

**Datos:** carácter `A`, código `97` y rango 65 a 70.

1. Abre **Carrera → Ingeniería de Sistemas e Informática → Tabla ASCII**.
2. En **Carácter → ASCII** escribe `A` y presiona **Convertir**.
3. En **Código ASCII → Carácter** escribe `97` y presiona su **Convertir**.
4. En **Listar rango ASCII** escribe `65` en **Desde** y `70` en **Hasta**, y presiona **Listar**.

**Resultado exacto:**

| Consulta | Resultado |
|---|---|
| Carácter `A` | Decimal: 65  Hex: 0x41  Octal: 0o101  Binario: 0b1000001 |
| Código `97` | Carácter: 'a'  Hex: 0x61  Octal: 0o141  Binario: 0b1100001 |

La tabla del rango 65 a 70 tiene 6 filas. Las primeras cinco son:

| Carácter | Decimal | Hexadecimal | Octal | Binario |
|---|---|---|---|---|
| A | 65 | 0x41 | 0o101 | 0b1000001 |
| B | 66 | 0x42 | 0o102 | 0b1000010 |
| C | 67 | 0x43 | 0o103 | 0b1000011 |
| D | 68 | 0x44 | 0o104 | 0b1000100 |
| E | 69 | 0x45 | 0o105 | 0b1000101 |

La sexta fila corresponde a `F` (código 70). La tabla de la ventana muestra cinco filas a la vez: baja con la rueda del mouse para ver la última.

## 4. Errores frecuentes y consejos prácticos

Los mensajes aparecen en rojo debajo de los botones de cada herramienta.

| Problema | Mensaje o síntoma | Qué hacer |
|---|---|---|
| Escribiste un dígito que no existe en esa base (por ejemplo `12` en Binario). | «Valor inválido para base 2: «12»» | Usa solo `0` y `1` en Binario, 0 a 7 en Octal. |
| Escribiste `0b101` o `0xFF` en Conversión de bases. | Aparece «Valor inválido para base N» | Quita el prefijo y escribe solo los dígitos: `101` o `FF`. |
| Un decimal no cabe en los bits elegidos (por ejemplo `200` con 8 bits). | «El número debe estar entre -128 y 127.» | Elige más bits en **Bits:** o usa un número dentro del rango que indica la etiqueta. |
| El binario no tiene la cantidad exacta de bits, o tiene otros dígitos. | «Debe ingresar exactamente 8 bits.» o «Solo se permiten 0 y 1.» (con 8 bits elegidos) | Completa con ceros a la izquierda hasta tener los bits elegidos, y usa solo `0` y `1`. |
| Presionaste **Generar tabla** sin escribir nada. | «Ingrese una expresión booleana.» | Escribe una expresión como `A AND (B OR C)`. |
| La expresión tiene más de 4 variables, o letras minúsculas. | Un aviso que pide simplificar a 4 variables o usar letras mayúsculas A-Z | Usa hasta 4 variables y escríbelas en mayúscula. |
| Presionaste **Generar Mapa** sin minterms. | «Ingresa minterms ej: 0,1,3» | Escribe los minterms separados por comas, como `0,1,3`. La tabla anterior se queda en pantalla. |
| En Listar rango pusiste **Desde** mayor que **Hasta**. | «inicio no puede ser mayor que fin» | Escribe el número menor en **Desde** y el mayor en **Hasta**. |
| Un código o rango está fuera de 0 a 127. | Aviso de código o rango fuera de rango | Usa solo números de 0 a 127. |
| Escribiste más de un carácter en **Carácter → ASCII**. | Aviso de que debe ser un solo carácter | Escribe un solo carácter. |

**Consejos:**

- En Complemento a 2, elige primero los **Bits** y después escribe los números: la etiqueta del rango te dice qué valores caben.
- En Tablas de verdad, usa el botón **Copiar tabla al portapapeles** para pasar la tabla a otro programa.
- En Karnaugh, recuerda que la tabla es una sola fila en orden de minterm, no la cuadrícula clásica de los libros.

## 5. Limitaciones actuales

El código de ChuspaCalc incluye herramientas de **subredes, paridad y color**, pero **no están registradas en la interfaz**, así que no se pueden abrir desde los menús. Por eso este capítulo documenta solo las 5 herramientas disponibles.

Evidencia: el comando `python -m chuspacalc listar --carrera sistemas` lista solo estas herramientas para Ingeniería de Sistemas e Informática:

![Terminal con el comando listar --carrera sistemas y las cinco herramientas disponibles: Complemento a 2, Conversión de bases, Mapas de Karnaugh, Tabla ASCII y Tablas de verdad](./captura-06-listar-sistemas.png)

**Qué ves en la captura:**

- El comando escrito en la terminal.
- Debajo, el título **Ingeniería de Sistemas e Informática** y una lista de cinco herramientas, cada una con una descripción corta: Complemento a 2, Conversión de bases, Mapas de Karnaugh, Tabla ASCII y Tablas de verdad.
- No aparece ninguna herramienta de subredes, paridad ni color.

## 6. Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 14 — Módulo de Matemáticas avanzadas](../14-modulo-matematicas-avanzadas/README.md)
- [Capítulo siguiente: 16 — Módulos de Física, Mecánica y Topografía](../16-modulos-fisica-mecanica-topografia/README.md)