# Informe de ejecución: checklist de pruebas manuales de CLI y API local

**Fecha:** 2026-12-03
**Checklist ejecutado:** `tests/manuales/checklists/checklist-cli-y-api.md`
**Rama probada:** `dev`
**Commit SHA probado:** `547d6f06c7f5d46e8359a1673ea6a4af53c72c5e`
**Issue:** #2468

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 10 (MINGW64_NT-10.0-19045, Git Bash) |
| Python | 3.11.2 |
| PySide6 | 6.12.0 |
| pip | 22.3.1 |
| Terminal | Git Bash |

Detalle completo en `tests/manuales/evidencias/checklist-cli-y-api/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron los 14 casos `CALC-CHK-CLI-01` a `CALC-CHK-CLI-14`. Pasaron 11 y fallaron 3, por dos causas distintas:

- Los casos 09 y 10 (REPL interactivo) fallan porque `cli_interactivo.py` importa `chuspacalc.registry`, módulo que no existe (el registry está en `chuspacalc.core.registry`). Bug: #2479.
- El caso 07 (`--json`) falla porque la CLI no llega a ejecutar la herramienta y responde "aún está en construcción" en lugar de JSON. Bug: #2480.

Los casos HTTP (11 a 14) se comportan según lo esperado.

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-CHK-CLI-01 | Ayuda general mostrada, código 0 | Pasa | `CALC-CHK-CLI-01.txt` | |
| CALC-CHK-CLI-02 | Ayuda de `Calculadora científica` mostrada, código 0 | Pasa | `CALC-CHK-CLI-02.txt` | |
| CALC-CHK-CLI-03 | Versión y datos del entorno mostrados, código 0 | Pasa | `CALC-CHK-CLI-03.txt` | |
| CALC-CHK-CLI-04 | Herramientas listadas por carrera, código 0 | Pasa | `CALC-CHK-CLI-04.txt` | |
| CALC-CHK-CLI-05 | Solo herramientas de `sistemas`, código 0 | Pasa | `CALC-CHK-CLI-05.txt` | |
| CALC-CHK-CLI-06 | Mensaje de carrera inexistente con carreras disponibles; código de retorno observado: 0 | Pasa | `CALC-CHK-CLI-06.txt` | |
| CALC-CHK-CLI-07 | Salida: "La herramienta 'Calculadora científica' aún está en construcción y no está disponible."; no es JSON; el parseo falló con `JSONDecodeError`; código 0 | Falla | `CALC-CHK-CLI-07.txt` | #2480 |
| CALC-CHK-CLI-08 | Subcomando inválido rechazado por argparse, código 2 | Pasa | `CALC-CHK-CLI-08.txt` | |
| CALC-CHK-CLI-09 | `ModuleNotFoundError: No module named 'chuspacalc.registry'`, código 1; el menú no llega a mostrarse | Falla | `CALC-CHK-CLI-09.txt` | #2479 |
| CALC-CHK-CLI-10 | Mismo `ModuleNotFoundError`, código 1; no se pudo probar la opción `999` | Falla | `CALC-CHK-CLI-10.txt` | #2479 |
| CALC-CHK-CLI-11 | `HTTP/1.0 200 OK` con JSON válido (`herramienta`, `parametros`, `resultado: null`) | Pasa | `CALC-CHK-CLI-11.txt` | |
| CALC-CHK-CLI-12 | `HTTP/1.0 400 Bad Request` | Pasa | `CALC-CHK-CLI-12.txt` | |
| CALC-CHK-CLI-13 | `HTTP/1.0 404 Not Found` | Pasa | `CALC-CHK-CLI-13.txt` | |
| CALC-CHK-CLI-14 | Sin servidor activo: curl falló con código 7 (no se pudo conectar) | Pasa | `CALC-CHK-CLI-14.txt` | |

Las evidencias están en `tests/manuales/evidencias/checklist-cli-y-api/`.

## Métricas

| Métrica | Valor |
|---|---|
| Casos diseñados | 14 |
| Casos ejecutados | 14 |
| Casos que pasan | 11 |
| Casos que fallan | 3 |
| Casos bloqueados | 0 |
| Bugs abiertos | 2 (#2479, #2480) |

## Bugs abiertos

| Issue | Descripción | Casos afectados |
|---|---|---|
| #2479 | El modo interactivo falla con `ModuleNotFoundError: chuspacalc.registry` | 09, 10 |
| #2480 | `--json` no produce JSON; las herramientas aparecen "en construcción" | 07 |

## Observaciones

- Los casos 09 y 10 quedan sin verificar a fondo (menú, `Saliendo...`, `❌ Opción inválida`) hasta que se corrija #2479.
- El caso 06 termina con código 0 al no encontrar la carrera; el checklist solo pedía registrar el código observado.
- La ejecución HTTP se hizo solo contra `localhost:8000`.

## Conclusión

La CLI directa y el servidor HTTP local cumplen lo esperado, salvo la salida `--json`. El modo interactivo no se puede usar en el commit probado. Se recomienda corregir ambos bugs y repetir los casos 07, 09 y 10.
