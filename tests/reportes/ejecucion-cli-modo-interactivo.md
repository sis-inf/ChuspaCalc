# Informe de ejecución de pruebas manuales: modo interactivo REPL

## 1. Información general

- Issue relacionado: #2568.
- Fecha de ejecución: 11/12/2026.
- Plan de pruebas: `tests/casos/funcionales/cli-modo-interactivo.md`.
- Autor del plan: KevinMoreira2324.
- Ejecutor: condoriamith11-cmd.
- Rama de trabajo: `test/ejecucion-cli-modo-interactivo`.
- Commit probado: `f367b971a159c13f32eb516b7944cde06d3ae6cf`.

## 2. Entorno de ejecución

| Componente | Versión |
|---|---|
| Sistema operativo | Linux Mint 22.3 |
| Python | 3.12.3 |
| PySide6 | 6.12.0 |
| ChuspaCalc | 0.1.0 |
| Entorno virtual | .venv |
| Terminal | Bash |

## 3. Preparación del entorno

Se actualizó la rama dev, se creó la rama de trabajo y se instaló el proyecto en modo editable mediante `python -m pip install -e .`.

Las pruebas se ejecutaron manualmente mediante `python -m chuspacalc interactivo`. Las salidas reales se registraron utilizando el comando `script`.

Se identificaron 21 herramientas correspondientes a cinco carreras. Figuras Compuestas corresponde a la opción 9 y Ley de Ohm a la opción 6.

## 4. Registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-REPL-01 | Menú mostrado correctamente. Salida con 0, sin traceback y código 0. | Pasa | CALC-REPL-01.txt | — |
| CALC-REPL-02 | Coinciden las 21 herramientas de las cinco carreras. Numeración continua y sin agrupaciones en el REPL. | Pasa | CALC-REPL-02.txt y CALC-REPL-02-listado.txt | — |
| CALC-REPL-03 | El cálculo devuelve 15 y vuelve al menú. Salida correcta. | Pasa | CALC-REPL-03.txt | — |
| CALC-REPL-04 | Informa que Ley de Ohm está disponible en la interfaz gráfica y vuelve al menú. | Pasa | CALC-REPL-04.txt | — |
| CALC-REPL-05 | Resultados 15, -20 y 3.1416 en la misma sesión. Se produjo un reintento adicional durante el ingreso de parámetros. | Pasa | CALC-REPL-05.txt | — |
| CALC-REPL-06 | Rechaza abc como JSON inválido, permite reintentar y devuelve 15. | Pasa | CALC-REPL-06.txt | — |
| CALC-REPL-07 | Rechaza la entrada vacía y los espacios. Solicita nuevamente el parámetro y devuelve 15. | Pasa | CALC-REPL-07.txt | — |
| CALC-REPL-08 | Rechaza las entradas vacía, abc y 1.5. También se probó una entrada adicional a.5. | Pasa | CALC-REPL-08.txt | — |
| CALC-REPL-09 | Rechaza las opciones 22 y -1. La sesión continúa correctamente. | Pasa | CALC-REPL-09.txt | — |
| CALC-REPL-10 | Los cuatro datos inválidos generan errores controlados. Los mensajes literales difieren del plan. | Falla (discrepancia con el plan) | CALC-REPL-10.txt | — |
| CALC-REPL-11 | Acepta el cero rodeado de espacios. Finaliza con Saliendo... y código 0. | Pasa | CALC-REPL-11.txt | — |
| CALC-REPL-12 | Ctrl+C en el menú muestra Operación cancelada por el usuario. Código 130 y sin traceback. | Pasa | CALC-REPL-12.txt | — |
| CALC-REPL-13 | Ctrl+C durante el ingreso del parámetro cancela la operación. Código 130, sin resultado ni traceback. | Pasa | CALC-REPL-13.txt | — |
| CALC-REPL-14 | Ctrl+D finaliza la sesión con Saliendo..., sin EOFError ni traceback. Código 0. | Pasa | CALC-REPL-14.txt | — |

## 5. Observaciones

### CALC-REPL-10

Los mensajes reales obtenidos fueron:

- J4: `❌ Figura 0: 'parametros' debe ser un mapeo no vacío.`
- J5: `❌ 'figuras' debe ser una lista de descriptores.`
- J6: `❌ 'figuras' debe ser una lista de descriptores.`
- J7: `❌ Figura 0: operación no válida 'x'. Use una de: sumar, restar.`

Los cuatro errores fueron controlados correctamente. El menú volvió a mostrarse después de cada error, sin resultados inválidos ni traceback.

Las diferencias respecto al plan se deben a las validaciones presentes en la versión probada. No se confirmó un defecto funcional. Se recomienda actualizar los mensajes esperados del plan en una tarea independiente.

### CALC-REPL-14

El fallo EOFError mencionado en el plan original no se reprodujo. El programa gestionó correctamente el fin de entrada, mostrando Saliendo... y finalizando con código 0.

## 6. Resumen de resultados

| Indicador | Cantidad |
|---|---:|
| Casos planificados | 14 |
| Casos ejecutados | 14 |
| Casos que pasan | 13 |
| Casos con discrepancia respecto al plan | 1 |
| Casos bloqueados | 0 |
| Bugs funcionales confirmados | 0 |

## 7. Evidencias

Las evidencias se encuentran en:

`tests/manuales/evidencias/cli-modo-interactivo/`

Se incluyen los registros reales de los 14 casos ejecutados y el listado de herramientas utilizado como referencia.

## 8. Conclusión

El modo interactivo REPL permite seleccionar herramientas, ejecutar cálculos, validar entradas incorrectas, recuperar la sesión después de errores y finalizar mediante las opciones de salida y cancelación.

Se identificó una discrepancia entre los mensajes esperados del caso CALC-REPL-10 y los mensajes de la implementación actual, sin confirmar un defecto funcional.

No se reprodujo el error EOFError indicado en el plan original.

No se modificó código funcional, el plan de pruebas ni CHANGELOG.md.