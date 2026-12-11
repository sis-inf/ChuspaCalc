# Informe de ejecucion: API del servidor HTTP local

## 1. Datos del entorno

- **Sistema operativo:** Windows 11 Home, version 23H2, compilacion 22631.6199.
- **Python:** 3.12.10.
- **curl:** 8.13.0.
- **PowerShell:** 5.1.
- **Rama de trabajo:** `test/ejecucion-api-servidor-local-2452`.
- **Commit de `dev` probado:** `f367b971a159c13f32eb516b7944cde06d3ae6cf`.
- **Fecha de ejecucion:** 11/12/2026.

## 2. Resultados de las pruebas

| Caso | Resultado | Observacion |
|---|---|---|
| CALC-API-01 | APROBADO | El servidor escucha en 127.0.0.1:8000. La conexion mediante IP LAN fue rechazada. |
| CALC-API-02 | FALLIDO | La conversion de bases devuelve `resultado: null` en lugar del resultado esperado. |
| CALC-API-03 | FALLIDO | La operacion de ley de Ohm devuelve `resultado: null` en lugar de 3. |
| CALC-API-04 | APROBADO | El servidor acepta un objeto JSON vacio y responde HTTP 200. |
| CALC-API-05 | OBSERVACIÃ“N | Se acepta un arreglo JSON como parametros y responde HTTP 200. |
| CALC-API-06 | OBSERVACIÃ“N | Se acepta JSON aunque el Content-Type sea text/plain. |
| CALC-API-07 | OBSERVACIÃ“N | Se acepta la solicitud sin encabezado Content-Type. |
| CALC-API-08 | FALLIDO | Una herramienta inexistente devuelve HTTP 200 en lugar de HTTP 404. |
| CALC-API-09 | APROBADO | Las rutas incorrectas devuelven HTTP 404 y la ruta valida continua respondiendo. |
| CALC-API-10 | APROBADO | El JSON mal formado devuelve HTTP 400 y el servidor continua funcionando. |
| CALC-API-11 | APROBADO | El cuerpo vacio devuelve HTTP 400. |
| CALC-API-12 | APROBADO | Una solicitud GET devuelve HTTP 501. |
| CALC-API-13 | FALLIDO | Los datos con codificacion UTF-8 invalida provocan una excepcion UnicodeDecodeError y una respuesta vacia. |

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

Durante la ejecucion se identificaron los siguientes problemas:

1. Las herramientas de conversion de bases y ley de Ohm devuelven `resultado: null`.
2. Una herramienta inexistente es aceptada con HTTP 200.
3. Una solicitud con datos que no son UTF-8 provoca una excepcion UnicodeDecodeError en `servidor_local.py`.

**Estado de incidencias:** Pendiente de registrar las incidencias como issues independientes en GitHub, debido a que no se dispone de permisos para crearlas.

## 5. Conclusion

Se ejecutaron los 13 casos de prueba manual del servidor HTTP local. Se comprobo el funcionamiento de las rutas, los codigos de respuesta y la continuidad del servidor ante algunas solicitudes invalidas. Tambien se identificaron tres problemas que requieren revision y seguimiento mediante issues independientes.

La ejecucion se realizo sobre el commit de `dev` indicado en los datos del entorno.
