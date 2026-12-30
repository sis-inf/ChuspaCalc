# Capítulo 04 — Modo interactivo (REPL)

## 1. Propósito y qué aprenderás

El modo interactivo te guía paso a paso desde la terminal. En lugar de escribir un comando largo con todas sus opciones, ChuspaCalc te muestra un menú, tú eliges una herramienta y el programa te pide cada dato por separado. Al terminar un cálculo vuelve al menú, así puedes hacer varios seguidos sin reiniciar nada.

**Al terminar sabrás:**

- Iniciar el modo interactivo y leer su menú.
- Elegir una herramienta e ingresar sus datos.
- Corregir una entrada inválida sin salir del programa.
- Encadenar varios cálculos en una misma sesión.
- Salir de forma limpia.

**Requisitos previos:**

- Haber completado el [Capítulo 01](../01-instalacion-y-primer-inicio/README.md): ChuspaCalc instalado y entorno virtual activo.
- Conocer lo básico de la terminal, que se explica en el [Capítulo 03](../03-modo-cli-y-comandos/README.md).
- Tener una terminal abierta en la carpeta del proyecto.

> **Nota:** en Windows PowerShell, si ves letras raras en lugar de tildes, escribe `$env:PYTHONIOENCODING = "utf-8"` antes de iniciar. Vale solo para esa ventana.

> **Nota:** en Git Bash de Windows puede que no se vean las líneas que escribes. Usa PowerShell o la terminal integrada de VS Code.

## 2. Explicación paso a paso

### 2.1 Iniciar el modo interactivo

```text
python -m chuspacalc interactivo
```

Aparece el título **ChuspaCalc MODO INTERACTIVO**, una lista numerada de herramientas, la opción `0. Salir` y el mensaje `Selecciona una herramienta:`.

![Terminal con el menú inicial del modo interactivo: lista numerada de 21 herramientas, la opción 0 para salir y el mensaje Selecciona una herramienta](./captura-01-menu-inicial.png)

*Captura 1: el menú inicial del modo interactivo.*

**Qué ves en pantalla:**

- El comando que escribiste, `python -m chuspacalc interactivo`.
- El título `=== ChuspaCalc MODO INTERACTIVO ===`.
- Una lista de herramientas numerada desde `1`. Hoy hay 21, desde `1. Carga Crítica de Euler` hasta `21. Tablas de verdad`.
- La última línea, `0. Salir`.
- El cursor parpadeando después de `Selecciona una herramienta:`, esperando que escribas un número.

> **Nota:** el menú es **una sola lista** con las herramientas de todas las carreras. No hay submenús. Para ver las herramientas agrupadas por carrera usa `python -m chuspacalc listar` (Capítulo 03).

> **Advertencia:** los números del menú pueden cambiar cuando se agregan herramientas. Usa siempre el número que veas junto al nombre en tu pantalla.

### 2.2 Elegir una herramienta

Escribe el número de la herramienta y pulsa Enter. Hay dos casos:

- **Herramientas que calculan aquí.** Hoy es **Figuras Compuestas** (número `9`). El programa muestra el nombre de la herramienta y te pide sus datos.
- **Herramientas que solo están en la ventana gráfica.** Las demás, por ejemplo **Ley de Ohm** (número `6`), responden:

  ```text
  'Ley de Ohm' está disponible en la interfaz gráfica.
  ```

  No pide ningún dato y vuelve al menú. Para usarlas, abre la ventana gráfica (Capítulo 02) o usa el modo CLI (Capítulo 03).

### 2.3 Ingresar los datos uno por uno

Cada dato se pide en una línea que empieza con `Ingrese`. Figuras Compuestas pide un solo dato:

```text
Ingrese figuras (JSON):
```

La indicación `(JSON)` significa que debes escribir una lista de figuras con este formato, en una sola línea:

```text
[{"tipo":"rectangulo","parametros":{"base":5,"altura":3}}]
```

- Cada figura lleva su `tipo` (por ejemplo `rectangulo` o `circulo`) y sus `parametros`.
- Por omisión, cada figura se **suma**. Para restarla, añade `"operacion":"restar"`.
- Puedes pegar el texto con clic derecho o Ctrl+V.

### 2.4 Ver el resultado

Tras un dato válido aparece el bloque `=== RESULTADO ===` con el valor, y después el menú otra vez.

![Terminal con el cálculo de Figuras Compuestas: se escribe 9, luego la lista de figuras y aparece el resultado 15](./captura-02-calculo-exitoso.png)

*Captura 2: un cálculo exitoso con Figuras Compuestas.*

**Qué ves en pantalla:**

- El número `9` que escribiste junto a `Selecciona una herramienta:`.
- El encabezado `--- Figuras Compuestas ---`.
- El mensaje `Ingrese figuras (JSON):` con la lista de figuras que pegaste.
- El encabezado `=== RESULTADO ===` y debajo el valor `15`.

### 2.5 Corregir una entrada inválida sin salir

Si te equivocas, el programa no se cierra: te avisa con una línea que empieza con `❌` y vuelve a pedir el mismo dato.

| Qué escribiste | Qué responde el programa |
|---|---|
| En el menú, letras o un decimal (`abc`, `1.5`) o nada | `❌ Debes ingresar un número` y vuelve a mostrar el menú. |
| En el menú, un número que no existe (`999`, `-1`) | `❌ Opción inválida` y vuelve a mostrar el menú. |
| En un dato JSON, texto que no es JSON (`abc`) o nada | `❌ Debe ser JSON válido` y vuelve a pedir el mismo dato. |
| JSON válido pero con datos que la herramienta rechaza | Una línea con `❌` y la causa. Vuelve al menú. |

![Terminal donde se escribe abc como dato, aparece el mensaje Debe ser JSON válido, se vuelve a pedir el dato y se obtiene el resultado 15](./captura-03-entrada-invalida.png)

*Captura 3: recuperación ante una entrada inválida.*

**Qué ves en pantalla:**

- Tras elegir Figuras Compuestas, escribiste `abc` en `Ingrese figuras (JSON):`.
- Aparece la línea `❌ Debe ser JSON válido`.
- El programa vuelve a pedir `Ingrese figuras (JSON):`, sin regresar al menú.
- Con la lista de figuras correcta aparece `=== RESULTADO ===` y el valor `15`.

### 2.6 Encadenar cálculos

Al terminar un cálculo, el menú reaparece solo. Elige otra vez una herramienta y repite. No necesitas reiniciar el modo interactivo.

### 2.7 Salir limpiamente

En el menú escribe `0` y pulsa Enter. El programa imprime `Saliendo...` y termina.

También puedes cancelar con `Ctrl+C`. El programa muestra `Operación cancelada por el usuario.` y termina con código de salida `130` (Capítulo 03).

> **Advertencia:** no cierres la sesión con `Ctrl+D` ni con `Ctrl+Z` y Enter. Puede aparecer un error técnico en lugar de una salida limpia. Usa siempre `0`.

## 3. Ejemplos completos de principio a fin

### Ejemplo 1: el área de un rectángulo

**Datos:** un rectángulo de base `5` y altura `3`.

1. Inicia el modo interactivo:

   ```text
   python -m chuspacalc interactivo
   ```

2. En `Selecciona una herramienta:` escribe `9` y pulsa Enter.
3. En `Ingrese figuras (JSON):` escribe:

   ```text
   [{"tipo":"rectangulo","parametros":{"base":5,"altura":3}}]
   ```

4. Pulsa Enter.
5. Cuando vuelva el menú, escribe `0` para salir.

**Resultado exacto:**

```text
--- Figuras Compuestas ---

Ingrese figuras (JSON): [{"tipo":"rectangulo","parametros":{"base":5,"altura":3}}]

=== RESULTADO ===

15
```

El área es `15`. Es lo que muestra la Captura 2.

### Ejemplo 2: encadenar tres cálculos

**Datos:** un rectángulo de 5 × 3, un rectángulo de 10 × 2 que se **resta**, y un círculo de radio 1.

1. Inicia `python -m chuspacalc interactivo`.
2. Escribe `9`, y en el dato escribe:

   ```text
   [{"tipo":"rectangulo","parametros":{"base":5,"altura":3}}]
   ```

3. Cuando vuelva el menú, escribe `9` otra vez y en el dato escribe:

   ```text
   [{"tipo":"rectangulo","parametros":{"base":10,"altura":2},"operacion":"restar"}]
   ```

4. En el menú, escribe `9` una tercera vez y en el dato escribe:

   ```text
   [{"tipo":"circulo","parametros":{"radio":1}}]
   ```

5. Escribe `0` para salir.

**Resultados exactos, en este orden:**

```text
15
-20
3.1416
```

Cada cálculo termina con su bloque `=== RESULTADO ===` y el menú reaparece. El segundo resultado es negativo porque esa figura se resta. En el tercero, la herramienta usa π ≈ 3.1416.

### Ejemplo 3: corregir dos errores sin salir

**Datos:** primero un dato mal escrito y luego una operación que no existe.

1. Inicia `python -m chuspacalc interactivo`.
2. Escribe `9`.
3. En `Ingrese figuras (JSON):` escribe `abc`. Recibes:

   ```text
   ❌ Debe ser JSON válido
   ```

   El programa vuelve a pedir el dato.
4. Escribe una figura con una operación inexistente:

   ```text
   [{"tipo":"rectangulo","parametros":{"base":1,"altura":1},"operacion":"x"}]
   ```

   Recibes:

   ```text
   ❌ Figura 0: operación no válida 'x'. Use una de: sumar, restar.
   ```

   Esta vez el JSON era válido, pero la herramienta rechazó el dato. El programa vuelve al menú.
5. Escribe `9` y, en el dato, la lista correcta:

   ```text
   [{"tipo":"rectangulo","parametros":{"base":5,"altura":3}}]
   ```

   Aparece el resultado `15`.
6. Escribe `0` para salir.

**Cómo corregirlo:** cambia `"operacion":"x"` por `"sumar"` o `"restar"`, o quita esa clave para sumar.

## 4. Errores frecuentes y consejos prácticos

| Problema | Causa | Solución |
|---|---|---|
| `❌ Debes ingresar un número` | En el menú escribiste letras, un decimal o nada. | Escribe solo el número entero de la herramienta. |
| `❌ Opción inválida` | El número no está en el menú. | Escribe un número de la lista, o `0` para salir. |
| `'Ley de Ohm' está disponible en la interfaz gráfica.` | Esa herramienta no calcula desde el modo interactivo. | Usa la ventana gráfica (Capítulo 02) o el modo CLI (Capítulo 03). |
| `❌ Debe ser JSON válido` | El dato no tiene formato JSON, por ejemplo faltan comillas o llaves. | Usa comillas dobles, como en `{"tipo":"rectangulo",...}`. Puedes copiar el ejemplo. |
| `❌ Figura 0: operación no válida 'x'. Use una de: sumar, restar.` | La operación de la figura no existe. | Usa `sumar` o `restar`, o quita la clave `operacion`. |
| No se ven las líneas que escribes | Estás en Git Bash de Windows. | Usa PowerShell o la terminal de VS Code. |
| Aparecen letras raras en lugar de tildes | La terminal de Windows no usa UTF-8. | Escribe `$env:PYTHONIOENCODING = "utf-8"` y vuelve a iniciar. |
| Un error técnico al cerrar con `Ctrl+D` o `Ctrl+Z` | Esa forma de cerrar no está prevista. | Sal siempre escribiendo `0`. |
| `python` no se reconoce o falta `chuspacalc` | El entorno virtual no está activo. | Actívalo como se explica en el Capítulo 01. |

**Consejos:**

- Después de un `❌` no hace falta reiniciar: solo escribe el dato otra vez.
- Si pegas JSON largo, comprueba que esté en **una sola línea**.
- Si no recuerdas el número de una herramienta, mira el menú: se muestra cada vez que termina un cálculo.

## 5. Navegación del manual

- Índice del manual: [../README.md](../README.md)
- Capítulo anterior: [03 — Modo CLI y comandos](../03-modo-cli-y-comandos/README.md)
- Capítulo siguiente: [05 — Historial, comparación y estadísticas](../05-historial-comparacion-y-estadisticas/README.md)
