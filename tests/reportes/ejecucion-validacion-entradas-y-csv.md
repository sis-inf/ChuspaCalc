# Informe de Pruebas — Validación de entradas y seguridad CSV

**Fecha:** 11/12/2026  
**Versión probada (commit):** `f367b971a159c13f32eb516b7944cde06d3ae6cf`  
**Rama:** `test/ejecucion-seguridad-csv-2453`  
**Sistema operativo:** Windows 11 Home 23H2 (build 22631.6199)  
**Python:** 3.12.10  
**curl:** 8.13.0  
**PowerShell:** 5.1  
**Responsable QA:** Ejecución manual

---

## Resumen ejecutivo

Se ejecutaron diez casos manuales de validación de entradas, manejo de CSV, configuración YAML y seguridad del servidor local.

Se obtuvieron siete casos aprobados, dos fallidos y uno parcial.

Se identificaron dos comportamientos que requieren revisión: la exportación de archivos fuera de la carpeta de trabajo mediante rutas relativas y la aceptación de una ruta absoluta externa en la validación de rutas. Estos hallazgos deben revisarse y registrarse como incidencias, comprobando previamente que no sean duplicados.

El caso de CSV con fórmulas quedó parcial porque no se encontró un flujo integrado de exportación CSV que permitiera completar la comprobación.

## Métricas

| Métrica | Valor |
|---|---:|
| Casos diseñados | 10 |
| Casos ejecutados | 10 |
| Casos pasados | 7 |
| Casos fallidos | 2 |
| Casos parciales | 1 |
| Hallazgos pendientes de revisión | 2 |
| Bugs resueltos | 0 |
| Cobertura de código | No medida |

## Resultados por caso

| Caso | Descripción | Estado | Evidencia |
|---|---|---|---|
| CALC-SEC-01 | Solicitud POST válida | Aprobada | `CALC-SEC-01.txt` |
| CALC-SEC-02 | JSON malformado | Aprobada | `CALC-SEC-02.txt` |
| CALC-SEC-03 | Payload de 2.000.000 caracteres | Aprobada | `CALC-SEC-03.txt`, `CALC-SEC-03-respuesta.json` |
| CALC-SEC-04 | Validación de ruta de exportación | Fallida | `CALC-SEC-04.txt` |
| CALC-SEC-05 | Celdas CSV con fórmulas | Parcial | `CALC-SEC-05-parser.txt`, `CALC-SEC-05-inspeccion.txt` |
| CALC-SEC-06 | Lectura de CSV válido | Aprobada | `CALC-SEC-06.txt` |
| CALC-SEC-07 | Interfaz de escucha del servidor | Aprobada | `CALC-SEC-07.txt` |
| CALC-SEC-08 | Configuración YAML corrupta | Aprobada | `CALC-SEC-08.txt` |
| CALC-SEC-09 | YAML con raíz de tipo lista | Aprobada | `CALC-SEC-09.txt` |
| CALC-SEC-10 | Validación de rutas permitidas | Fallida | `CALC-SEC-10.txt` |

## Hallazgos pendientes de revisión

### CALC-SEC-04 — Exportación fuera de la carpeta de trabajo

La función `exportar_a_archivo()` permitió escribir un archivo mediante una ruta relativa que escapaba de la carpeta de prueba.

La comprobación se realizó dentro de un directorio temporal, eliminado al finalizar.

**Resultado:** Fallida. Se requiere revisar la restricción de rutas de destino.

### CALC-SEC-10 — Aceptación de ruta absoluta externa

La validación rechazó una ruta vacía mediante `ErrorValidacion`, pero aceptó una ruta absoluta ubicada fuera del directorio permitido y creó el archivo en el entorno temporal.

**Resultado:** Fallida. Se requiere revisar la validación de límites de rutas.

### CALC-SEC-05 — Flujo integrado de CSV

El parser devolvió las celdas con fórmulas como cadenas de texto. Sin embargo, no se encontró un flujo integrado de exportación CSV para completar la prueba de extremo a extremo.

**Resultado:** Parcial. No se confirma la seguridad del flujo de exportación.

## Conclusión

Las pruebas confirmaron el funcionamiento esperado de las solicitudes válidas, el rechazo de JSON malformado, la respuesta ante un payload grande, la lectura de CSV válido, la escucha local del servidor y el manejo de los casos YAML evaluados.

Se encontraron dos comportamientos relacionados con restricciones de rutas que requieren revisión. La prueba de CSV con fórmulas quedó limitada por la ausencia de un flujo integrado de exportación identificado durante la inspección.

Los resultados documentan el estado observado durante esta ejecución y no representan una certificación completa de seguridad.

## ¿Listo para el siguiente sprint?

**Pendiente de revisión.** Se recomienda registrar y revisar los dos hallazgos de rutas, además de completar la validación de CSV cuando exista un flujo integrado de exportación.

No se realizaron modificaciones al código fuente durante esta ejecución.
