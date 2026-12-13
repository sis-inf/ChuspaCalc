# Potencia Trifásica: mensajes de error y corrección de datos

## 1. Introducción

Este apartado describe cómo identificar y corregir los datos inválidos al utilizar la ventana de Potencia Trifásica de ChuspaCalc.

La ventana solicita los siguientes datos:

- Voltaje de línea (V).
- Corriente de línea (A).
- Factor de potencia.
- Tipo de conexión: Estrella (Y) o Triángulo (Δ).

## 2. Factor de potencia fuera de rango

*Datos de entrada:*
- Factor de potencia menor que 0 o mayor que 1.

*Mensaje de la aplicación:*
Pendiente de verificación ejecutando la aplicación en la rama dev.

*Cómo corregirlo:*
Ingresar un factor de potencia dentro del rango permitido de 0 a 1.

## 3. Campos vacíos

*Datos de entrada:*
- Voltaje de línea vacío.
- Corriente de línea vacía.
- Factor de potencia vacío.

*Mensaje de la aplicación:*
Pendiente de verificación ejecutando la aplicación en la rama dev.

*Cómo corregirlo:*
Completar todos los campos obligatorios antes de presionar el botón Calcular.

## 4. Valores negativos

*Datos de entrada:*
- Voltaje de línea negativo.
- Corriente de línea negativa.

*Mensaje de la aplicación:*
Pendiente de verificación ejecutando la aplicación en la rama dev.

*Cómo corregirlo:*
Ingresar valores positivos y válidos para el voltaje y la corriente.

## 5. Verificación de mensajes

Los mensajes exactos de cada caso deben comprobarse ejecutando la aplicación en la rama dev.

No se deben considerar definitivos los mensajes ni las validaciones hasta completar dicha comprobación.

| Caso | Estado de verificación |
|---|---|
| Factor de potencia fuera de rango | Pendiente |
| Campos vacíos | Pendiente |
| Valores negativos | Pendiente |

## 6. Recomendaciones

- Revisar que todos los campos obligatorios tengan información.
- Comprobar que el factor de potencia esté dentro del rango permitido.
- Evitar ingresar valores negativos.
- Corregir los datos antes de realizar el cálculo.
