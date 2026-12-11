# Informe de ejecución de regresión manual: núcleo, GUI y CLI

## 1. Datos del entorno

- Fecha de ejecución: 11/12/2026
- Sistema operativo: Windows 11 (10.0.26300.10248)
- Terminal: Git Bash (MINGW64)
- Git: 2.54.0.windows.1
- Python: 3.14.3
- PySide6: 6.12.1
- Versión de ChuspaCalc: 0.1.0
- Commit SHA probado: `061813b8b2b1db3f76ba08878977c5e8617c83b3`

## 2. Resultados de la ejecución

| Caso | Resultado | Evidencia |
|---|---|---|
| CALC-REG-01 | PASA | CALC-REG-01.txt |
| CALC-REG-02 | PASA | CALC-REG-02-cli.txt, CALC-REG-02-gui.png |
| CALC-REG-03 | PASA | CALC-REG-03-cli.txt, CALC-REG-03-gui.png |
| CALC-REG-04 | PASA | CALC-REG-04.txt |
| CALC-REG-05 | PASA | CALC-REG-05.txt |
| CALC-REG-06 | PASA | CALC-REG-06.txt |
| CALC-REG-07 | FALLA | CALC-REG-07-cli.txt, CALC-REG-07-python.txt, CALC-REG-07-gui.png |
| CALC-REG-08 | PASA | CALC-REG-08.txt, CALC-REG-08-segunda.txt |
| CALC-REG-09 | PASA | CALC-REG-09.txt, CALC-REG-09-segunda.txt |
| CALC-REG-10 | PASA | CALC-REG-10.txt |
| CALC-REG-11 | PASA | CALC-REG-11-A.txt, CALC-REG-11-B.txt |
| CALC-REG-12 | PASA | CALC-REG-12.txt |
| CALC-REG-13 | PASA | CALC-REG-13-error-gui.png, CALC-REG-13-limpiar-gui.png |

## 3. Detalle del fallo confirmado

### CALC-REG-07 — Ejecución de Ley de Ohm desde CLI

La API de Python realizó correctamente el cálculo de Ley de Ohm. Sin embargo, al ejecutar la herramienta desde CLI, se mostró la descripción y las instrucciones de ayuda en lugar de realizar el cálculo.

El comportamiento incorrecto fue registrado en el siguiente issue:

- [#2609 — bug(cli): el comando de Ley de Ohm no ejecuta el cálculo](https://github.com/sis-inf/ChuspaCalc/issues/2609)

## 4. Resumen

- Casos ejecutados: 13.
- Casos aprobados: 12.
- Casos fallidos: 1.
- Fallo confirmado: CALC-REG-07.

Las evidencias de ejecución se encuentran en:

`tests/manuales/evidencias/regresion-core/`

