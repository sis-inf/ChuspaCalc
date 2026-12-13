# Informe de ejecución: módulo Ingeniería Eléctrica básica

Plan ejecutado: `tests/casos/funcionales/modulo-electrica-basica.md`
Issue: #2518

## Entorno

- Sistema operativo: Windows-10-10.0.19045-SP0
- Python: 3.13.15
- PySide6: 6.12.0
- Rama probada: `dev`
- Commit SHA probado: `0c227fd3405de9d397d9a2301c9bf207987eb464`
- Evidencias: `tests/manuales/evidencias/modulo-electrica-basica/`

## Resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|----|----------------|-------------------------------|-----------|---------|
| CALC-EL1-01 | Grupo "Ingeniería Eléctrica" con 4 herramientas: Conversión de unidades eléctricas, Divisor de tensión, Ley de Ohm, Potencia Trifásica | Pasa | CALC-EL1-01.txt | - |
| CALC-EL1-02 | `{'voltaje': 12, 'unidad_v': 'V', 'corriente': 3.0, 'unidad_i': 'A', 'resistencia': 4, 'unidad_r': 'Ω'}` | Pasa | CALC-EL1-02.txt | - |
| CALC-EL1-03 | `{'voltaje': 12, 'unidad_v': 'V', 'corriente': 3, 'unidad_i': 'A', 'resistencia': 4.0, 'unidad_r': 'Ω'}` | Pasa | CALC-EL1-03.txt | - |
| CALC-EL1-04 | `{'voltaje': 10, 'unidad_v': 'V', 'corriente': 2, 'unidad_i': 'A', 'resistencia': 5, 'unidad_r': 'Ω'}` | Pasa | CALC-EL1-04.txt | - |
| CALC-EL1-05 | Voltaje 12.0, Corriente 3.0, Resistencia 4.0, Potencia (W) 36.0 | Pasa | CALC-EL1-05.png | - |
| CALC-EL1-06 | V_out (V) muestra 8.00 | Pasa | CALC-EL1-06.png | - |
| CALC-EL1-07 | `600.0` | Pasa | CALC-EL1-07.txt | - |
| CALC-EL1-08 | `50.0` | Pasa | CALC-EL1-08.txt | - |
| CALC-EL1-09 | `50.0` y `5.0` | Pasa | CALC-EL1-09.txt | - |
| CALC-EL1-10 | `{'caida_v': 12.9, 'porcentaje': 5.8636, 'admisible': False, 'tension_v': 220.0}` | Pasa | CALC-EL1-10.txt | - |
| CALC-EL1-11 | `{'caida_v': 4.7, 'porcentaje': 2.1364, 'admisible': True, 'tension_v': 220.0}` | Pasa | CALC-EL1-11.txt | - |
| CALC-EL1-12 | `1e-09` | Pasa | CALC-EL1-12.txt | - |
| CALC-EL1-13 | `3e+300` | Pasa | CALC-EL1-13.txt | - |
| CALC-EL1-14 | Texto rojo "Error: el valor de R debe ser positivo."; Potencia queda en "—" | Pasa | CALC-EL1-14.png | - |
| CALC-EL1-15 | Texto rojo "El valor de 'R' no puede ser cero (división por cero)."; Potencia queda en "—" | Pasa | CALC-EL1-15.png | - |
| CALC-EL1-16 | `ErrorValidacion: La resistencia no puede ser cero` | Pasa | CALC-EL1-16.txt | - |
| CALC-EL1-17 | `ErrorValidacion: La corriente no puede ser cero` | Pasa | CALC-EL1-17.txt | - |
| CALC-EL1-18 | Sin error. `corriente: -3.0` en ambas líneas (resistencia -4 y voltaje -12) | Pasa | CALC-EL1-18.txt | - |
| CALC-EL1-19 | Ventana "Error" con `r1 debe ser positivo` (esperado: `Las resistencias deben ser positivas.`) | Falla | CALC-EL1-19.png | #2579 |
| CALC-EL1-20 | Ventana "Error" con `could not convert string to float: ''` | Pasa | CALC-EL1-20.png | - |
| CALC-EL1-21 | `[]` y `[5]`: `ErrorValidacion('Se requieren al menos 2 resistencias.')`; `[0, 5]` y `[-5, 5]`: `ErrorValidacion('Todas las resistencias deben ser mayores que 0 (resistencia 1).')` | Pasa | CALC-EL1-21.txt | - |
| CALC-EL1-22 | `[]`: `ErrorValidacion('La lista de resistencias no puede estar vacía.')`; `[0, 5]`: `ErrorValidacion('Las resistencias deben ser mayores que cero.')`; `(1, 2)`: `ErrorValidacion('Las resistencias deben proporcionarse en una lista.')` | Pasa | CALC-EL1-22.txt | - |
| CALC-EL1-23 | `ValueError: El parametro 'longitud' debe ser positivo. Se recibio: 0.` | Pasa | CALC-EL1-23.txt | - |
| CALC-EL1-24 | `ValueError: Material 'oro' no reconocido. Valores aceptados: 'cobre', 'aluminio'.` | Pasa | CALC-EL1-24.txt | - |
| CALC-EL1-25 | Texto rojo "Error: el valor de V debe ser positivo."; Potencia queda en "—" | Pasa | CALC-EL1-25.png | - |
| CALC-EL1-26 | `{'v_entrada': 12.0, 'r1': 1000.0, 'r2': 2000.0, 'v_salida': 8.0, 'unidad': 'V'}` | Pasa | CALC-EL1-26.txt | - |

## Resumen

- Casos ejecutados: 26 de 26.
- Pasan: 25. Fallan: 1 (CALC-EL1-19). Bloqueados: 0.
- Bugs abiertos: #2579 (enlazado sin usar Closes).

## Observaciones

- CALC-EL1-19: el fix 87bcfec (#2525, 2026-12-08) unificó la validación del divisor de tensión. El mensaje ahora sale de `divisor_tension.py` (línea 15) y muestra el nombre interno del parámetro. El texto del plan ya no existe en el código. El programa sí rechaza R1=0.
- CALC-EL1-18: `calcular_ohm` por Python acepta tensión y resistencia negativas, mientras que la ventana las rechaza (CALC-EL1-14 y CALC-EL1-25). Se anota como observación, tal como indica el plan.
- CALC-EL1-20: el mensaje de la ventana es el texto de Python sin traducir (`could not convert string to float: ''`). Se anota como observación.
- Los casos 16, 17, 23 y 24 terminan con una excepción, que es el resultado esperado. En los archivos de evidencia, el bloque `NativeCommandError` es el envoltorio de PowerShell al capturar stderr y no forma parte del programa.
- Los casos 21 y 22 son multilínea y se ejecutaron con un script temporal equivalente, sin cambiar datos ni lógica.
- Los casos 05, 06, 14, 15, 19, 20 y 25 son de la ventana y su evidencia son capturas de pantalla.
