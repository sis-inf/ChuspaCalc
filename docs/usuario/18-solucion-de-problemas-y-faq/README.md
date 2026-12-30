# Capítulo 18 — Solución de problemas y preguntas frecuentes

## Propósito y qué aprenderás en este capítulo

Este capítulo es una referencia rápida para entender los mensajes de error de ChuspaCalc, resolver dudas comunes y reportar problemas.

**Requisitos previos:** tener ChuspaCalc instalado, el entorno virtual activado y una terminal abierta en la carpeta del proyecto.

## Explicación detallada paso a paso

### Cómo leer un error

1. Lee el mensaje completo. Puede aparecer en una ventana emergente, en texto rojo dentro de la herramienta o en la terminal.
2. Revisa el campo o comando que menciona.
3. Corrige el dato y vuelve a intentarlo.

### Mensajes de error

| Situación | Dónde probarlo | Mensaje | Qué hacer |
|---|---|---|---|
| Texto en lugar de número | Ley de Ohm | `Error: «abc» no es un número válido.` | Escribe solo el número |
| Texto en lugar de número | Divisor de tensión | Ventana «Error»: `could not convert string to float: 'abc'` | Significa que el texto no se pudo leer como número |
| División por cero | Ley de Ohm, calculando la corriente con R = 0 | `El valor de 'R' no puede ser cero (división por cero).` | Usa una resistencia distinta de cero |
| Valor negativo | Ley de Ohm | `Error: el valor de V debe ser positivo.` (cambia según el campo) | Escribe un valor que no sea negativo |
| Resistencia cero o negativa | Divisor de tensión | Ventana «Error»: `Las resistencias deben ser positivas.` | Usa resistencias mayores que cero |
| PySide6 no instalado | Terminal | La última línea es `ModuleNotFoundError: No module named 'PySide6'` | Activa el entorno virtual y ejecuta `pip install -e .` |

### Preguntas frecuentes

**¿Con cuántos decimales se muestran los resultados?**
Depende de la herramienta. Ley de Ohm redondea a un máximo de 4 decimales y Divisor de tensión muestra 2.

**¿Qué unidades debo usar?**
Las que indica cada campo. Por ejemplo: voltios (V), amperios (A) y ohmios (Ω). Escribe solo el número, sin la unidad.

**¿Puedo usar coma decimal?**
En Ley de Ohm y Divisor de tensión usa punto: `2.5`, no `2,5`.

**¿Dónde veo el historial de cálculos?**
En la versión actual, la ventana principal no ofrece una opción para consultar el historial. Anota o copia los resultados que quieras conservar.

**¿Por qué «Calculadora científica» aparece vacía?**
En la versión actual esa herramienta todavía no tiene campos ni botones en la ventana.

### Cómo reportar un problema

1. Ejecuta `python -m chuspacalc version` y copia la información que muestra.
2. Busca en los [issues del proyecto](https://github.com/sis-inf/ChuspaCalc/issues) si ya fue reportado.
3. Si no existe, crea un issue con la plantilla **Reporte de error**.
4. Completa la descripción, los pasos para reproducirlo, el comportamiento esperado y el actual, el entorno y la evidencia (capturas o mensajes).

## Ejemplos completos

### Ejemplo 1: error en la ventana y su corrección

1. Ejecuta `python -m chuspacalc.app`.
2. Abre **Carrera → Ingeniería Eléctrica → Divisor de tensión**.
3. Deja el modo **Calcular V_out conociendo V_in, R1 y R2**.
4. Escribe V_in = `12`, R1 = `0` y R2 = `2000`.
5. Pulsa **Calcular**. Aparece la ventana «Error» con el mensaje `Las resistencias deben ser positivas.`
6. Cierra la ventana, cambia R1 a `1000` y pulsa **Calcular**.

**Resultado:** V_out = `8.00`.

![Ventana de advertencia del Divisor de tensión que indica que las resistencias deben ser positivas](./captura-01-error-divisor.png)

En la captura se ve la herramienta con R1 en `0` y, delante, la ventana «Error». El icono de advertencia y el texto indican que hay que corregir las resistencias. Los datos escritos se pueden editar después de cerrar la ventana.

### Ejemplo 2: carrera inexistente en la terminal

1. Ejecuta:

   ```bash
   python -m chuspacalc listar --carrera medicina
   ```

2. Se muestra:

   ```text
   No se encontraron herramientas para la carrera 'medicina'.
   Carreras disponibles: civil, electrica, geometria, matematicas, sistemas
   ```

3. Repite el comando con una carrera de la lista:

   ```bash
   python -m chuspacalc listar --carrera electrica
   ```

**Resultado:** aparece el título «Ingeniería Eléctrica» y sus herramientas: Conversión de unidades eléctricas, Divisor de tensión, Ley de Ohm y Potencia Trifásica.

![Terminal con el aviso de carrera no encontrada y la lista de carreras disponibles](./captura-02-error-cli.png)

En la captura se ve el comando escrito, la línea que informa que `medicina` no existe y la línea con los nombres de carrera que sí se pueden usar.

### Ejemplo 3: división por cero en Ley de Ohm

1. Abre **Carrera → Ingeniería Eléctrica → Ley de Ohm**.
2. Escribe Voltaje = `12` y Resistencia = `0`; deja vacía la Corriente.
3. Pulsa **Calcular**. Aparece en rojo: `El valor de 'R' no puede ser cero (división por cero).`
4. Cambia la Resistencia a `4` y pulsa **Calcular**.

**Resultado:** Voltaje `12.0`, Corriente `3.0`, Resistencia `4.0`, Potencia `36.0`.

## Errores frecuentes y consejos prácticos

| Problema | Solución |
|---|---|
| `invalid choice` al escribir `python -m chuspacalc calculadora` | Ese no es un comando válido. Usa `python -m chuspacalc --help` para ver las opciones |
| Ley de Ohm muestra `Ingresa exactamente dos valores.` | Completa dos campos y deja vacío el que quieres calcular |
| Ley de Ohm muestra `Deja vacío el campo que deseas calcular.` | Pulsa **Limpiar** o borra uno de los tres campos |
| `ModuleNotFoundError` al iniciar | Activa el entorno virtual e instala el proyecto con `pip install -e .` |

## Navegación del manual

- [Índice](../README.md)
- [Capítulo anterior: módulos de química, estadística e IO](../17-modulos-quimica-estadistica-io/README.md)
- [Siguiente: volver al índice](../README.md)
