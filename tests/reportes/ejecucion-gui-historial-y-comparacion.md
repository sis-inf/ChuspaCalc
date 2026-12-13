# Informe de ejecución: historial, comparación y estadísticas

Plan ejecutado: `tests/casos/funcionales/gui-historial-y-comparacion.md`
Issue: #2520

## Entorno

- Sistema operativo: Windows-10-10.0.19045-SP0
- Python: 3.13.15
- PySide6: 6.12.0
- Rama probada: `dev`
- Commit SHA probado: `7f30f0b3f60f14da64e58bb461ba240e8cca8365`
- Evidencias: `tests/manuales/evidencias/gui-historial-y-comparacion/`

## Resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|----|----------------|-------------------------------|-----------|---------|
| CALC-HIST-01 | `[] None` | Pasa | CALC-HIST-01.txt | - |
| CALC-HIST-02 | `2 Divisor de tension Ley de Ohm ['herramienta', 'parametros', 'resultado', 'timestamp']` | Pasa | CALC-HIST-02.txt | - |
| CALC-HIST-03 | `True prueba` | Pasa | CALC-HIST-03.txt | - |
| CALC-HIST-04 | `False` | Pasa | CALC-HIST-04.txt | - |
| CALC-HIST-05 | `[] None` | Pasa | CALC-HIST-05.txt | - |
| CALC-HIST-06 | `20 T24 T5` | Pasa | CALC-HIST-06.txt | - |
| CALC-HIST-07 | Ninguna coincidencia (0 líneas). Observación: el registro automático no existe en `dev` | Pasa | CALC-HIST-07.txt | - |
| CALC-HIST-08 | Paso 1: `1`. Paso 2: `[] None` | Pasa | CALC-HIST-08.txt | - |
| CALC-HIST-09 | `{'equivalente': False, 'resultado1': 3.0, 'resultado2': 3.5, 'diferencia': 0.5, 'tolerancia': 1e-06}` | Pasa | CALC-HIST-09.txt | - |
| CALC-HIST-10 | `{'equivalente': True, 'resultado1': 3.0, 'resultado2': 3.0, 'diferencia': 0.0, 'tolerancia': 1e-06}` | Pasa | CALC-HIST-10.txt | - |
| CALC-HIST-11 | `{'equivalente': True, 'resultado1': 1.0, 'resultado2': 1.0000005, 'diferencia': 5.00000000069889e-07, 'tolerancia': 1e-06}` | Pasa | CALC-HIST-11.txt | - |
| CALC-HIST-12 | `{'diferencias_numericas': {'corriente': {'valor_a': 3.0, 'valor_b': 3.5, 'diferencia_absoluta': 0.5, 'diferencia_porcentual': 16.666666666666664}}, 'coincidentes': ['u'], 'claves_disjuntas': {'solo_a': ['solo'], 'solo_b': ['otro']}}` | Pasa | CALC-HIST-12.txt | - |
| CALC-HIST-13 | `ValueError('La tolerancia no puede ser negativa.')`, `TypeError('Los resultados deben ser diccionarios.')`, `ValueError('La tolerancia debe ser un numero finito no negativo.')` | Pasa | CALC-HIST-13.txt | - |
| CALC-HIST-14 | `Comparación de historial <b>herramienta</b>: A` (aviso de fuentes de Qt: ruido del modo sin ventana) | Pasa | CALC-HIST-14.txt | - |
| CALC-HIST-15 | `No hay datos disponibles.` | Pasa | CALC-HIST-15.txt | - |
| CALC-HIST-16 | `{'herramientas': {}, 'carreras': {}} [] 0` (aviso de fuentes de Qt: ruido) | Pasa | CALC-HIST-16.txt | - |
| CALC-HIST-17 | `{'Ley de Ohm': {'exitosas': 1, 'fallidas': 1, 'especialidad': 'Sin especialidad'}, 'Divisor': {'exitosas': 1, 'fallidas': 0, 'especialidad': 'Sin especialidad'}} 2 Sin especialidad 2` (aviso de fuentes de Qt: ruido) | Pasa | CALC-HIST-17.txt | - |
| CALC-HIST-18 | `{'herramientas': {'Ley de Ohm': 2, 'Tabla ASCII': 1}, 'carreras': {'Electrica': 2}} [('Ley de Ohm', 2), ('Tabla ASCII', 1)]` (aviso de fuentes de Qt: ruido) | Pasa | CALC-HIST-18.txt | - |

## Resumen

- Casos ejecutados: 18 de 18.
- Pasan: 18. Fallan: 0. Bloqueados: 0.
- Bugs abiertos: ninguno.

## Observaciones

- Los casos 14 a 18 se ejecutaron en modo sin ventana (`QT_QPA_PLATFORM=offscreen`). El aviso `QFontDatabase: Cannot find font directory` es el ruido documentado en el plan y no es un fallo.
- Los casos se ejecutaron con Python en la terminal, como indica el plan. Los casos multilínea (CALC-HIST-02, 03, 05, 06, 13) se ejecutaron con el mismo código en formato equivalente (una línea o script), sin cambiar datos ni lógica.
- CALC-HIST-07: no hay llamadas a `.agregar_calculo` en `src/chuspacalc`, así que los cálculos no se registran solos en el historial en `dev`.
- CALC-HIST-08: el historial vive solo en memoria y no se conserva entre reinicios.
