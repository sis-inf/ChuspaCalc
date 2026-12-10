# Ejecución del plan de pruebas de matemáticas

| Dato | Registro |
|---|---|
| Fecha de ejecución | 2026-12-08 |
| Issue | [#2533](https://github.com/sis-inf/ChuspaCalc/issues/2533) |
| Versión probada | `dev` en [`95c1bd74a625d9f33c058908fa5e2815a875e0d5`](https://github.com/sis-inf/ChuspaCalc/commit/95c1bd74a625d9f33c058908fa5e2815a875e0d5) |
| Plan ejecutado | [Matemáticas, cálculo y financiera](../casos/funcionales/modulo-matematicas-calculo-financiera.md) |

## Independencia

Ejecuté de forma independiente el plan de ValeriaRuthMitaVargas después de que se fusionó en `dev`. [PR de planificación #2534](https://github.com/sis-inf/ChuspaCalc/pull/2534)

## Entorno y método

| Elemento | Versión |
|---|---|
| Sistema operativo | Windows 11, compilación `10.0.26300` |
| ChuspaCalc | `0.1.0` |
| Python | `3.12.16` |
| PySide6, Qt y QtTest | `6.11.2`, plataforma Qt `windows` |
| Git para fijar el SHA | `2.55.0.windows.5` |

Ejecuté los 14 comandos `python -c` del plan con sus entradas originales y registré la salida estándar, la salida de error y el código de salida de cada proceso. Para los seis casos gráficos arranqué `chuspacalc.app` con la configuración predeterminada e introduje los datos mediante eventos de teclado y ratón de QtTest en la ventana de ChuspaCalc. Revisé que las nueve capturas mostraran los valores y mensajes observados. [Registro del entorno](../manuales/evidencias/modulo-matematicas-calculo-financiera/00-entorno.txt)

## Resultados por caso

| ID | Resultado real | Estado | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-MAT-01 | Interés simple `150.0`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-01-consola.txt) | — |
| CALC-MAT-02 | Valor futuro `1157.6250`, valor presente `1000.0000` e interés compuesto `157.6250`. Las tres operaciones quedaron sin mensaje de error. | Pasa | [Valor futuro](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-02-valor-futuro.png), [valor presente](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-02-valor-presente.png), [interés compuesto](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-02-interes-compuesto.png) | — |
| CALC-MAT-03 | Cuota de préstamo `888.49`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-03-consola.txt) | — |
| CALC-MAT-04 | Cuota de préstamo a tasa cero `100.0`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-04-consola.txt) | — |
| CALC-MAT-05 | `Error: «Valor presente (capital):» no puede ser negativo.` y `Error: Los períodos deben ser mayores que 0.` El resultado quedó vacío en ambos intentos. | Pasa | [Monto negativo](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-05-monto-negativo.png), [períodos en cero](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-05-periodos-cero.png) | — |
| CALC-MAT-06 | Suma `(4+2j)`, producto `(11-2j)` y módulo `5.0`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-06-consola.txt) | — |
| CALC-MAT-07 | `ErrorDivisionPorCero No es posible dividir entre cero.` | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-07-consola.txt) | — |
| CALC-MAT-08 | Solución del sistema 2×2 con `x1 = 2.0` y `x2 = 1.0`. | Pasa | [Captura](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-08-sistema-lineal.png) | — |
| CALC-MAT-09 | Solución del sistema 3×3 con `x1 = 2.0`, `x2 = 3.0` y `x3 = -1.0`. | Pasa | [Captura](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-09-sistema-lineal.png) | — |
| CALC-MAT-10 | `El sistema no tiene solución única (matriz singular).` La pantalla quedó sin solución. | Pasa | [Captura](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-10-sistema-lineal.png) | — |
| CALC-MAT-11 | `Error: El valor de 'A[1][1]' debe ser finito: nan`. La consola quedó sin salida al resolver. | Pasa | [Captura](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-11-sistema-lineal.png), [consola de la GUI](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-11-consola-gui.txt) | — |
| CALC-MAT-12 | Seno `0.5`, coseno `0.5` y tangente `1.0`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-12-consola.txt) | — |
| CALC-MAT-13 | `1.0` en radianes y `1.0` en grados. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-13-consola.txt) | — |
| CALC-MAT-14 | `ErrorValidacion Tangente indefinida para este ángulo` | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-14-consola.txt) | — |
| CALC-MAT-15 | `ErrorValidacion No se puede calcular la raíz cuadrada de un número negativo` y `ErrorValidacion Error de dominio o sintaxis: Argumento fuera del dominio de sqrt(-4).` | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-15-consola.txt) | — |
| CALC-MAT-16 | Raíz impar `-3.0` y `ErrorValidacion No existe raíz par real de un número negativo`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-16-consola.txt) | — |
| CALC-MAT-17 | Discriminantes `1`, `0` y `-4`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-17-consola.txt) | — |
| CALC-MAT-18 | `False`, `False`, `True`, `False`, `True` para `-7`, `1`, `2`, `9`, `97`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-18-consola.txt) | — |
| CALC-MAT-19 | Mínimos comunes múltiplos `36`, `12` y `0`. | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-19-consola.txt) | — |
| CALC-MAT-20 | `ErrorValidacion El argumento debe ser un número entero.` y `TypeError Los argumentos deben ser numeros enteros.` | Pasa | [Consola](../manuales/evidencias/modulo-matematicas-calculo-financiera/CALC-MAT-20-consola.txt) | — |

## Resumen

| Ejecutados | Pasaron | Fallaron | Bloqueados | Bugs confirmados |
|---|---|---|---|---|
| 20 de 20 | 20 | 0 | 0 | 0 |
