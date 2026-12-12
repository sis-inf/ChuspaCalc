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
| CALC-REG-07 | PASA | CALC-REG-07-cli.txt, CALC-REG-07-python.txt, CALC-REG-07-gui.png |
| CALC-REG-08 | PASA | CALC-REG-08.txt, CALC-REG-08-segunda.txt |
| CALC-REG-09 | PASA | CALC-REG-09.txt, CALC-REG-09-segunda.txt |
| CALC-REG-10 | PASA | CALC-REG-10.txt |
| CALC-REG-11 | PASA | CALC-REG-11-A.txt, CALC-REG-11-B.txt |
| CALC-REG-12 | PASA | CALC-REG-12.txt |
| CALC-REG-13 | PASA | CALC-REG-13-error-gui.png, CALC-REG-13-limpiar-gui.png |

## 3. Verificación de CALC-REG-07

### CALC-REG-07 — Ejecución de Ley de Ohm desde CLI

Se repitió la prueba utilizando los parámetros requeridos para realizar el cálculo:

```bash
python -m chuspacalc "Ley de Ohm" --voltaje 12 --resistencia 4
```

**Resultado obtenido:**

```text
{'voltaje': 12.0, 'unidad_v': 'V', 'corriente': 3.0, 'unidad_i': 'A', 'resistencia': 4.0, 'unidad_r': 'Ω'}
```

La ejecución fue correcta. Se obtuvo una corriente de 3 A, por lo que CALC-REG-07 se registra como aprobada.

La ejecución anterior no incluía los parámetros necesarios para realizar el cálculo, por lo que no se confirmó un error en la operación de Ley de Ohm.

Se deja constancia de esta verificación en relación con el issue #2609.

## 4. Resumen

- Casos ejecutados: 13.
- Casos aprobados: 13.
- Casos fallidos: 0.
- CALC-REG-07: aprobada tras repetir la ejecución con los parámetros requeridos.

Las evidencias de ejecución se encuentran en:

`tests/manuales/evidencias/regresion-core/`

