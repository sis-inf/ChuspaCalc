# Informe de ejecución: pruebas manuales transversales de validación de entradas y errores

**Fecha:** 2026-12-07
**Plan ejecutado:** `tests/casos/funcionales/validaciones-y-errores-transversales.md`
**Rama probada:** `dev`
**Commit SHA probado:** `da06567012a82f7f91d29b66debe6aea04968860`
**Issue:** #2484

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 10 (MINGW64_NT-10.0-19045, Git Bash) |
| Python | 3.11.2 |
| PySide6 | 6.12.0 |
| Herramienta de referencia | Divisor de tensión (Ingeniería Eléctrica) |

Detalle completo en `tests/manuales/evidencias/validaciones-y-errores-transversales/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron los 17 casos `CALC-VAL-01` a `CALC-VAL-17`. Pasaron 12 y fallaron 5, por tres causas distintas:

- Casos 02, 03 y 04: con campos vacíos, texto o símbolos, la GUI muestra el mensaje interno de Python (`could not convert string to float: ...`) en lugar de un mensaje comprensible. Bug: #2524.
- Caso 16: el modo interactivo no arranca (`ModuleNotFoundError: No module named 'chuspacalc.registry'`). Bug existente: #2479.
- Caso 17: el mismo error (resistencia en cero) se informa con redacciones distintas en la GUI y en la capa de cálculo. Bug: #2525.

La GUI y la capa de cálculo rechazan `nan`, `inf` y `-inf`, y ninguna de las pruebas hizo cerrar la aplicación.

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-VAL-01 | GUI: V_out = `5.00` sin diálogo de error. Consola: `{'v_entrada': 10.0, 'r1': 100.0, 'r2': 100.0, 'v_salida': 5.0, 'unidad': 'V'}` | Pasa | `CALC-VAL-01.txt`, `CALC-VAL-01-gui.png` | |
| CALC-VAL-02 | GUI con V_in vacío: diálogo "Error" con `could not convert string to float: ''`. La aplicación sigue abierta | Falla | `CALC-VAL-02-gui.png` | #2524 |
| CALC-VAL-03 | GUI con V_in = `abc`: diálogo con `could not convert string to float: 'abc'` | Falla | `CALC-VAL-03-gui.png` | #2524 |
| CALC-VAL-04 | GUI con R1 = `@#$`: diálogo con `could not convert string to float: '@#$'` | Falla | `CALC-VAL-04-gui.png` | #2524 |
| CALC-VAL-05 | GUI con V_in = `nan`: diálogo `El valor de 'V_in' debe ser finito: nan`; V_out sin resultado | Pasa | `CALC-VAL-05-gui.png` | |
| CALC-VAL-06 | GUI con `inf` (a) y `-inf` (b): diálogos `El valor de 'V_in' debe ser finito: inf` y `... finito: -inf` | Pasa | `CALC-VAL-06a-gui.png`, `CALC-VAL-06b-gui.png` | |
| CALC-VAL-07 | GUI: diálogo `Las resistencias deben ser positivas.`. Consola: traceback con `ErrorValidacion: r1 debe ser positivo` | Pasa | `CALC-VAL-07.txt`, `CALC-VAL-07-gui.png` | |
| CALC-VAL-08 | GUI: diálogo `Las resistencias deben ser positivas.`. Consola: `ErrorValidacion: r1 debe ser positivo`; no se calcula resultado | Pasa | `CALC-VAL-08.txt`, `CALC-VAL-08-gui.png` | |
| CALC-VAL-09 | (a) modo R2: `V_in debe ser mayor que V_out.`; (b) modo R1: `V_out debe ser mayor que cero.` | Pasa | `CALC-VAL-09a-gui.png`, `CALC-VAL-09b-gui.png` | |
| CALC-VAL-10 | GUI: diálogo `El resultado excede el rango numérico.` (no muestra `nan` ni `inf`). Consola: `{... 'v_salida': 5e+307, 'unidad': 'V'}` | Pasa | `CALC-VAL-10.txt`, `CALC-VAL-10-gui.png` | |
| CALC-VAL-11 | Tres ejecuciones terminan con `ErrorValidacion: El valor de 'v_entrada' debe ser finito: nan` (respectivamente `inf` y `-inf`), código de salida 1 | Pasa | `CALC-VAL-11.txt` | |
| CALC-VAL-12 | `ErrorValidacion: El valor de 'v_entrada' debe ser un número entero o decimal.`, código de salida 1 | Pasa | `CALC-VAL-12.txt` | |
| CALC-VAL-13 | `--version` imprime `chuspacalc 0.1.0`; `listar --carrera electrica` lista las herramientas de la carrera, entre ellas `Divisor de tensión`, sin traceback. Código 0 en ambos | Pasa | `CALC-VAL-13.txt` | |
| CALC-VAL-14 | `No se encontraron herramientas para la carrera 'zzz'.` seguido de `Carreras disponibles: civil, electrica, geometria, matematicas, sistemas`; sin traceback | Pasa | `CALC-VAL-14.txt` | |
| CALC-VAL-15 | `"Divisor de tensión"` imprime `La herramienta 'Divisor de tensión' aún está en construcción y no está disponible.` (código 0); con `--vin 10` termina con `chuspacalc: error: unrecognized arguments: --vin 10` (código 2). Sin traceback | Pasa | `CALC-VAL-15.txt` | |
| CALC-VAL-16 | `python -m chuspacalc interactivo` falla al arrancar con `ModuleNotFoundError: No module named 'chuspacalc.registry'`, código 1; no se muestra el menú | Falla | `CALC-VAL-16.txt` | #2479 |
| CALC-VAL-17 | Mismo error (R1 = 0): la GUI dice `Las resistencias deben ser positivas.` y la capa de cálculo `r1 debe ser positivo` (`ErrorValidacion`). Redacción y tipo de error distintos entre canales | Falla | `CALC-VAL-07.txt`, `CALC-VAL-07-gui.png` | #2525 |

Las evidencias están en `tests/manuales/evidencias/validaciones-y-errores-transversales/`.

## Métricas

| Métrica | Valor |
|---|---|
| Casos diseñados | 17 |
| Casos ejecutados | 17 |
| Casos que pasan | 12 |
| Casos que fallan | 5 |
| Casos bloqueados | 0 |
| Bugs enlazados | 3 (#2524, #2525, #2479) |

## Bugs enlazados

| Issue | Descripción | Casos afectados |
|---|---|---|
| #2524 | La GUI muestra mensajes técnicos de Python con campos vacíos o no numéricos | 02, 03, 04 |
| #2525 | El mismo error de resistencia en cero se informa con redacciones distintas en la GUI y en la capa de cálculo | 17 |
| #2479 | El modo interactivo falla con `ModuleNotFoundError: chuspacalc.registry` (bug existente) | 16 |

## Observaciones

- La "línea base" del plan estaba desactualizada en los casos 05, 06 y 10: en el commit probado la GUI ya rechaza `nan`, `inf` y `-inf` con un mensaje claro, y ante 1e308 informa `El resultado excede el rango numérico.` en lugar de mostrar `nan`.
- En el caso 10, con la misma entrada la capa de cálculo devuelve un resultado válido (`5e+307`) y la GUI informa error de rango; no incumple el plan, pero muestra una diferencia de comportamiento entre canales (relacionada con #2525).
- En las capturas de los casos 07 y 10, el valor `5.00` visible en V_out es un valor residual del caso 01, no un resultado de ese caso.
- El caso 15 pasa porque el plan acepta el aviso de herramienta "en construcción" como respuesta clara. La causa de fondo, por la que la CLI no ejecuta herramientas, está documentada en #2480.

## Conclusión

La capa de cálculo y la GUI rechazan correctamente las entradas adversas más peligrosas (`nan`, `inf`, divisores en cero, negativos y desbordamientos) sin cerrarse. Los defectos encontrados son de calidad del mensaje al usuario (#2524, #2525) y de arranque del modo interactivo (#2479). Se recomienda corregirlos y repetir los casos 02, 03, 04, 16 y 17.
