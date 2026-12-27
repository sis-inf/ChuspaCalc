# Ejecución: vista previa y exportación GUI (#2478)

Plan: `tests/casos/funcionales/gui-preview-y-exportacion.md`

| Elemento | Registro |
|---|---|
| Responsable | Luza25-A |
| Fecha | 2026-12-24 |
| Sistema operativo | Windows 11 (10.0.26300) |
| Python | 3.11.3 |
| PySide6 | 6.12.1 |
| Commit SHA probado | 61d48996d0282031379da0461171c1e761f86adc |
| Casos aprobados | 1 (CALC-PREV-11) |
| Casos fallidos | 0 |
| Casos bloqueados | 11 |

`DialogoPreviewExportacion` no está integrado en la aplicación (ver sección 2 del plan). Los casos 02 a 06 se observaron en el componente aislado, con un script auxiliar, y se mantienen como Bloqueado.

| ID | Resultado real | Estado | Evidencia | Bug |
|---|---|---|---|---|
| CALC-PREV-01 | No hay flujo de exportación en la GUI | Bloqueado | Revisión del código | - |
| CALC-PREV-02 | Componente: tabla legible con encabezados y dos registros | Bloqueado | [captura](../manuales/evidencias/gui-preview-y-exportacion/CALC-PREV-02.png) | - |
| CALC-PREV-03 | Componente: «Ver crudo» muestra el CSV original; no se registró el regreso a la vista preliminar | Bloqueado | [captura](../manuales/evidencias/gui-preview-y-exportacion/CALC-PREV-03.png) | - |
| CALC-PREV-04 | Componente: el portapapeles contiene la tabla visible; el diálogo siguió abierto | Bloqueado | [captura](../manuales/evidencias/gui-preview-y-exportacion/CALC-PREV-04.png), [texto](../manuales/evidencias/gui-preview-y-exportacion/CALC-PREV-04.txt) | - |
| CALC-PREV-05 | Componente: «Cancelar» cierra y devuelve `confirmado = False` | Bloqueado | [captura](../manuales/evidencias/gui-preview-y-exportacion/CALC-PREV-05.png) | - |
| CALC-PREV-06 | Componente: confirmar devuelve `confirmado = True`; no hay guardado | Bloqueado | Salida de consola | - |
| CALC-PREV-07 | No hay selección de formato en la GUI | Bloqueado | Revisión del código | - |
| CALC-PREV-08 | No hay opción de exportar en la GUI | Bloqueado | Revisión del código | - |
| CALC-PREV-09 | No hay flujo de guardado | Bloqueado | Revisión del código | - |
| CALC-PREV-10 | No hay flujo de guardado | Bloqueado | Revisión del código | - |
| CALC-PREV-11 | Diseño Vial muestra en rojo un error claro con distancia 0 y con el campo vacío; sin título aparte | Pasa | [distancia 0](../manuales/evidencias/gui-preview-y-exportacion/CALC-PREV-11a.png), [campo vacío](../manuales/evidencias/gui-preview-y-exportacion/CALC-PREV-11b.png) | - |
| CALC-PREV-12 | El CLI mostró la ayuda y terminó sin `Procesando...`; ninguna operación usa el indicador | Bloqueado | Salida de consola | - |

## Salidas de consola

```text
confirmado = True     (botón Confirmar exportación)
confirmado = False    (botón Cancelar)
usage: chuspacalc [-h] [--version] [--json]     (python -m chuspacalc)
```
