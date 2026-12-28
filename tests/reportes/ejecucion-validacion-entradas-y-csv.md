# Informe de ejecución: validación de entradas y seguridad CSV

Plan ejecutado: `tests/casos/no-funcionales/seguridad/validacion-entradas-y-csv.md`
Issue: #2453

## 1. Entorno

| Dato | Valor |
|---|---|
| Fecha de ejecución | 2026-12-28 |
| Commit SHA probado | `b686dec1dded59133c22f294625529df50b2e42b` (`upstream/dev`) |
| Sistema operativo | Linux Mint 22.3 (kernel 7.0.0-56-generic) |
| Python | 3.12.3 |
| PySide6 | 6.12.0 |
| PyYAML | 6.0.3 |
| curl | 8.5.0 |
| Shell | Bash |

## 2. Notas de ejecución

- Los casos se ejecutaron en una copia limpia del repositorio en el commit indicado. La copia estaba en una carpeta con al menos cuatro niveles superiores con permiso de escritura, para que la ruta de CALC-SEC-04 no fallara solo por permisos del sistema.
- `python -m chuspacalc.app` y `python -m chuspacalc` arrancan sin errores. La ventana se inició sin pantalla (`offscreen`) y se cerró con `timeout` a los 6 segundos, de ahí el código 124 en `00-entorno.txt`.
- Se añadió `-sS` a los comandos `curl` del plan para ocultar la barra de progreso y conservar los errores.
- El servidor se arrancó una sola vez con `PYTHONUNBUFFERED=1` y siguió activo durante los casos 01, 02, 03 y 07.
- Antes de CALC-SEC-08 no existía `~/.config/chuspacalc/config.yaml`, así que no hizo falta respaldo. El archivo de prueba se eliminó al terminar.
- Los archivos creados por CALC-SEC-04 y CALC-SEC-10 quedaron fuera del repositorio.
- En las evidencias, la IP privada aparece como `<IP-LAN>`, la ruta del repositorio como `<repo>` y la carpeta situada cuatro niveles por encima como `<carpeta-superior>`.

## 3. Resumen

| Estado | Cantidad | Casos |
|---|---|---|
| Pasa | 6 | 01, 02, 03, 06, 08, 09 |
| Falla | 2 | 04, 10 |
| Bloqueado | 2 | 05, 07 |

Total: 10 casos.

## 4. Resultados por caso

Los archivos de evidencia están en `tests/manuales/evidencias/validacion-entradas-y-csv/`.

| ID | Resultado real | Estado | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-SEC-01 | `HTTP/1.0 200 OK` con `herramienta: "suma"`, `parametros: {"a": 2, "b": 3}` y `resultado: null`. | Pasa | `CALC-SEC-01.txt` | |
| CALC-SEC-02 | `HTTP/1.0 400 Bad Request` sin cuerpo y sin errores en la consola. | Pasa | `CALC-SEC-02.txt` | |
| CALC-SEC-03 | El servidor procesa los 2 000 012 bytes y responde 200 en 1,03 s. La memoria residente pasa de 20 176 a 22 064 KB entre antes y después. No hay excepciones y la petición posterior responde 200 (ver observación 1). | Pasa | `CALC-SEC-03.txt` | |
| CALC-SEC-04 | `exportar_resultado` acepta `../../../../configuracion-robada.json` sin error y crea el archivo cuatro niveles por encima del repositorio. | Falla | `CALC-SEC-04.txt` | #2674 |
| CALC-SEC-05 | El parser devuelve las cuatro celdas como texto idéntico al original (pasos 1 a 3). Los pasos 4 a 7 no se pueden ejecutar: la aplicación no tiene un flujo que importe o exporte CSV (ver observación 2). | Bloqueado | `CALC-SEC-05.txt` | |
| CALC-SEC-06 | Devuelve dos diccionarios con `nombre` y `valor`, en el orden original y sin pérdidas. | Pasa | `CALC-SEC-06.txt` | |
| CALC-SEC-07 | El puerto está enlazado solo a `127.0.0.1:8000`. En `127.0.0.1`, `GET` devuelve 501 (método no soportado) y `POST` devuelve 200. Por la IP privada, desde el propio equipo, la conexión falla con `curl: (7)`. El paso 4 no se pudo ejecutar porque no había otra computadora disponible en la red. | Bloqueado | `CALC-SEC-07.txt` | |
| CALC-SEC-08 | `load_font_scale()` devuelve `1.0` y termina con código 0. | Pasa | `CALC-SEC-08.txt` | |
| CALC-SEC-09 | Lanza `yaml.YAMLError`: `La raíz del archivo de configuración config-raiz-lista.yaml debe ser un mapa, se recibió list`. | Pasa | `CALC-SEC-09.txt` | |
| CALC-SEC-10 | La ruta vacía genera `ErrorValidacion`. La ruta absoluta `/tmp/chuspacalc-fuera.json` se acepta sin error ni confirmación y el archivo se crea. | Falla | `CALC-SEC-10.txt` | #2674 |

## 5. Observaciones

1. **CALC-SEC-03:** el servidor no limita el tamaño del cuerpo: lee todo lo que indica `Content-Length`. La memoria se midió antes y después de la petición, no durante ella.
2. **CALC-SEC-05:** en `src/`, `parse_csv` solo aparece en su definición, no hay escritura de CSV y `DialogoPreviewExportacion` no se usa desde ninguna ventana. No hay archivo exportado que abrir en una hoja de cálculo.

## 6. Bugs asociados

- CALC-SEC-04 y CALC-SEC-10: #2674. Es el mismo defecto: `_validar_ruta` en `src/chuspacalc/io/exportador_json.py` solo comprueba que la ruta sea texto no vacío.
