# Ejecución de pruebas de Física, Mecánica y Topografía

**18 casos pasaron, 1 falló y 0 quedaron bloqueados** de los 19 del [plan de pruebas](../casos/funcionales/modulo-fisica-mecanica-topografia.md) del [issue #2670](https://github.com/sis-inf/ChuspaCalc/issues/2670).

## Entorno y método

- Fecha de ejecución 2026-12-29. Linux Mint 22.3, Bash 5.2.21 y Git 2.43.0.
- Python 3.12.3 y PySide6 6.12.0 en el entorno virtual del proyecto.
- Base `dev` en [135fdb94e36e3f4f000d61d0096923723de8e9b1](https://github.com/sis-inf/ChuspaCalc/commit/135fdb94e36e3f4f000d61d0096923723de8e9b1), con el [plan integrado en el PR #2671](https://github.com/sis-inf/ChuspaCalc/pull/2671).

Se ejecutó cada comando Python del plan en un proceso independiente desde la raíz del clon. En Bash se usó `export PYTHONPATH="$PWD/src"` como equivalente de la configuración de PowerShell. Se compararon los valores sin redondear y, para las excepciones, el tipo y el mensaje final. El plan cubre funciones y registro de herramientas por consola, por lo que las evidencias son textuales.

## Resultados

| ID | Resultado real | Estado | Evidencia | Bug |
|---|---|---|---|---|
| CALC-FIS-01 | `0.0012000000000000001` | Pasa | [Consola 01](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-01) | — |
| CALC-FIS-02 | `125.0` | Pasa | [Consola 02](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-02) | — |
| CALC-FIS-03 | `0.0` | Pasa | [Consola 03](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-03) | — |
| CALC-FIS-04 | `-10.0` | Pasa | [Consola 04](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-04) | — |
| CALC-FIS-05 | `98.10000000000001` | Pasa | [Consola 05](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-05) | — |
| CALC-FIS-06 | `19620.0` | Pasa | [Consola 06](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-06) | — |
| CALC-FIS-07 | `0.0` | Pasa | [Consola 07](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-07) | — |
| CALC-FIS-08 | `20.0` | Pasa | [Consola 08](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-08) | — |
| CALC-FIS-09 | `30.0` | Pasa | [Consola 09](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-09) | — |
| CALC-FIS-10 | `5.0` | Pasa | [Consola 10](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-10) | — |
| CALC-FIS-11 | `ValueError: El tiempo debe ser positivo.` | Pasa | [Consola 11](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-11) | — |
| CALC-FIS-12 | `5.0` | Pasa | [Consola 12](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-12) | — |
| CALC-FIS-13 | `ErrorValidacion: El volumen debe ser positivo.` | Pasa | [Consola 13](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-13) | — |
| CALC-FIS-14 | `ErrorValidacion: El volumen debe ser positivo.` | Pasa | [Consola 14](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-14) | — |
| CALC-FIS-15 | `ErrorValidacion: La masa no puede ser negativa.` | Pasa | [Consola 15](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-15) | — |
| CALC-FIS-16 | `0.0` | Falla | [Consola 16](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-16) | [#2676](https://github.com/sis-inf/ChuspaCalc/issues/2676) |
| CALC-FIS-17 | `25` | Pasa | [Consola 17](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-17) | — |
| CALC-FIS-18 | `ValueError: El tiempo debe ser positivo.` | Pasa | [Consola 18](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-18) | — |
| CALC-FIS-19 | `[]` | Pasa | [Consola 19](../manuales/evidencias/modulo-fisica-mecanica-topografia/consola.md#calc-fis-19) | — |

## Reproducción de CALC-FIS-16

Con el entorno indicado, ejecutar desde la raíz del clon:

```console
$ python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(0, 2))"
0.0
```

Para una masa de 0 kg y un volumen de 2 m³, el plan exige `ErrorValidacion`. La función devuelve `0.0` y termina con código 0. Al cambiar solo la masa a −10 kg, CALC-FIS-15 sí produce la excepción esperada.
