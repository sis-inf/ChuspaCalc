# Informe de ejecución: API del servidor HTTP local

## 1. Datos del entorno

- **Sistema operativo:** Windows 11 Home, versión 23H2, compilación 22631.6199.
- **Python:** 3.12.10.
- **curl:** 8.13.0.
- **PowerShell:** 5.1.
- **Rama de trabajo:** `test/ejecucion-api-servidor-local-2452`.
- **Commit de `dev` probado:** `f367b971a159c13f32eb516b7944cde06d3ae6cf`.
- **Fecha de ejecución:** 11/12/2026.

## 2. Resultados de las pruebas

| Caso | Resultado | Observación |
|---|---|---|
| CALC-API-01 | APROBADO | El servidor escucha en 127.0.0.1:8000. La conexión mediante IP LAN fue rechazada. |
| CALC-API-02 | FALLIDO | La conversión de bases devuelve `resultado: null`, conforme al comportamiento actual documentado en el plan. Se registra como defecto porque la herramienta no realiza el cálculo. |
| CALC-API-03 | FALLIDO | La operación de ley de Ohm devuelve `resultado: null`. Se observa el mismo defecto que en CALC-API-02. |
| CALC-API-04 | APROBADO | El servidor acepta un objeto JSON vacío y responde HTTP 200. |
| CALC-API-05 | OBSERVACIÓN | Se acepta un arreglo JSON como parámetros y responde HTTP 200. |
| CALC-API-06 | OBSERVACIÓN | Se acepta JSON aunque el Content-Type sea text/plain. |
| CALC-API-07 | OBSERVACIÓN | Se acepta la solicitud sin encabezado Content-Type. |
| CALC-API-08 | FALLIDO | Una herramienta inexistente devuelve HTTP 200 en lugar de HTTP 404. |
| CALC-API-09 | APROBADO | Las rutas incorrectas devuelven HTTP 404 y la ruta válida continúa respondiendo. |
| CALC-API-10 | APROBADO | El JSON mal formado devuelve HTTP 400 y el servidor continúa funcionando. |
| CALC-API-11 | APROBADO | El cuerpo vacío devuelve HTTP 400. |
| CALC-API-12 | APROBADO | Una solicitud GET devuelve HTTP 501. |
| CALC-API-13 | FALLIDO | Los datos con codificación UTF-8 inválida provocan una excepción UnicodeDecodeError y una respuesta vacía. |

**Resumen de resultados:**
- Aprobados: 6.
- Fallidos: 4.
- Observaciones: 3.
- Total ejecutado: 13 casos.

## 3. Evidencias

Las evidencias se encuentran en:

`tests/manuales/evidencias/api-servidor-local/`

Archivos registrados:

- CALC-API-01-consola.png
- CALC-API-01-lan.txt
- CALC-API-01-netstat.txt
- CALC-API-02.txt
- CALC-API-03.txt
- CALC-API-04.txt
- CALC-API-05.txt
- CALC-API-06.txt
- CALC-API-07.txt
- CALC-API-08.txt
- CALC-API-09-calcular.txt
- CALC-API-09-otra-ruta.txt
- CALC-API-09-v1.txt
- CALC-API-10.txt
- CALC-API-10-v1.txt
- CALC-API-11.txt
- CALC-API-12.txt
- CALC-API-13.txt
- CALC-API-13-consola.txt
- CALC-API-13-v1.txt

## 4. Incidencias detectadas

Durante la ejecución se identificaron cuatro casos fallidos:

1. **CALC-API-02:** la conversión de bases devuelve `resultado: null`.
2. **CALC-API-03:** la operación de ley de Ohm devuelve `resultado: null`. Presenta el mismo comportamiento que CALC-API-02.
3. **CALC-API-08:** una herramienta inexistente bajo `/calcular/` es aceptada con HTTP 200.
4. **CALC-API-13:** una solicitud con datos que no son UTF-8 provoca una excepción UnicodeDecodeError en `servidor_local.py` y una respuesta vacía.

**Estado de incidencias:** pendientes de registro y enlace con issues independientes de GitHub. No se dispone de permisos para crear dichas incidencias; se requiere coordinación con un mantenedor.

## 5. Conclusión

Se ejecutaron los 13 casos de prueba manual del servidor HTTP local: 6 aprobados, 4 fallidos y 3 con observaciones.

Se comprobó el funcionamiento de las rutas, los códigos de respuesta y el comportamiento del servidor ante solicitudes válidas e inválidas. También se identificaron cuatro casos fallidos que requieren seguimiento mediante incidencias en GitHub.

La ejecución se realizó sobre el commit de `dev` indicado en los datos del entorno. Este SHA corresponde a la versión probada durante la ejecución manual.
