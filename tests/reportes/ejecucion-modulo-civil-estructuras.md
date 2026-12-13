# Informe de ejecución: pruebas manuales del módulo civil (vigas, cargas y esfuerzo axial)

**Fecha:** 2026-12-09
**Plan ejecutado:** `tests/casos/funcionales/modulo-civil-estructuras.md`
**Rama probada:** `dev`
**Commit SHA probado:** `79a3eba33a5b0564d85e9bd8bc1ad724461724aa`
**Issue:** #2527

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 10 (MINGW64_NT-10.0-19045, Git Bash) |
| Python | 3.11.2 |
| PySide6 | 6.12.1 |
| Git | 2.55.0.windows.5 |
| pip | 22.3.1 |

Detalle completo en `tests/manuales/evidencias/modulo-civil-estructuras/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron los 22 casos `CALC-CIV1-01` a `CALC-CIV1-22`. Los 22 pasaron y no se encontraron fallos, por lo que no se abrió ningún bug.

- Casos 01 a 15 (válidos y de borde): los resultados coinciden con los valores analíticos del plan.
- Casos 16 a 22 (inválidos): cada comando termina con un `ErrorValidacion` con el mensaje esperado y código de salida 1, sin imprimir ningún resultado.

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-CIV1-01 | `{'Ra': 8.0, 'Rb': 4.0, 'unidad': 'kN'}` | Pasa | `CALC-CIV1-01.txt` | |
| CALC-CIV1-02 | `{'Ra': 10.0, 'Rb': 10.0, 'unidad': 'kN'}` | Pasa | `CALC-CIV1-02.txt` | |
| CALC-CIV1-03 | `(15.0, 15.0)` | Pasa | `CALC-CIV1-03.txt` | |
| CALC-CIV1-04 | `{'reaccion_izquierda': 12.0, 'reaccion_derecha': 8.0, 'resultante': 20.0, 'posicion_resultante': 4.0}` | Pasa | `CALC-CIV1-04.txt` | |
| CALC-CIV1-05 | `(6000.0, 6000.0)` | Pasa | `CALC-CIV1-05.txt` | |
| CALC-CIV1-06 | `{'momento_max': 18.0, 'posicion': 3.0, 'unidad': 'kN·m'}` | Pasa | `CALC-CIV1-06.txt` | |
| CALC-CIV1-07 | `{'momento_max': 40.0, 'posicion': 4.0, 'unidad': 'kN·m'}` | Pasa | `CALC-CIV1-07.txt` | |
| CALC-CIV1-08 | `{'deflexion_max': 0.4, 'posicion': 1.0}` | Pasa | `CALC-CIV1-08.txt` | |
| CALC-CIV1-09 | `{'deflexion_max': 0.5, 'posicion': 2.0}` | Pasa | `CALC-CIV1-09.txt` | |
| CALC-CIV1-10 | `25000000.0` | Pasa | `CALC-CIV1-10.txt` | |
| CALC-CIV1-11 | `-25000000.0` | Pasa | `CALC-CIV1-11.txt` | |
| CALC-CIV1-12 | `100000000.0` | Pasa | `CALC-CIV1-12.txt` | |
| CALC-CIV1-13 | `{'Ra': 12.0, 'Rb': 0.0, 'unidad': 'kN'}` | Pasa | `CALC-CIV1-13.txt` | |
| CALC-CIV1-14 | `{'Ra': 0.0, 'Rb': 12.0, 'unidad': 'kN'}` | Pasa | `CALC-CIV1-14.txt` | |
| CALC-CIV1-15 | `{'Ra': 5.0, 'Rb': 5.0, 'unidad': 'kN'}` | Pasa | `CALC-CIV1-15.txt` | |
| CALC-CIV1-16 | `ErrorValidacion: La longitud debe ser mayor que 0. Valor recibido: 0.0` (código 1) | Pasa | `CALC-CIV1-16.txt` | |
| CALC-CIV1-17 | `ErrorValidacion: La longitud debe ser mayor que cero.` (código 1) | Pasa | `CALC-CIV1-17.txt` | |
| CALC-CIV1-18 | `ErrorValidacion: El valor de 'area' debe ser mayor que cero (valor recibido: 0.0).` (código 1) | Pasa | `CALC-CIV1-18.txt` | |
| CALC-CIV1-19 | `ErrorValidacion: elasticidad debe ser positivo y finito.` (código 1) | Pasa | `CALC-CIV1-19.txt` | |
| CALC-CIV1-20 | `ErrorValidacion: La rigidez a flexión debe ser positiva (E e I deben ser mayores que cero)` (código 1) | Pasa | `CALC-CIV1-20.txt` | |
| CALC-CIV1-21 | `ErrorValidacion: La posición debe estar en el intervalo [0, 6.0]. Valor recibido: 7.0` (código 1) | Pasa | `CALC-CIV1-21.txt` | |
| CALC-CIV1-22 | `ErrorValidacion: El tipo de carga debe ser 'puntual_central' o 'distribuida'` (código 1) | Pasa | `CALC-CIV1-22.txt` | |

Todos los archivos de evidencia están en `tests/manuales/evidencias/modulo-civil-estructuras/`.

## Notas

- **Tolerancia:** todos los valores numéricos coinciden exactamente con los del plan, sin diferencias de redondeo.
- **Casos inválidos:** la última línea del traceback muestra la ruta completa de la clase (`chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: <mensaje>`). El plan pide que la línea termine en `ErrorValidacion: <mensaje>`, y así es.
- **Forma de ejecución:** en lugar de copiar cada comando a mano, un script en Git Bash ejecutó los 22 comandos `python -c` exactamente como aparecen en el plan y guardó la salida de cada uno, con su código de salida, en un archivo con el ID del caso. Se usó `PYTHONUTF8=1` para que `kN·m` se guarde bien en los archivos. El script no forma parte del repositorio.
- **Diferencias con las precondiciones del plan:** se usó Git Bash en lugar de PowerShell. El plan indica que los comandos funcionan en PowerShell; en Git Bash se ejecutaron sin cambios.
- **Versión del plan:** el plan indica que sus resultados se verificaron sobre el commit `8f6da89`; esta ejecución se hizo sobre `79a3eba`, más reciente, y los resultados son los mismos.
