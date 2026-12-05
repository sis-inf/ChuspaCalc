# Revisión de seguridad del servidor HTTP local

## 1. Objetivo

Auditar `src/chuspacalc/api/servidor_local.py`, el servidor HTTP que expone `POST /calcular/<herramienta>`, para documentar riesgos de seguridad y disponibilidad: límite del cuerpo de la solicitud (`Content-Length`), tiempos de espera, validación del nombre de herramienta, binding de red y cabeceras de respuesta.

La revisión responde a cuatro preguntas:

- ¿Un cliente puede agotar la memoria del proceso o dejarlo sin atender a otros clientes?
- ¿Qué ocurre ante entradas mal formadas?
- ¿Qué valida el servidor del nombre de la herramienta y del origen de la solicitud?
- ¿En qué interfaz escucha y qué cabeceras devuelve?

## 2. Alcance

| Elemento | Valor |
|---|---|
| Archivo auditado | `src/chuspacalc/api/servidor_local.py` (95 líneas) |
| Versión del archivo | Último cambio en el commit `23d683c` (`chore: agregar docstrings y type hints en servidor_local - Closes #1911`), sobre `dev` |
| Fecha | 5 de diciembre de 2026 |
| Entorno de pruebas | Windows, Python 3.12.16, `curl` desde Git Bash |
| Método | Revisión estática del código y pruebas manuales con `curl` contra una instancia local (`python -m chuspacalc.api.servidor_local`) |

La revisión no modificó ningún archivo del proyecto. Las citas de línea (`L45`, `L50-51`, etc.) corresponden a la versión indicada. Los comandos para reproducirla están en las secciones 7 y 8.

Documentos relacionados que ya existen en el repositorio:

- `docs/usuario/07-servidor-http-local/README.md` (manual de usuario del servidor).
- `docs/arquitectura/propuesta-pwa-o-web-chuspacalc.md`, línea 27: describe el servidor como "sin autenticación" y "no envía cabeceras CORS", escuchando en `localhost`.
- `tests/casos/funcionales/api-servidor-local.md` (plan de pruebas manuales).
- `tests/automatizados/integration/test_servidor_local_http.py` (pruebas automatizadas de integración).

## 3. Resumen de hallazgos

La severidad considera que el servidor se inicia manualmente y escucha solo en `localhost`, pero que cualquier proceso local, o una página web abierta en el navegador del usuario, puede enviarle solicitudes.

| ID | Severidad | Hallazgo | Líneas |
|---|---|---|---|
| H-01 | Alta | `Content-Length` sin límite máximo: el cuerpo completo se lee en memoria | L50-51 |
| H-02 | Alta | Sin timeout y con servidor de un solo hilo: una conexión lenta bloquea a las demás | L17, L88 |
| H-03 | Media | Excepciones no capturadas: la conexión se cierra sin respuesta HTTP | L50, L54, L67, L69 |
| H-04 | Media | Nombre de herramienta sin validar y reflejado en la respuesta | L45, L57 |
| H-05 | Media | No se valida `Content-Type`, `Origin` ni `Host` | L45-54 |
| H-06 | Baja | Cabeceras de respuesta mínimas y que revelan la versión de Python | L64-66 |
| H-07 | Informativa | Binding en `localhost` por defecto, pero el parámetro `host` acepta cualquier valor | L74, L88 |

## 4. Hallazgos detallados

### 4.1. H-01: `Content-Length` sin límite máximo

```python
50:        longitud = int(self.headers.get("Content-Length", 0))
51:        datos = self.rfile.read(longitud)
```

El tamaño del cuerpo lo decide el cliente. El servidor lee `longitud` bytes completos en memoria (L51) sin compararlos con ningún máximo. Después los decodifica (L54), los convierte en estructuras Python con `json.loads` (L54) y vuelve a serializarlos con `json.dumps` (L62), porque la respuesta repite los parámetros recibidos (L58). Por tanto, el consumo de memoria durante una solicitud es un múltiplo del tamaño declarado. En esta revisión no se midió ese factor.

La línea 50 tampoco valida el valor: acepta números negativos. Con `Content-Length: -1`, `rfile.read(-1)` lee hasta que el cliente cierra la conexión (prueba 5 de la sección 7).

**Impacto:** un cliente puede hacer que el proceso consuma memoria de forma arbitraria hasta agotarla o ser terminado por el sistema.

### 4.2. H-02: sin timeout y con servidor de un solo hilo

```python
17:class ServidorChuspaCalc(BaseHTTPRequestHandler):
88:    servidor = HTTPServer((host, puerto), ServidorChuspaCalc)
```

- `HTTPServer` atiende una conexión a la vez (L88).
- La clase manejadora no define el atributo `timeout` (L17), por lo que el socket no tiene tiempo máximo de espera.

**Evidencia (pruebas 5, 6 y 13):**

- Con `Content-Length: -1` (prueba 5), el servidor siguió esperando hasta que `curl` cerró la conexión por su propio límite de 3 s. Recién entonces registró la solicitud (`00:13:26`, unos 3 a 4 s después de la anterior) y falló al escribir la respuesta con `ConnectionAbortedError` en L67.
- Con `Content-Length: 999999999` y sin cuerpo (prueba 6), pasó lo mismo: el servidor devolvió 400 a las `00:13:30`, cuando el cliente se rindió.
- En la prueba 13, una conexión que prometía 100 bytes y no los enviaba impidió atender una segunda solicitud normal: `curl` terminó con código 28 (tiempo agotado). El registro del servidor muestra las dos entradas (400 y 200) a las `00:13:43`, es decir, solo cuando la conexión lenta terminó.

**Impacto:** una sola conexión lenta o abierta deja el servicio sin respuesta para el resto de los clientes (denegación de servicio).

### 4.3. H-03: excepciones no capturadas

El único `except` es `json.JSONDecodeError` (L69). Quedan sin capturar:

| Entrada | Línea | Excepción | Resultado observado |
|---|---|---|---|
| `Content-Length: abc` | L50 | `ValueError` | Respuesta vacía (`curl` sale con 52) |
| Cuerpo con bytes UTF-8 inválidos | L54 | `UnicodeDecodeError` | Respuesta vacía (52) |
| JSON con 200 000 corchetes anidados | L54 | `RecursionError` | Respuesta vacía (52) |
| Cliente que cierra antes de la respuesta | L67 | `ConnectionAbortedError` | Traza en la consola del servidor |

Las dos primeras están documentadas en la propia docstring del método (L40-42: "estos casos no se capturan"). El servidor sigue funcionando después de cada error, porque `socketserver` captura la excepción, imprime la traza y cierra la conexión, pero el cliente no recibe un código HTTP y la consola del servidor se llena de trazas.

**Impacto:** respuestas incorrectas para el cliente y trazas que facilitan la inundación del registro. Un tamaño máximo de cuerpo (H-01) no elimina el caso del JSON anidado, porque unos pocos kilobytes bastan para superar el límite de recursión.

### 4.4. H-04: nombre de herramienta sin validar

```python
45:        if not self.path.startswith("/calcular/"):
57:                "herramienta": self.path.replace("/calcular/", ""),
```

El nombre se obtiene de `self.path` sin normalizar ni validar contra las herramientas registradas. Observado:

| Solicitud | Valor de `herramienta` en la respuesta |
|---|---|
| `/calcular/../../etc/passwd` (con `--path-as-is`) | `"../../etc/passwd"` |
| `/calcular/` | `""` (nombre vacío aceptado) |
| `/calcular/a/calcular/b` | `"ab"` (`replace` elimina todas las apariciones) |

`self.path` incluye además la cadena de consulta, si la hay. El valor se serializa con `json.dumps` (L62), así que no se produce inyección en el JSON.

**Impacto:** hoy es bajo, porque el resultado siempre es `None` y el nombre no se usa para ejecutar nada. Cuando el servidor se conecte con el registro de herramientas, un nombre sin validar podría seleccionar o provocar errores en herramientas no previstas.

### 4.5. H-05: no se valida `Content-Type`, `Origin` ni `Host`

El servidor interpreta el cuerpo como JSON sin comprobar `Content-Type` (prueba 12: con `text/plain` responde 200). Tampoco comprueba `Origin` ni `Host`.

Análisis (no verificado con un navegador en esta revisión):

- Una página web puede enviar desde el navegador un `POST` con `Content-Type: text/plain` a `http://localhost:8000`, que no requiere solicitud previa de verificación (preflight). El servidor lo procesaría. No habría lectura de la respuesta, porque no se envían cabeceras CORS, pero sí el efecto de la solicitud.
- La ausencia de validación de `Host` permite ataques de tipo DNS rebinding.

**Impacto:** hoy bajo, porque no hay efectos secundarios. Será relevante cuando el servidor ejecute cálculos o acciones, sobre todo si se añaden funciones con efectos sobre archivos o datos.

### 4.6. H-06: cabeceras de respuesta

Observado en las pruebas 1 y 11:

- `Server: BaseHTTP/0.6 Python/3.12.16` revela la versión de Python.
- La respuesta 200 solo incluye `Content-Type: application/json` (L65). No incluye `Content-Length`, `charset`, `X-Content-Type-Options: nosniff` ni `Cache-Control: no-store`.
- Las respuestas 404 y 400 no tienen cuerpo (L46-47 y L70-71).
- Para métodos distintos de `POST` (prueba 11), `http.server` devuelve 501 con un cuerpo HTML (`text/html;charset=utf-8`, `Content-Length: 356`).
- La respuesta se emite como `HTTP/1.0`.

**Impacto:** bajo. Son endurecimientos recomendables.

### 4.7. H-07: binding

```python
74:def iniciar_servidor(host: str = "localhost", puerto: int = 8000) -> None:
88:    servidor = HTTPServer((host, puerto), ServidorChuspaCalc)
```

**Aspecto positivo:** el valor por defecto es `localhost`. `netstat -ano` confirma que el proceso escucha únicamente en la interfaz de loopback:

```text
TCP    127.0.0.1:8000         0.0.0.0:0              LISTENING       8092
```

**Riesgo:** el parámetro `host` acepta cualquier valor y se usa sin validar (L88). Quien llame a `iniciar_servidor("0.0.0.0")` expone el servicio, sin autenticación, a toda la red local, sin ninguna advertencia. Esto es relevante porque el plan de pruebas manuales ya contempla acceder desde una IP de LAN (`tests/casos/funcionales/api-servidor-local.md`, línea 123).

## 5. Cómo acotar el riesgo de agotamiento de memoria (DoS)

El agotamiento de memoria no tiene un único punto de corrección. Se acota combinando cuatro medidas:

1. **Límite de tamaño del cuerpo.** Rechazar con `413` cualquier `Content-Length` mayor que un máximo (por ejemplo, 1 MiB) **antes** de leer el cuerpo, y con `400` los valores no enteros o negativos.
2. **Timeout por conexión.** Definir `timeout` en la clase manejadora para que las conexiones lentas se cierren, y capturar `TimeoutError`.
3. **Concurrencia acotada.** Usar `ThreadingHTTPServer` para que una conexión lenta no bloquee a las demás, y limitar el número de conexiones simultáneas si se necesita.
4. **Errores controlados.** Capturar `ValueError` (incluye `UnicodeDecodeError`), `RecursionError` y errores de conexión, y responder `400` en JSON.

Ejemplo ilustrativo (no aplicado en esta revisión):

```python
TAMANO_MAXIMO_CUERPO = 1_048_576  # 1 MiB


class ServidorChuspaCalc(BaseHTTPRequestHandler):
    timeout = 10  # segundos; cierra conexiones que no envían datos

    def _leer_cuerpo(self) -> bytes | None:
        try:
            longitud = int(self.headers.get("Content-Length", ""))
        except ValueError:
            self._error(400, "Content-Length invalido")
            return None
        if longitud < 0:
            self._error(400, "Content-Length negativo")
            return None
        if longitud > TAMANO_MAXIMO_CUERPO:
            self._error(413, "Cuerpo demasiado grande")
            return None
        return self.rfile.read(longitud)
```

Para el nombre de herramienta, la validación debe usar una lista de nombres permitidos (las herramientas del registro) o, como mínimo, una expresión regular estricta como `^[a-z0-9_-]{1,64}$`, y rechazar con `404` lo que no coincida.

## 6. Recomendaciones priorizadas

| Prioridad | Recomendación | Hallazgos |
|---|---|---|
| Alta | Limitar y validar `Content-Length` (entero, no negativo, máximo) y responder `400` o `413` | H-01 |
| Alta | Definir `timeout` en el manejador y usar `ThreadingHTTPServer` | H-02 |
| Alta | Capturar `ValueError`, `RecursionError` y errores de conexión y responder en JSON | H-03 |
| Media | Validar el nombre de herramienta contra el registro y no usar `replace` sobre la ruta | H-04 |
| Media | Exigir `Content-Type: application/json` (`415`), y validar `Host` y `Origin` (`403`) | H-05 |
| Media | Rechazar `host` que no sea de loopback, o exigir una opción explícita y advertir | H-07 |
| Baja | Añadir `Content-Length`, `charset=utf-8`, `X-Content-Type-Options: nosniff` y `Cache-Control: no-store`; ocultar la versión en `Server` | H-06 |
| Baja | Responder los errores y los métodos no admitidos (`405` con `Allow: POST`) en JSON | H-06 |
| Baja | Agregar a `tests/automatizados/integration/test_servidor_local_http.py` las pruebas negativas de la sección 7 | Todos |

## 7. Pruebas negativas con `curl`

Servidor en una terminal (PowerShell, en la raíz del repositorio):

```powershell
.\.venv\Scripts\python.exe -m chuspacalc.api.servidor_local
```

Pruebas en otra terminal (Git Bash):

```bash
B=http://localhost:8000

echo "== 1 solicitud normal"; curl -s -i -m 5 -X POST $B/calcular/biseccion -d '{"a":1}'; echo
echo "== 2 ruta fuera de /calcular/"; curl -s -m 5 -o /dev/null -w "%{http_code}\n" -X POST $B/otra
echo "== 3 JSON invalido"; curl -s -m 5 -o /dev/null -w "%{http_code}\n" -X POST $B/calcular/x -d '{malo'
echo "== 4 Content-Length no entero"; curl -s -m 5 -X POST $B/calcular/x -H "Content-Length: abc" -d '{}'; echo "[salida curl=$?]"
echo "== 5 Content-Length negativo"; curl -s -m 3 -X POST $B/calcular/x -H "Content-Length: -1" -d '{}'; echo "[salida curl=$?]"
echo "== 6 Content-Length enorme sin cuerpo"; curl -s -m 3 -X POST $B/calcular/x -H "Content-Length: 999999999" -d ''; echo "[salida curl=$?]"
echo "== 7 UTF-8 invalido"; printf '\xff\xfe' > /tmp/mal.bin; curl -s -m 5 -X POST $B/calcular/x --data-binary @/tmp/mal.bin; echo "[salida curl=$?]"
echo "== 8 JSON muy anidado"; head -c 200000 /dev/zero | tr '\0' '[' > /tmp/anidado.json; curl -s -m 5 -X POST $B/calcular/x --data-binary @/tmp/anidado.json; echo "[salida curl=$?]"
echo "== 9 ruta sin normalizar"; curl -s -m 5 --path-as-is -X POST "$B/calcular/../../etc/passwd" -d '{}'; echo
echo "== 10 nombre vacio y repetido"; curl -s -m 5 -X POST $B/calcular/ -d '{}'; echo; curl -s -m 5 -X POST $B/calcular/a/calcular/b -d '{}'; echo
echo "== 11 metodo GET y cabeceras"; curl -s -i -m 5 $B/calcular/x | head -8
echo "== 12 Content-Type text/plain"; curl -s -m 5 -w " [codigo=%{http_code}]\n" -X POST $B/calcular/x -H "Content-Type: text/plain" -d '{"a":1}'
echo "== 13 una conexion lenta bloquea a las demas"
curl -s -m 8 -X POST $B/calcular/x -H "Content-Length: 100" -d '' > /dev/null &
sleep 1
curl -s -m 3 -X POST $B/calcular/x -d '{}'; echo "[salida curl=$?]"
wait
```

Prueba 14 (memoria, para verificar la corrección de H-01). No se ejecutó en esta revisión:

```bash
head -c 52428800 /dev/zero | tr '\0' 'a' > /tmp/grande.bin
curl -s -m 60 -o /dev/null -w "%{http_code}\n" -X POST $B/calcular/x --data-binary @/tmp/grande.bin
```

En una segunda ventana de PowerShell, `Get-Process -Id <PID> | Select-Object PeakWorkingSet64` muestra el pico de memoria del servidor, con el PID que informa `netstat -ano | findstr :8000`.

Resultados observados y resultado esperado tras las correcciones:

| # | Qué comprueba | Resultado actual | Resultado esperado tras corregir |
|---|---|---|---|
| 1 | Solicitud válida | `200` con `{"herramienta": "biseccion", "parametros": {"a": 1}, "resultado": null}` | `200` con la cabecera `Server` sin la versión de Python |
| 2 | Ruta ajena | `404` | `404` |
| 3 | JSON inválido | `400` | `400` |
| 4 | `Content-Length` no entero | Sin respuesta (`curl` sale con 52) | `400` |
| 5 | `Content-Length` negativo | Sin respuesta en 3 s (`curl` sale con 28) | `400` inmediato |
| 6 | `Content-Length` enorme sin cuerpo | Sin respuesta en 3 s (28) | `413` inmediato |
| 7 | UTF-8 inválido | Sin respuesta (52) | `400` |
| 8 | JSON muy anidado | Sin respuesta (52) | `400` |
| 9 | Ruta sin normalizar | `200`, `herramienta: "../../etc/passwd"` | `404` |
| 10 | Nombre vacío y repetido | `200` con `""` y con `"ab"` | `404` en ambos casos |
| 11 | Método `GET` | `501` en HTML, con `Server: BaseHTTP/0.6 Python/3.12.16` | `405` con `Allow: POST`, en JSON |
| 12 | `Content-Type: text/plain` | `200` | `415` |
| 13 | Conexión lenta y segunda solicitud | La segunda solicitud no se atiende (28) | La segunda solicitud responde `200` y la lenta se cierra al vencer el `timeout` |
| 14 | Cuerpo de 50 MB | No medido | `413` sin leer el cuerpo, con consumo de memoria sin cambios |

## 8. Comandos reproducibles

```bash
# Versión del archivo auditado y su historial
git log --oneline -5 -- src/chuspacalc/api/servidor_local.py

# Líneas citadas en este informe
cat -n src/chuspacalc/api/servidor_local.py

# Versión de Python del entorno virtual
.venv/Scripts/python.exe --version

# Quién usa el servidor
grep -rn "servidor_local\|iniciar_servidor" src docs examples tests --include="*.py" --include="*.md"
```

```powershell
# Servidor y comprobación del binding
.\.venv\Scripts\python.exe -m chuspacalc.api.servidor_local
netstat -ano | findstr :8000
```

Las pruebas con `curl` están en la sección 7.