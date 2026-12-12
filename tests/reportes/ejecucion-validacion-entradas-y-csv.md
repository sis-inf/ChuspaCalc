# Informe de Pruebas — Validación de entradas y seguridad CSV

**Fecha:** 11/12/2026
**Versión probada (commit):** `839592f522d6e9aae377f4fcbc704ef53467f25e`
**Rama:** `test/ejecucion-seguridad-csv-2453`
**Sistema operativo:** Windows 11 Home 23H2 (build 22631.6199)
**Python:** 3.12.10
**curl:** 8.13.0
**PowerShell:** 5.1
**Responsable QA:** Ejecución manual

---

## Resumen ejecutivo

Se ejecutaron diez casos manuales de validación de entradas, manejo de CSV, configuración YAML y seguridad del servidor local.

Resultados: seis aprobados, dos fallidos, uno bloqueado y uno pendiente de verificación adicional.

Los casos CALC-SEC-04 y CALC-SEC-10 identificaron comportamientos relacionados con la ausencia de restricciones de rutas. Su registro como incidencias queda pendiente de un colaborador del repositorio, de acuerdo con las restricciones establecidas para la creación de issues.

CALC-SEC-05 quedó bloqueado por la ausencia de un flujo integrado de exportación CSV. CALC-SEC-07 requiere una prueba de acceso desde otro equipo de la red.

## Métricas

| Métrica | Valor |
|---|---:|
| Casos diseñados | 10 |
| Casos ejecutados | 10 |
| Casos aprobados | 6 |
| Casos fallidos | 2 |
| Casos bloqueados | 1 |
| Casos pendientes de verificación | 1 |
| Hallazgos pendientes de registro | 2 |
| Bugs resueltos | 0 |
| Cobertura de código | No medida |

## Resultados por caso

| Caso | Descripción | Estado | Evidencia |
|---|---|---|---|
| CALC-SEC-01 | Solicitud POST válida | Aprobada | `CALC-SEC-01.txt` |
| CALC-SEC-02 | JSON malformado | Aprobada | `CALC-SEC-02.txt` |
| CALC-SEC-03 | Payload de 2.000.000 caracteres | Aprobada | `CALC-SEC-03.txt`, `CALC-SEC-03-respuesta.json` |
| CALC-SEC-04 | Validación de ruta de exportación JSON | Fallida | `CALC-SEC-04.txt` |
| CALC-SEC-05 | Celdas CSV con fórmulas | Bloqueada | `CALC-SEC-05-parser.txt`, `CALC-SEC-05-inspeccion.txt` |
| CALC-SEC-06 | Lectura de CSV válido | Aprobada | `CALC-SEC-06.txt` |
| CALC-SEC-07 | Acceso al servidor desde otro equipo de la red | Pendiente | `CALC-SEC-07.txt` |
| CALC-SEC-08 | Configuración YAML corrupta | Aprobada | `CALC-SEC-08.txt` |
| CALC-SEC-09 | YAML con raíz de tipo lista | Aprobada | `CALC-SEC-09.txt` |
| CALC-SEC-10 | Validación de rutas permitidas | Fallida | `CALC-SEC-10.txt` |

## Hallazgos pendientes de registro

### CALC-SEC-04 — Validación de ruta de exportación JSON

Se revisó `exportar_resultado()` en `src/chuspacalc/io/exportador_json.py`.

La función valida que la ruta sea texto y no esté vacía, pero no comprueba que el destino permanezca dentro de una carpeta autorizada.

La prueba controlada utilizó una ruta relativa con `..`. La función aceptó la ruta y creó el archivo temporal dentro de la carpeta de evidencias. El archivo y la carpeta temporal se eliminaron al finalizar.

La prueba confirma la aceptación de `..`, pero no demuestra por sí sola una escritura fuera del proyecto.

**Resultado:** Fallida. La implementación no contiene validación de contención de rutas.

**Registro de incidencia:** Pendiente de un colaborador del repositorio.

### CALC-SEC-10 — Aceptación de ruta absoluta externa

La prueba de ruta vacía fue aprobada mediante `ErrorValidacion`.

En la segunda prueba, el exportador aceptó una ruta absoluta ubicada fuera del proyecto y creó el archivo en un directorio temporal. El archivo temporal se eliminó al finalizar.

**Resultado:** Fallida. No se aplica una restricción de directorio permitido.

**Registro de incidencia:** Pendiente de un colaborador del repositorio.

## Casos bloqueados o pendientes

### CALC-SEC-05 — Flujo integrado de CSV

El parser devolvió las celdas con fórmulas como cadenas de texto. No se encontró un flujo integrado de exportación CSV que permitiera completar la comprobación de extremo a extremo.

**Resultado:** Bloqueada. Se requiere disponer de un flujo integrado de exportación CSV.

### CALC-SEC-07 — Acceso desde otro equipo de la red

La evidencia disponible documenta la interfaz de escucha del servidor, pero no demuestra el acceso desde otro equipo de la misma red.

No se dispone de un segundo equipo para completar esta comprobación.

**Resultado:** Pendiente de verificación. No se considera aprobada.

## Conclusión

Se obtuvieron seis casos aprobados y se identificaron dos casos fallidos relacionados con restricciones de rutas.

CALC-SEC-05 permanece bloqueada por la ausencia de un flujo integrado de exportación CSV. CALC-SEC-07 permanece pendiente por falta de un segundo equipo para la prueba de red.

Los hallazgos de CALC-SEC-04 y CALC-SEC-10 quedan documentados y pendientes de registro por un colaborador autorizado.

Los resultados reflejan las evidencias disponibles y no representan una certificación completa de seguridad.

## ¿Listo para el siguiente sprint?

**Pendiente de revisión.** Se requiere registrar los dos hallazgos, completar la prueba de red y desbloquear la prueba de exportación CSV.

No se realizaron modificaciones al código fuente durante esta ejecución.

