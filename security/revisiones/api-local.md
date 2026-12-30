# Revisión de seguridad del servidor HTTP local (`servidor_local.py`)

## 1. Objetivo y resumen

Auditar `src/chuspacalc/api/servidor_local.py` en cuanto a: límite de `Content-Length`, tiempo de espera (timeout), validación del nombre de herramienta en la URL, enlace de red (binding) en `localhost` y cabeceras HTTP de respuesta. Para cada hallazgo se indica el riesgo, cómo acotarlo y una prueba negativa con `curl` que sirve para verificar la corrección futura.

**Resumen:** el servidor no pone ningún límite al tamaño del cuerpo ni al tiempo de espera, y atiende una sola conexión a la vez. Con eso, un único cliente (un proceso local o una página web abierta en el navegador) puede dejar el servidor sin responder, o hacerle consumir cientos de megabytes de memoria con un cuerpo de 100 MB. Además, varias entradas mal formadas provocan excepciones sin capturar que cierran la conexión sin respuesta. Por ahora el impacto está acotado porque el servidor aún no ejecuta herramientas (`resultado` es siempre `null`), pero los problemas de disponibilidad ya son explotables hoy y los de validación crecerán en cuanto se conecte el registro de herramientas.

| ID | Hallazgo | Riesgo | Líneas |
|---|---|---|---|
| S-01 | Sin límite máximo de `Content-Length` (agotamiento de memoria) | Alto | 50-51 |
| S-02 | Sin timeout y servidor de un solo hilo (un cliente lento bloquea a todos) | Alto | 17, 51, 88 |
| S-03 | `Content-Length` inválido o negativo sin validar | Medio | 50-51 |
| S-04 | Excepciones sin capturar (JSON profundo, entero enorme, bytes no UTF-8) | Medio | 54, 69 |
| S-05 | Nombre de herramienta sin validar y reflejado en la respuesta | Bajo (hoy), Medio al conectar el registro | 45, 57 |
| S-06 | Binding configurable sin restricción; sin validación de `Host`, `Origin` ni `Content-Type` | Medio | 74, 88, 50-54 |
| S-07 | Cabeceras de respuesta incompletas y banner con la versión de Python | Bajo | 64-67, 46-47, 70-71 |

**Escala de riesgo:** *Alto* (se puede dejar el servicio sin respuesta con una sola petición), *Medio* (falla o exposición que requiere condiciones adicionales o crece con el desarrollo), *Bajo* (endurecimiento recomendado).

## 2. Alcance y método

Se revisó el archivo `src/chuspacalc/api/servidor_local.py` de la rama `dev` (commit `62ddb99`, 95 líneas). No se modificó ningún archivo del repositorio.

El método fue doble:

- **Revisión estática** del código, citando las líneas del archivo.
- **Pruebas dinámicas** contra una instancia local iniciada con `python -m chuspacalc.api.servidor_local` (Python 3.13.18, Linux, 8 GB de RAM). Los resultados indicados como "medido" salen de esas ejecuciones.

**Fuera de alcance:** la correctitud de los cálculos (el servidor aún no invoca las herramientas), HTTPS y autenticación, y la interfaz gráfica. El plan funcional del servidor está en `tests/casos/funcionales/api-servidor-local.md`.

## 3. Cómo funciona hoy el servidor

- `iniciar_servidor(host="localhost", puerto=8000)` crea un `HTTPServer` (línea 88), que atiende **una conexión por vez** en un solo hilo.
- Solo existe `do_POST`. Cualquier ruta que no empiece por `/calcular/` responde 404 (líneas 45-48).
- Lee `Content-Length` con `int()` y llama a `self.rfile.read(longitud)` (líneas 50-51).
- Decodifica el cuerpo como UTF-8, lo interpreta como JSON y responde con un objeto que repite el nombre de la herramienta y los parámetros, con `resultado: null` (líneas 54-67).
- Solo captura `json.JSONDecodeError` (línea 69).
- Hereda de `BaseHTTPRequestHandler`, que usa HTTP/1.0 y limita la línea de petición a 65 536 bytes (medido: una ruta de 70 000 caracteres da 414, una de 60 000 da 200).

## 4. Hallazgos

### S-01. Sin límite máximo de `Content-Length` (agotamiento de memoria)

**Ubicación:** `servidor_local.py`, líneas 50-51.

```python
longitud = int(self.headers.get("Content-Length", 0))
datos = self.rfile.read(longitud)
```

**Descripción:** el valor de `Content-Length` se usa tal cual para leer el cuerpo, sin compararlo con un máximo. Además, el cuerpo se copia varias veces en memoria: los bytes leídos (línea 51), la cadena decodificada (línea 54), el objeto JSON (línea 54) y la respuesta serializada (línea 62), que además se envía de vuelta completa.

**Evidencia (medida):** un cuerpo JSON de 100 MiB (una cadena de caracteres) fue aceptado con 200 y el proceso pasó de 17 MiB a un máximo de **417 MiB** de memoria residente (unas 4 veces el tamaño del cuerpo). La respuesta devolvió 104 857 780 bytes: el servidor reenvía todo lo recibido. Con un cuerpo de 1 GiB el consumo sería de unos 4 GiB, y el sistema podría terminar el proceso por falta de memoria.

**Impacto:** cualquier cliente local, o una página web visitada en el navegador (ver S-06), puede agotar la memoria del equipo y hacer caer la aplicación.

**Cómo acotarlo:**

1. Definir un máximo (por ejemplo 1 MiB, de sobra para parámetros de cálculo) y rechazar antes de leer: responder `413 Payload Too Large` si `Content-Length` lo supera.
2. Reducir las copias: no hace falta devolver todos los parámetros recibidos; basta con el resultado.
3. Limitar también la profundidad y el tamaño del JSON aceptado (ver S-04).

### S-02. Sin timeout y servidor de un solo hilo

**Ubicación:** clase `ServidorChuspaCalc` (línea 17, sin atributo `timeout`), lectura del cuerpo (línea 51) y `HTTPServer` (línea 88).

**Descripción:** el manejador no define `timeout`, por lo que los sockets no tienen tiempo de espera, y `HTTPServer` atiende las conexiones de una en una. Mientras el servidor espera el resto de un cuerpo que no llega, no atiende a ningún otro cliente.

**Evidencia (medida):**

- Una conexión que declara `Content-Length: 100` y envía solo 5 bytes deja al servidor esperando. Una segunda petición de `curl` con `--max-time 4` termina por tiempo agotado (código de salida 28). Al cerrar la conexión lenta, el servidor vuelve a responder.
- Una conexión que declara `Content-Length: 1073741824` (1 GiB) y no envía datos también bloquea al servidor.
- Con `Content-Length: 8589934592` (8 GiB) en esa máquina falló de inmediato con `MemoryError` (ver S-04); el comportamiento depende de la memoria disponible.

**Impacto:** una sola conexión abierta e inactiva (el ataque conocido como "slowloris") deja el servicio sin respuesta de forma indefinida.

**Cómo acotarlo:**

1. Definir `timeout` en el manejador (por ejemplo 10 s). `StreamRequestHandler` lo aplica al socket y la lectura lanza `TimeoutError`, que debe capturarse y responder `408`.
2. Usar `ThreadingHTTPServer` con `daemon_threads = True` para que una conexión lenta no bloquee a las demás, y limitar el número de conexiones simultáneas.
3. Mantener el máximo de tamaño de S-01: el timeout limita el tiempo y el máximo limita el volumen.

### S-03. `Content-Length` inválido o negativo sin validar

**Ubicación:** líneas 50-51.

**Descripción:** `int()` se aplica sin protección, y el valor resultante se pasa a `read()`.

**Evidencia (medida):**

- `Content-Length: abc` provoca `ValueError`, que no se captura: el servidor imprime el traceback y cierra la conexión sin responder (`curl` termina con el código 52, "respuesta vacía").
- `Content-Length: -1` hace que `read(-1)` lea hasta que el cliente cierre la conexión: el servidor queda bloqueado (misma situación que S-02) hasta que el cliente cierra su lado.

**Cómo acotarlo:** convertir con `try/except ValueError` y responder `400`; rechazar valores negativos con `400`; aplicar el máximo de S-01.

### S-04. Excepciones sin capturar

**Ubicación:** línea 54 (`decode` y `json.loads`) y línea 69 (solo se captura `JSONDecodeError`).

**Descripción:** hay entradas que provocan excepciones distintas de `JSONDecodeError`. No detienen el servidor (la biblioteca las imprime y sigue), pero el cliente recibe la conexión cerrada sin ninguna respuesta HTTP, y cada una escribe un traceback en la salida de error.

**Evidencia (medida):**

| Entrada | Excepción | Resultado en `curl` |
|---|---|---|
| Cuerpo `[[[[…]]]]` con 100 000 niveles (200 KB) | `RecursionError` | código 52 |
| Número de 5000 dígitos (`{"n": 999…}`) | `ValueError` (límite de 4300 dígitos de Python) | código 52 |
| Bytes no UTF-8 (`\xff\xfe\x00`) | `UnicodeDecodeError` | código 52 |
| `Content-Length` de 1 TB | `MemoryError` | conexión cerrada |

El caso del JSON anidado importa porque cabe en 200 KB: un límite de tamaño por sí solo no lo evita.

**Cómo acotarlo:** capturar `(ValueError, RecursionError)` (esto cubre `JSONDecodeError`, `UnicodeDecodeError` y el entero gigante) y responder `400` con un cuerpo JSON de error genérico, sin traceback. Capturar `MemoryError` es una medida de último recurso; lo correcto es no llegar a él con S-01.

### S-05. Nombre de herramienta sin validar y reflejado

**Ubicación:** línea 45 (`startswith("/calcular/")`) y línea 57 (`self.path.replace("/calcular/", "")`).

**Descripción:** el nombre de la herramienta es "el resto de la ruta". No se valida contra el registro ni contra un formato, incluye la cadena de consulta (`?…`), puede estar vacío, puede contener `/` y `..`, y `replace` elimina **todas** las apariciones de `/calcular/`. Se devuelve tal cual en la respuesta.

**Evidencia (medida), todas con `200`:**

| Ruta | `herramienta` en la respuesta |
|---|---|
| `/calcular/` | `""` (vacío) |
| `/calcular/x?y=1` | `"x?y=1"` |
| `/calcular/../../etc/passwd` | `"../../etc/passwd"` |
| `/calcular//calcular/x` | `"x"` |
| `/calcular/a/b/c` | `"a/b/c"` |
| `/calcular/%3Cscript%3E…` | `"%3Cscript%3E…"` (no se decodifica) |

**Impacto:** hoy el efecto es bajo, porque el nombre solo se devuelve como texto dentro de un JSON y `json.dumps` lo escapa. El riesgo aparece cuando el nombre se use para buscar o cargar una herramienta: un valor como `../../etc/passwd` o con separadores podría llegar a una búsqueda de archivos, de módulos o del registro. También permite eco de contenido arbitrario controlado por el cliente.

**Cómo acotarlo:** separar la ruta de la consulta con `urllib.parse.urlsplit`, exigir exactamente la forma `/calcular/<nombre>`, validar el nombre con una expresión regular estricta (por ejemplo `^[a-z0-9][a-z0-9_-]{0,63}$`) y comprobar que exista en el registro de herramientas. Cualquier otro valor debe responder `404`.

### S-06. Binding, `Host`, `Origin` y `Content-Type`

**Ubicación:** firma de `iniciar_servidor` (línea 74), creación del servidor (línea 88) y lectura del cuerpo (líneas 50-54).

**Lo que está bien:** el valor por defecto es `localhost` y el servidor está desactivado hasta que se inicia explícitamente. Medido: con el valor por defecto el puerto 8000 escucha solo en `127.0.0.1`, de modo que no es accesible desde otras máquinas de la red.

**Problemas:**

1. **`host` acepta cualquier valor.** `iniciar_servidor("0.0.0.0")` arranca sin avisos y escucha en todas las interfaces (medido: `0.0.0.0:8000`), exponiendo a toda la red un servicio sin autenticación ni límites.
2. **No se valida la cabecera `Host`.** Medido: una petición con `Host: sitio-malicioso.example:8000` recibe `200`. Un sitio web puede aprovecharlo con un ataque de "DNS rebinding": hace que el navegador trate `localhost` como si fuera el dominio del atacante y así leer las respuestas.
3. **No se revisa `Origin` ni `Content-Type`.** Medido: una petición con `Content-Type: text/plain` y `Origin: http://sitio-malicioso.example` recibe `200`. Una página web puede enviar ese tipo de petición a `http://localhost:8000` sin que el navegador pida permiso previo (petición "simple", sin pre-vuelo CORS). Aunque la página no pueda leer la respuesta, sí consigue que el servidor la procese, lo que habilita las agresiones de S-01 y S-02 desde un sitio externo y, cuando existan herramientas con efectos, acciones no deseadas. Esto se deduce del comportamiento del servidor; no se reprodujo con un navegador.
4. **No hay autenticación.** Cualquier proceso del equipo puede usar el servicio. Para una API local con herramientas de cálculo es aceptable, pero conviene considerar un token si algún día el servidor produce efectos.

**Cómo acotarlo:**

1. Usar `127.0.0.1` como valor por defecto y rechazar con `ValueError` cualquier `host` que no sea de bucle local (`127.0.0.1`, `::1`, `localhost`).
2. Validar `Host` contra una lista de permitidos (`localhost:<puerto>`, `127.0.0.1:<puerto>`) y responder `403` en otro caso. Esto frena el DNS rebinding.
3. Exigir `Content-Type: application/json` y responder `415` en otro caso: un navegador no puede enviar ese tipo desde otro origen sin un pre-vuelo CORS, que el servidor no aprobará.
4. No agregar cabeceras `Access-Control-Allow-Origin` (hoy no existen, lo cual es correcto).

### S-07. Cabeceras HTTP de respuesta

**Ubicación:** respuesta 200 (líneas 64-67) y respuestas 404 y 400 (líneas 46-47 y 70-71).

**Evidencia (medida), respuesta 200:**

```
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.13.18
Date: ...
Content-Type: application/json
```

**Problemas:**

| Falta o sobra | Efecto |
|---|---|
| `Server: BaseHTTP/0.6 Python/3.13.18` | Revela la versión exacta de Python y facilita buscar vulnerabilidades conocidas. |
| Sin `X-Content-Type-Options: nosniff` | Un navegador podría interpretar la respuesta con otro tipo de contenido. |
| Sin `Cache-Control: no-store` | Los resultados podrían quedar en cachés. |
| Sin `Content-Length` | Con HTTP/1.0 el cliente solo sabe que terminó cuando se cierra la conexión; no puede distinguir una respuesta cortada. |
| `Content-Type` sin `charset` | Menos explícito de lo recomendable (`application/json; charset=utf-8`). |
| 400 y 404 sin cuerpo ni `Content-Type` | El cliente no recibe un mensaje de error utilizable; ambos casos no se distinguen de un fallo del servidor. |

**Cómo acotarlo:** centralizar el envío en una función que agregue siempre `Content-Type: application/json; charset=utf-8`, `Content-Length`, `X-Content-Type-Options: nosniff` y `Cache-Control: no-store`; sobrescribir `server_version` y `sys_version` para no exponer la versión; y devolver cuerpos JSON de error como `{"error": "..."}` con el código HTTP adecuado.

## 5. Cómo acotar el agotamiento de memoria (DoS)

Ningún control resuelve por sí solo los riesgos de S-01 a S-04. Combinados, acotan el consumo de memoria, el tiempo y la concurrencia:

| Control | Qué acota | Valor sugerido |
|---|---|---|
| Máximo de `Content-Length` (413 si lo supera) | Memoria por petición | 1 MiB |
| Rechazar longitud inválida o negativa (400) | Bloqueo por `read(-1)` y excepciones | siempre |
| `timeout` del manejador (408) | Tiempo que puede retener la conexión un cliente lento | 10 s |
| `ThreadingHTTPServer` con límite de conexiones | Que un cliente no bloquee a los demás | p. ej. 8 simultáneas |
| Captura de `ValueError` y `RecursionError` (400) | Cierres de conexión sin respuesta | siempre |
| Reducir el eco de `parametros` en la respuesta | Copias en memoria y tráfico de salida | no devolver el cuerpo completo |

Con el límite de 1 MiB, el pico de memoria por petición queda por debajo de unos 5 MiB (unas 4 veces el límite, según la medición de S-01), frente a los 417 MiB medidos con 100 MiB.

### Esbozo de corrección (referencia, no aplicado)

```python
import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

TAMANO_MAXIMO_CUERPO = 1_048_576          # 1 MiB
TIEMPO_ESPERA_S = 10
HOSTS_PERMITIDOS = {"localhost", "127.0.0.1", "[::1]"}
NOMBRE_VALIDO = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")


class ServidorChuspaCalc(BaseHTTPRequestHandler):
    timeout = TIEMPO_ESPERA_S
    server_version = "ChuspaCalc"
    sys_version = ""

    def _responder(self, codigo: int, objeto: dict) -> None:
        cuerpo = json.dumps(objeto).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_POST(self) -> None:
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0]
        if host not in HOSTS_PERMITIDOS:
            return self._responder(403, {"error": "host no permitido"})

        partes = urlsplit(self.path).path.split("/")
        if len(partes) != 3 or partes[:2] != ["", "calcular"] \
                or not NOMBRE_VALIDO.match(partes[2]):   # y existir en el registro
            return self._responder(404, {"error": "herramienta no encontrada"})

        if self.headers.get_content_type() != "application/json":
            return self._responder(415, {"error": "se requiere application/json"})

        try:
            longitud = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return self._responder(400, {"error": "Content-Length inválido"})
        if longitud < 0:
            return self._responder(400, {"error": "Content-Length inválido"})
        if longitud > TAMANO_MAXIMO_CUERPO:
            return self._responder(413, {"error": "cuerpo demasiado grande"})

        try:
            datos = self.rfile.read(longitud)
            parametros = json.loads(datos.decode("utf-8"))
        except TimeoutError:
            return self._responder(408, {"error": "tiempo de espera agotado"})
        except (ValueError, RecursionError):
            return self._responder(400, {"error": "JSON inválido"})

        self._responder(200, {"herramienta": partes[2], "resultado": None})
```

`iniciar_servidor` debería, además, usar `ThreadingHTTPServer` con `daemon_threads = True`, tener `127.0.0.1` como valor por defecto y lanzar `ValueError` si `host` no es de bucle local.

## 6. Pruebas negativas con `curl`

Sirven para comprobar, después de corregir, que el servidor rechaza correctamente cada caso. Cada prueba indica el resultado **medido hoy** y el **esperado tras la corrección**.

**Preparación:**

```bash
# Terminal 1: iniciar el servidor (desde la raíz del repositorio, con el entorno activado)
python -m chuspacalc.api.servidor_local

# Terminal 2: variable y archivos de prueba
U=http://localhost:8000
python -c "import sys; sys.stdout.write('\"' + 'a'*(2*1024*1024) + '\"')" > grande.json
python -c "print('['*100000 + ']'*100000, end='')" > profundo.json
python -c "print('{\"n\": ' + '9'*5000 + '}', end='')" > entero.json
printf '\xff\xfe\x00' > nonutf8.bin
```

En PowerShell, `curl` es un alias de otro comando: usar `curl.exe`. Las pruebas P2, P3 y P4 usan `-m` para no quedar esperando indefinidamente; el código de salida 28 de `curl` significa "tiempo agotado" y el 52 "respuesta vacía". Con la corrección sugerida, las pruebas que envían JSON deben añadir `-H "Content-Type: application/json"`, porque pasan a ser obligatorias (P15 comprueba lo contrario). Los archivos de prueba no deben agregarse al repositorio.

| ID | Prueba | Resultado hoy (medido) | Esperado tras corregir |
|---|---|---|---|
| P1 | `curl -s -o /dev/null -w '%{http_code}\n' -X POST $U/calcular/x --data-binary @grande.json` (cuerpo de 2 MiB) | `200` | `413` |
| P2 | `curl -m 15 -X POST $U/calcular/x -H "Content-Length: 100" -d '{'` (declara 100 bytes, envía 1) | espera hasta el `-m`, salida 28 | `408` a los 10 s (el timeout sugerido) |
| P3 | Terminal A: la orden de P2 con `-m 30`. Terminal B, de inmediato: `curl -m 5 -X POST $U/calcular/x -d '{}'` | B queda esperando, salida 28 | B recibe `200` al instante |
| P4 | `curl -m 5 -X POST $U/calcular/x -H "Content-Length: -1" -d '{}'` | espera, salida 28 | `400` |
| P5 | `curl -X POST $U/calcular/x -H "Content-Length: abc" -d '{}'` | sin respuesta, salida 52 | `400` |
| P6 | `curl -X POST $U/calcular/x --data-binary @profundo.json` | sin respuesta, salida 52 | `400` |
| P7 | `curl -X POST $U/calcular/x --data-binary @entero.json` | sin respuesta, salida 52 | `400` |
| P8 | `curl -X POST $U/calcular/x --data-binary @nonutf8.bin` | sin respuesta, salida 52 | `400` |
| P9 | `curl -X POST --path-as-is "$U/calcular/../../etc/passwd" -d '{}'` | `200` | `404` |
| P10 | `curl -X POST "$U/calcular/x?y=1" -d '{}'` | `200` (nombre `x?y=1`) | `200` con nombre `x`, o `404` si no existe |
| P11 | `curl -X POST "$U/calcular/" -d '{}'` | `200` (nombre vacío) | `404` |
| P12 | `curl -X POST "$U/calcular//calcular/x" -d '{}'` | `200` (nombre `x`) | `404` |
| P13 | `curl -X POST "$U/calcular/a/b/c" -d '{}'` | `200` | `404` |
| P14 | `curl -X POST $U/calcular/x -H "Host: sitio-malicioso.example:8000" -d '{}'` | `200` | `403` |
| P15 | `curl -X POST $U/calcular/x -H "Content-Type: text/plain" -H "Origin: http://sitio-malicioso.example" -d '{}'` | `200` | `415` |
| P16 | `curl -si -X POST $U/calcular/x -d '{}' \| grep -iE '^(x-content-type-options\|cache-control\|content-length\|server):'` | solo `Server: BaseHTTP/0.6 Python/3.13.18` | aparecen `X-Content-Type-Options: nosniff`, `Cache-Control: no-store` y `Content-Length`; `Server` sin la versión de Python |

Para P1, P6 a P15 se puede ver solo el código con `-s -o /dev/null -w '%{http_code}\n'`. En P9 a P13, `-X POST` ya envía el cuerpo con `-d`.

**Binding:**

```bash
# Linux/macOS/Git Bash con ss disponible:
ss -ltn | grep ':8000'
# Windows (PowerShell o cmd):
netstat -an | findstr :8000
```

- **Hoy (medido, valor por defecto):** `127.0.0.1:8000`. Correcto; el servidor no debe aparecer nunca como `0.0.0.0:8000` ni `[::]:8000`.
- **Prueba negativa:** `python -c "from chuspacalc.api.servidor_local import iniciar_servidor; iniciar_servidor('0.0.0.0')"`. Hoy arranca y escucha en `0.0.0.0:8000` (medido). Tras corregir debe terminar con `ValueError`.

**Memoria (opcional, cuerpo grande):** con `grande.json` regenerado a 100 MiB (`'a'*(100*1024*1024)`) y la orden de P1, medir el pico de memoria del servidor con `grep VmHWM /proc/<pid>/status` en Linux (hoy 417 MiB); tras corregir debe responder `413` sin que la memoria suba.

## 7. Prioridad de corrección

1. **S-01 a S-04, en un mismo cambio:** límite de tamaño, validación de `Content-Length`, timeout, servidor con hilos y captura de excepciones. Son los que permiten dejar el servicio sin respuesta hoy.
2. **S-06:** restringir el `host` al bucle local y validar `Host` y `Content-Type`. Cierra el acceso desde páginas web externas, antes de que el servidor ejecute herramientas.
3. **S-05:** validar el nombre contra el registro, antes de conectar las herramientas al servidor.
4. **S-07:** cabeceras y cuerpos de error.

## 8. Limitaciones

- La revisión corresponde al estado de `dev` en el commit indicado; el servidor aún no ejecuta herramientas (`resultado` es `null`), de modo que no se evaluó el impacto de los cálculos.
- Las pruebas se hicieron en Linux con Python 3.13.18. Los valores de memoria y el comportamiento ante longitudes muy grandes dependen del equipo.
- Los riesgos de páginas web externas (S-06) se deducen del comportamiento medido del servidor (acepta peticiones con `Host`, `Origin` y `Content-Type` arbitrarios); no se reprodujeron en un navegador.
- No se evaluaron la autenticación, HTTPS ni el registro de actividad, que quedan fuera del alcance del issue.