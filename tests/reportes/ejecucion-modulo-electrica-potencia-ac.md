# Informe de ejecución: pruebas manuales del módulo eléctrico (potencia AC, trifásica y transformadores)

**Fecha:** 2026-12-10
**Plan ejecutado:** `tests/casos/funcionales/modulo-electrica-potencia-ac.md`
**Rama probada:** `dev`
**Commit SHA probado:** `0c227fd3405de9d397d9a2301c9bf207987eb464`
**Issue:** #2531

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 11 Home 10.0.26300, 64 bits (Git Bash) |
| Python | 3.12.10 |
| PySide6 | 6.12.0 |
| Git | 2.55.0.windows.5 |
| pip | 26.3 |

Detalle completo en `tests/manuales/evidencias/modulo-electrica-potencia-ac/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron los 34 casos `CALC-EL2-01` a `CALC-EL2-34`.

- Casos de consola (01 a 29): los 29 coinciden con el plan.
- Casos de interfaz gráfica (30, 31, 32 y 34): 4 de 4 coinciden con el plan.
- Caso de CLI (33): no coincide con el plan.
- **Total: 33 Pasa, 1 Falla, 0 Bloqueado.**
- **Falla:** CALC-EL2-33.
- Bug abierto: #2585 (CALC-EL2-33).

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-EL2-01 | `1100.0` | Pasa | `CALC-EL2-01.txt` |  |
| CALC-EL2-02 | `1100.0` | Pasa | `CALC-EL2-02.txt` |  |
| CALC-EL2-03 | `1100.0` | Pasa | `CALC-EL2-03.txt` |  |
| CALC-EL2-04 | `{'potencia_activa': 5542.562584220407, 'potencia_reactiva': 4156.921938165305, 'potencia_aparente': 6928.203230275509}` | Pasa | `CALC-EL2-04.txt` |  |
| CALC-EL2-05 | `{'potencia_activa': 5542.562584220407, 'potencia_reactiva': 4156.921938165305, 'potencia_aparente': 6928.203230275509}` | Pasa | `CALC-EL2-05.txt` |  |
| CALC-EL2-06 | `0.00037899042441701765` | Pasa | `CALC-EL2-06.txt` |  |
| CALC-EL2-07 | `0.001` | Pasa | `CALC-EL2-07.txt` |  |
| CALC-EL2-08 | `0.05` | Pasa | `CALC-EL2-08.txt` |  |
| CALC-EL2-09 | `7.585446705942692` | Pasa | `CALC-EL2-09.txt` |  |
| CALC-EL2-10 | `{'tau': 0.05, 'energia_joules': 1.0, 'tiempo_estable': 0.25}` | Pasa | `CALC-EL2-10.txt` |  |
| CALC-EL2-11 | `{'relacion_transformacion': 2.0, 'corriente_primaria': 4.545454545454546, 'corriente_secundaria': 9.090909090909092, 'unidad_corriente': 'A'}` | Pasa | `CALC-EL2-11.txt` |  |
| CALC-EL2-12 | `26.525823848649225` | Pasa | `CALC-EL2-12.txt` |  |
| CALC-EL2-13 | `3600000.0` | Pasa | `CALC-EL2-13.txt` |  |
| CALC-EL2-14 | `{'potencia_activa': 6928.203230275509, 'potencia_reactiva': 0.0, 'potencia_aparente': 6928.203230275509}` | Pasa | `CALC-EL2-14.txt` |  |
| CALC-EL2-15 | `{'potencia_activa': 0.0, 'potencia_reactiva': 6928.203230275509, 'potencia_aparente': 6928.203230275509}` | Pasa | `CALC-EL2-15.txt` |  |
| CALC-EL2-16 | `0.0005591271325952288` | Pasa | `CALC-EL2-16.txt` |  |
| CALC-EL2-17 | `1591549.4309189534` | Pasa | `CALC-EL2-17.txt` |  |
| CALC-EL2-18 | `0.0` | Pasa | `CALC-EL2-18.txt` |  |
| CALC-EL2-19 | `{'relacion_transformacion': 1.0, 'corriente_primaria': 4.545454545454546, 'corriente_secundaria': 4.545454545454546, 'unidad_corriente': 'A'}` | Pasa | `CALC-EL2-19.txt` |  |
| CALC-EL2-20 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: factor_potencia debe estar entre 0 y 1 y ser finito` (código 1) | Pasa | `CALC-EL2-20.txt` |  |
| CALC-EL2-21 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: factor_potencia debe estar entre 0 y 1 y ser finito` (código 1) | Pasa | `CALC-EL2-21.txt` |  |
| CALC-EL2-22 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: fp_actual debe estar entre 0 y 1` (código 1) | Pasa | `CALC-EL2-22.txt` |  |
| CALC-EL2-23 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: fp_deseado debe estar entre 0 y 1` (código 1) | Pasa | `CALC-EL2-23.txt` |  |
| CALC-EL2-24 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: El factor de potencia deseado debe ser mayor al actual` (código 1) | Pasa | `CALC-EL2-24.txt` |  |
| CALC-EL2-25 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: La frecuencia debe ser positiva` (código 1) | Pasa | `CALC-EL2-25.txt` |  |
| CALC-EL2-26 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: La frecuencia y la capacitancia deben ser mayores que cero.` (código 1) | Pasa | `CALC-EL2-26.txt` |  |
| CALC-EL2-27 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: La resistencia debe ser mayor que 0` (código 1) | Pasa | `CALC-EL2-27.txt` |  |
| CALC-EL2-28 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: El valor de 'v_secundario' debe ser mayor que cero (valor recibido: 0.0).` (código 1) | Pasa | `CALC-EL2-28.txt` |  |
| CALC-EL2-29 | `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: conexion debe ser 'estrella' o 'triangulo'` (código 1) | Pasa | `CALC-EL2-29.txt` |  |
| CALC-EL2-30 | Muestra `5542.5626`, `4156.9219` y `6928.2032`; tras Limpiar los campos quedan vacíos y la conexión en Estrella (Y) | Pasa | `CALC-EL2-30-calculo.png`, `CALC-EL2-30-limpiar.png` |  |
| CALC-EL2-31 | Sin resultados. (a) `Error: El valor de 'factor_potencia' no puede ser mayor que 1.0 (valor recibido: 1.2).`; (b) `Error: El campo factor_potencia es obligatorio.` | Pasa | `CALC-EL2-31-a.png`, `CALC-EL2-31-b.png` |  |
| CALC-EL2-32 | El resultado es `1.341022` | Pasa | `CALC-EL2-32.png` |  |
| CALC-EL2-33 | Paso 1: lista Conversión de unidades eléctricas y Potencia Trifásica (código 0). Paso 2: imprime `Potencia Trifásica: Calcula la potencia activa, reactiva y aparente en sistemas trifásicos.` (código 0); no aparece el mensaje «en construcción» | Falla | `CALC-EL2-33.txt` | #2585 |
| CALC-EL2-34 | Sin resultado. (a) `Error: «abc» no es un número válido.`; (b) `Error: ingrese un valor numérico.` | Pasa | `CALC-EL2-34-a.png`, `CALC-EL2-34-b.png` |  |

Todos los archivos de evidencia están en `tests/manuales/evidencias/modulo-electrica-potencia-ac/`.

## Notas

- **Forma de ejecución (consola y CLI):** un script en Git Bash ejecutó los comandos del plan tal como aparecen y guardó la salida de cada uno, con su código de salida, en un archivo con el ID del caso. Se usó `PYTHONUTF8=1`. El script no forma parte del repositorio.
- **Forma de ejecución (interfaz gráfica):** los casos 30, 31, 32 y 34 se ejecutaron a mano en la ventana abierta con `python -m chuspacalc.app`, y cada resultado se documentó con capturas PNG con el ID del caso en el nombre.
- **Casos inválidos de consola (20 a 29):** la última línea del traceback muestra la ruta completa de la clase (`chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: <mensaje>`) y el código de salida es 1. El plan pide que la línea termine en `ErrorValidacion: <mensaje>`, y así es.
- **Tolerancia:** los valores decimales se compararon con tolerancia relativa de 1e-4, como indica el plan.
- **Diferencias con las precondiciones del plan:** se usó Git Bash en lugar de PowerShell; los comandos se ejecutaron sin cambios.
- **CALC-EL2-33 (Falla):** el paso 1 coincide con el plan. En el paso 2 `python -m chuspacalc "Potencia Trifásica"` imprime la descripción de la herramienta con código 0. El mensaje «aún está en construcción y no está disponible» no existe en `src/chuspacalc/cli.py` (la línea 183 imprime `nombre: descripción`). Reportado en #2585.
