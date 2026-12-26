# Informe de ejecución: servidor HTTP local

Plan ejecutado: `tests/casos/funcionales/api-servidor-local.md`
Issue: #2452

## 1. Entorno

| Dato | Valor |
|---|---|
| Fecha de ejecución | 2026-12-25 |
| Commit SHA probado | `450d884c00f841229d96f33278ee6d9baca4c615` (`upstream/dev`) |
| Sistema operativo | Linux Mint 22.3 (kernel 7.0.0-56-generic) |
| Python | 3.12.3 |
| curl | 8.5.0 |
| Shell | Bash |

## 2. Notas de ejecución

- Se usaron los comandos `curl` del plan con la opción `-sS` añadida, que oculta la barra de progreso y conserva los mensajes de error.
- El servidor se arrancó con `PYTHONUNBUFFERED=1` para guardar su consola en un archivo.
- El servidor se arrancó una sola vez y siguió activo durante los 13 casos.
- En las evidencias, la IP de red local aparece como `<IP-LAN>` y la ruta del repositorio como `<repo>`.

## 3. Resumen

| Estado | Cantidad | Casos |
|---|---|---|
| Pasa | 9 | 01, 04, 05, 06, 07, 09, 10, 11, 12 |
| Falla | 4 | 02, 03, 08, 13 |
| Bloqueado | 0 | |

Total: 13 casos ejecutados.

Las 13 respuestas coinciden con el comportamiento actual descrito en el plan. Se marcan como "Falla" los casos en los que ese comportamiento es un defecto confirmado.

## 4. Resultados por caso

Los archivos de evidencia están en `tests/manuales/evidencias/api-servidor-local/`.

| ID | Resultado real | Estado | Evidencia | Bug (#) |
|----|----------------|--------|-----------|---------|
| CALC-API-01 | La consola muestra `Servidor iniciado en http://localhost:8000`. El puerto está enlazado a `127.0.0.1:8000`. La conexión por IP de LAN falla con `curl: (7) Failed to connect`. | Pasa | `CALC-API-01.txt` | |
| CALC-API-02 | `HTTP/1.0 200 OK`, `Content-Type: application/json` y eco correcto de `parametros`, pero `resultado` es `null`: la conversión no se calcula. | Falla | `CALC-API-02.txt` | #1083 |
| CALC-API-03 | `HTTP/1.0 200 OK` con `resultado: null`. El valor correcto sería `3`. Mismo defecto que CALC-API-02. | Falla | `CALC-API-03.txt` | #1083 |
| CALC-API-04 | `HTTP/1.0 200 OK` con `parametros: {}` y `resultado: null` (ver observación 1). | Pasa | `CALC-API-04.txt` | |
| CALC-API-05 | `HTTP/1.0 200 OK` con `parametros: [1, 2, 3]` y `resultado: null` (ver observación 1). | Pasa | `CALC-API-05.txt` | |
| CALC-API-06 | `HTTP/1.0 200 OK` con el mismo cuerpo que CALC-API-02 (ver observación 2). | Pasa | `CALC-API-06.txt` | |
| CALC-API-07 | `HTTP/1.0 200 OK` con el mismo cuerpo que CALC-API-02. La respuesta incluye `Content-Type: application/json`. | Pasa | `CALC-API-07.txt` | |
| CALC-API-08 | `HTTP/1.0 200 OK` con `herramienta: "herramienta-inexistente"` y `resultado: null`. No devuelve 404 porque el nombre no se valida. | Falla | `CALC-API-08.txt` | #1083 |
| CALC-API-09 | `/otra-ruta` y `/calcular` devuelven `HTTP/1.0 404 Not Found` sin cuerpo. V1 sigue respondiendo 200. | Pasa | `CALC-API-09.txt` | |
| CALC-API-10 | `HTTP/1.0 400 Bad Request` sin cuerpo y sin errores en la consola. V1 sigue respondiendo 200. | Pasa | `CALC-API-10.txt` | |
| CALC-API-11 | `HTTP/1.0 400 Bad Request` sin cuerpo y sin errores en la consola. | Pasa | `CALC-API-11.txt` | |
| CALC-API-12 | `HTTP/1.0 501 Unsupported method ('GET')`, `Content-Type: text/html;charset=utf-8` y cuerpo HTML de error (ver observación 3). | Pasa | `CALC-API-12.txt` | |
| CALC-API-13 | El servidor no responde: `curl: (52) Empty reply from server`. La consola muestra un `Traceback` con `UnicodeDecodeError` en `servidor_local.py`, línea 54. V1 sigue respondiendo 200. Lo esperable es un 400. | Falla | `CALC-API-13.txt` | #2666 |

## 5. Observaciones

1. **CALC-API-04 y 05:** el servidor no valida los campos requeridos ni que los parámetros sean un objeto JSON.
2. **CALC-API-06:** el servidor ignora el `Content-Type` de la petición y no responde 415.
3. **CALC-API-12:** un método no soportado devuelve 501 en lugar de 405.

## 6. Bugs asociados

- CALC-API-02, 03 y 08: #1083. Se cerró como "no planificado" y el defecto se sigue reproduciendo en el commit probado.
- CALC-API-13: #2666 (cuerpo no UTF-8 sin respuesta 400).
