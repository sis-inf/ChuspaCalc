# Informe de ejecución: comandos CLI, flags y salida JSON

Plan ejecutado: `tests/casos/funcionales/cli-comandos-y-json.md`
Issue: #2436

## 1. Entorno

| Dato | Valor |
|---|---|
| Commit SHA probado | `7f30f0b3f60f14da64e58bb461ba240e8cca8365` (`upstream/dev`) |
| Sistema operativo | Microsoft Windows 10 Pro (NT 10.0.19045) |
| Python | 3.13.15 |
| PySide6 | 6.12.0 |
| Shell | PowerShell |
| Variables | `QT_QPA_PLATFORM=offscreen`, `PYTHONIOENCODING=utf-8` |

## 2. Adaptaciones por usar PowerShell

- El código de salida se leyó con `$LASTEXITCODE` en lugar de `echo $?`.
- CALC-CLI-20: en lugar de `< /dev/null` se usó `"" | python -m chuspacalc interactivo`. Esto envía una línea vacía antes del fin de entrada, por eso el menú se mostró dos veces.
- CALC-CLI-21 y 22: el script del plan se guardó en un archivo `.py` en vez de usar `<< 'EOF'`.
- Los bloques `NativeCommandError` que aparecen en los casos con salida por stderr (10, 11, 16, 17, 19, 20) los genera PowerShell al usar `2>&1`. No son fallos de la CLI.

## 3. Resumen

| Estado | Casos |
|---|---|
| Pasa | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 17, 18, 19, 23 |
| Falla | 13, 14, 15 (a y b), 16, 20 |
| Bloqueado | 21, 22 |

Total: 23 casos ejecutados.

Causa común de 13, 14, 15, 16, 21 y 22: el plan describe un comportamiento anterior de `dev`. La CLI ahora reconoce las herramientas, imprime su descripción, acepta parámetros por herramienta y ya no tiene `obtener_modulos_disponibles`. Solo el caso 20 revela un defecto real.

## 4. Resultados por caso

Los archivos de evidencia están en `tests/manuales/evidencias/cli-comandos-y-json/`.

| ID | Resultado real | Estado | Evidencia | Bug (#) |
|----|----------------|--------|-----------|---------|
| CALC-CLI-01 | Ayuda general con `usage`, descripción y subcomandos. Código 0. | Pasa | `CALC-CLI-01.txt` | |
| CALC-CLI-02 | Misma ayuda que `--help` (mismo tamaño de archivo). Código 0. | Pasa | `CALC-CLI-02.txt` | |
| CALC-CLI-03 | `chuspacalc 0.1.0`. Código 0. | Pasa | `CALC-CLI-03.txt` | |
| CALC-CLI-04 | `chuspacalc 0.1.0`. Código 0. | Pasa | `CALC-CLI-04.txt` | |
| CALC-CLI-05 | Cuatro líneas: ChuspaCalc 0.1.0, Python 3.13.15, PySide6 6.12.0, Plataforma Windows-10-10.0.19045-SP0. Coinciden con el entorno. Código 0. | Pasa | `CALC-CLI-05.txt` | |
| CALC-CLI-06 | Cinco carreras con sus herramientas. Código 0. | Pasa | `CALC-CLI-06.txt` | |
| CALC-CLI-07 | Solo Ingeniería Civil con sus 3 herramientas. Código 0. | Pasa | `CALC-CLI-07.txt` | |
| CALC-CLI-08 | Mismo resultado que CALC-CLI-07 (el filtro no distingue mayúsculas). Código 0. | Pasa | `CALC-CLI-08.txt` | |
| CALC-CLI-09 | Mensaje de carrera no encontrada y lista de carreras disponibles. Código 0 (ver observación 1). | Pasa | `CALC-CLI-09.txt` | |
| CALC-CLI-10 | `expected one argument`. Código 2. | Pasa | `CALC-CLI-10.txt` | |
| CALC-CLI-11 | `invalid choice: 'comando_inexistente'`. Código 2. | Pasa | `CALC-CLI-11.txt` | |
| CALC-CLI-12 | Ayuda general. Código 0. | Pasa | `CALC-CLI-12.txt` | |
| CALC-CLI-13 | Esperado: mensaje "en construcción". Real: `Ley de Ohm: Calcula voltaje, corriente o resistencia a partir de las otras dos magnitudes.` y `Usa --help para consultar las opciones de cálculo.` Código 0. | Falla | `CALC-CLI-13.txt` | #2564 |
| CALC-CLI-14 | Esperado: mensaje "en construcción" en texto plano. Real: JSON válido con `herramienta`, `parametros: {}` y `resultado: null`. Código 0. | Falla | `CALC-CLI-14.txt` | #2564 |
| CALC-CLI-15a | Esperado: mensaje "en construcción". Real: descripción de la herramienta (igual que CALC-CLI-13). Código 0. | Falla | `CALC-CLI-15a.txt` | #2564 |
| CALC-CLI-15b | Esperado: mensaje "en construcción". Real: JSON válido con `resultado: null`; la tilde sale escapada como `\u00f3`. Código 0. | Falla | `CALC-CLI-15b.txt` | #2564 |
| CALC-CLI-16 | Esperado: `unrecognized arguments: --voltaje 10`, código 2. Real: `Error en Ley de Ohm: Debe proporcionar exactamente dos parámetros`, código 1. | Falla | `CALC-CLI-16.txt` | #2564 |
| CALC-CLI-17 | `invalid choice: 'Herramienta Falsa'`. Código 2. | Pasa | `CALC-CLI-17.txt` | |
| CALC-CLI-18 | Salida de texto plano idéntica a CALC-CLI-05. Código 0. | Pasa | `CALC-CLI-18.txt` | |
| CALC-CLI-19 | `unrecognized arguments: --json`. Código 2. | Pasa | `CALC-CLI-19.txt` | |
| CALC-CLI-20 | Esperado: `ModuleNotFoundError: No module named 'chuspacalc.registry'`. Real: el menú arranca, pero al agotarse la entrada termina con `Traceback` y `EOFError: EOF when reading a line` en `cli_interactivo.py`, línea 24. Código 1. | Falla | `CALC-CLI-20.txt` | #2563 |
| CALC-CLI-21 | El script falla con `AttributeError: chuspacalc.cli does not have the attribute 'obtener_modulos_disponibles'`. Código 1. Caso no ejecutable en `dev`. Evidencia alternativa del serializador JSON: CALC-CLI-14 y 15b. | Bloqueado | `CALC-CLI-21.txt`, `CALC-CLI-21-script.py` | #2564 |
| CALC-CLI-22 | Mismo `AttributeError` que CALC-CLI-21. Código 1. | Bloqueado | `CALC-CLI-22.txt`, `CALC-CLI-22-script.py` | #2564 |
| CALC-CLI-23 | Mensaje de carrera `'123'` no encontrada y lista de carreras disponibles. Código 0. | Pasa | `CALC-CLI-23.txt` | |

## 5. Observaciones

1. **CALC-CLI-09 y 23:** una carrera inexistente devuelve código 0. El plan lo documenta como comportamiento actual. Un entorno estricto podría esperar un código distinto de 0.
2. **CALC-CLI-14 y 15b:** con `--json` el campo `resultado` es `null`. Se desconoce si es intencional (la herramienta se reconoce pero no calcula desde la CLI) o un defecto.
3. **CALC-CLI-15b:** el JSON escapa los caracteres no ASCII (`\u00f3`). Es JSON válido, pero poco legible para hispanohablantes.
4. **CALC-CLI-16:** el plan afirma que la CLI no acepta argumentos de herramientas. En `dev` ya los acepta y la herramienta valida la cantidad.

## 6. Bugs asociados

Cada bug se abrió como issue de tipo bug, sin `Closes`.

- CALC-CLI-20: #2563 (modo interactivo no maneja EOF).
- CALC-CLI-13 a 16, 21 y 22: #2564 (plan desactualizado respecto a `dev`).
