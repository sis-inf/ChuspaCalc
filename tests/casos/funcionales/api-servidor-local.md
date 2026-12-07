# Plan de pruebas manuales: servidor HTTP local (`servidor_local.py`)

## 1. Objetivo y alcance

**Objetivo:** validar el comportamiento actual (en `dev`) del servidor HTTP local de ChuspaCalc definido en `src/chuspacalc/api/servidor_local.py`, y documentar como posibles defectos las desviaciones respecto a lo esperable de una API de cálculo.

**Cubierto**
- Arranque con `python -m chuspacalc.api.servidor_local` y enlace solo a `localhost:8000`.
- `POST /calcular/<herramienta>` con JSON válido, de borde e inválido.
- Ruta inexistente (404), JSON malformado (400), cuerpo vacío, método `GET` no soportado y cabecera `Content-Type`.
- Documentar que hoy `resultado` se devuelve como `null` (posible defecto).

**Fuera de alcance**
- Interfaz gráfica (PySide6) y correctitud numérica de las herramientas (el servidor aún no las invoca).
- Pruebas de carga, concurrencia, seguridad y HTTPS.
- Métodos distintos de `POST` y `GET` (`PUT`, `DELETE`, `HEAD`, etc.).

**Comportamiento actual observado en el código (base de los resultados esperados)**
- Solo existe `do_POST`; `GET` recibe la respuesta por defecto de `http.server` (501).
- Devuelve 404 solo si la ruta **no** empieza con `/calcular/`. El nombre de la herramienta no se valida.
- Responde `{"herramienta": ..., "parametros": ..., "resultado": null}`; `resultado` siempre es `null`.
- JSON inválido → 400 sin cuerpo. El `Content-Type` de la petición no se revisa.
- Se usa HTTP/1.0 (`BaseHTTPRequestHandler`), por lo que la línea de estado es `HTTP/1.0 ...`.

## 2. Entorno y condiciones previas

- Python 3.10 o superior (`python --version`).
- Proyecto instalado en un entorno virtual: `pip install -e ".[dev]"`.
- Arranque manual (terminal 1): `python -m chuspacalc.api.servidor_local`
  Debe imprimir `Servidor iniciado en http://localhost:8000`.
- Cliente (terminal 2): `curl` o PowerShell `Invoke-RestMethod`.
- Puerto 8000 libre antes de empezar.
- Registrar: sistema operativo, versiones de Python y curl, y commit SHA (`git rev-parse HEAD`).
- Entre casos, si el servidor se detiene, reiniciarlo y anotarlo en la columna Evidencia.

## 3. Insumos embebidos listos para copiar

Los nombres de herramienta (`conversion-bases`, `ley-ohm`) son ejemplos: el servidor acepta cualquier nombre.

```bash
# V1. JSON válido
curl -i -X POST http://localhost:8000/calcular/conversion-bases \
  -H "Content-Type: application/json" \
  -d '{"valor": "255", "base_origen": 10, "base_destino": 2}'

# V2. JSON válido, otra herramienta
curl -i -X POST http://localhost:8000/calcular/ley-ohm \
  -H "Content-Type: application/json" \
  -d '{"voltaje": 12, "resistencia": 4}'

# B1. Objeto vacío
curl -i -X POST http://localhost:8000/calcular/conversion-bases \
  -H "Content-Type: application/json" -d '{}'

# B2. JSON válido pero no es un objeto
curl -i -X POST http://localhost:8000/calcular/conversion-bases \
  -H "Content-Type: application/json" -d '[1, 2, 3]'

# B3. Content-Type incorrecto con JSON válido
curl -i -X POST http://localhost:8000/calcular/conversion-bases \
  -H "Content-Type: text/plain" \
  -d '{"valor": "255", "base_origen": 10, "base_destino": 2}'

# B4. Sin cabecera Content-Type
curl -i -X POST http://localhost:8000/calcular/conversion-bases \
  -H "Content-Type:" \
  -d '{"valor": "255", "base_origen": 10, "base_destino": 2}'

# B5. Herramienta que no existe (bajo /calcular/)
curl -i -X POST http://localhost:8000/calcular/herramienta-inexistente \
  -H "Content-Type: application/json" -d '{"x": 1}'

# I1. Rutas fuera de /calcular/
curl -i -X POST http://localhost:8000/otra-ruta \
  -H "Content-Type: application/json" -d '{}'
curl -i -X POST http://localhost:8000/calcular \
  -H "Content-Type: application/json" -d '{}'

# I2. JSON malformado
curl -i -X POST http://localhost:8000/calcular/conversion-bases \
  -H "Content-Type: application/json" -d '{"valor": "255", '

# I3. Cuerpo vacío
curl -i -X POST http://localhost:8000/calcular/conversion-bases \
  -H "Content-Type: application/json" --data-binary ''

# I4. GET no soportado
curl -i http://localhost:8000/calcular/conversion-bases

# I5. Cuerpo con bytes que no son UTF-8 (Linux/macOS/Git Bash)
printf '\xff\xfe' | curl -i -X POST http://localhost:8000/calcular/conversion-bases \
  -H "Content-Type: application/json" --data-binary @-
```

PowerShell (equivalentes a V1, I2 y I4):

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:8000/calcular/conversion-bases `
  -ContentType "application/json" `
  -Body '{"valor": "255", "base_origen": 10, "base_destino": 2}'

Invoke-RestMethod -Method Post -Uri http://localhost:8000/calcular/conversion-bases `
  -ContentType "application/json" -Body '{"valor": "255", '

Invoke-RestMethod -Method Get -Uri http://localhost:8000/calcular/conversion-bases
```

Comprobación del enlace de red (CALC-API-01):

```bash
# Linux/macOS
ss -ltnp | grep 8000            # alternativa: lsof -iTCP:8000 -sTCP:LISTEN
hostname -I                     # IP de la red local (macOS: ipconfig getifaddr en0)
# Windows (PowerShell/CMD)
netstat -ano | findstr :8000
ipconfig
```

## 4. Casos de prueba

### CALC-API-01 | Tipo: Válido
- **Escenario:** el servidor arranca y escucha solo en localhost.
- **Datos de entrada:** `python -m chuspacalc.api.servidor_local`; comando de comprobación de enlace; `curl -i http://<IP-LAN>:8000/` con la IP de red local de la máquina.
- **Pasos:**
  1. Arrancar el servidor en la terminal 1.
  2. Ejecutar el comando de comprobación de enlace en la terminal 2.
  3. Obtener la IP de red local (`hostname -I` o `ipconfig`) y ejecutar `curl -i http://<IP-LAN>:8000/`.
- **Resultado esperado:** la consola muestra `Servidor iniciado en http://localhost:8000`; el puerto 8000 aparece enlazado a `127.0.0.1` (no a `0.0.0.0`); la conexión por IP de LAN falla con `Connection refused`.

### CALC-API-02 | Tipo: Válido
- **Escenario:** POST con JSON válido a una herramienta; verifica la estructura y el valor de `resultado`.
- **Datos de entrada:** comando V1.
- **Pasos:**
  1. Con el servidor activo, ejecutar V1.
  2. Revisar la línea de estado, la cabecera `Content-Type` y el cuerpo.
  3. Revisar el valor del campo `resultado`.
- **Resultado esperado:** `HTTP/1.0 200 OK`, `Content-Type: application/json` y cuerpo `{"herramienta": "conversion-bases", "parametros": {"valor": "255", "base_origen": 10, "base_destino": 2}, "resultado": null}`. **`resultado` es `null`: registrar como posible defecto (la herramienta no se calcula) y abrir bug.** La estructura y el eco de `parametros` sí deben coincidir.

### CALC-API-03 | Tipo: Válido
- **Escenario:** POST válido a una segunda herramienta, para comprobar si `resultado: null` es general.
- **Datos de entrada:** comando V2.
- **Pasos:**
  1. Ejecutar V2.
  2. Comparar el cuerpo con el de CALC-API-02.
- **Resultado esperado:** `HTTP/1.0 200 OK` y cuerpo `{"herramienta": "ley-ohm", "parametros": {"voltaje": 12, "resistencia": 4}, "resultado": null}`. `resultado` sigue siendo `null` (mismo defecto; vincularlo al mismo bug). Un cálculo correcto sería `3`.

### CALC-API-04 | Tipo: Borde
- **Escenario:** objeto JSON vacío (sin parámetros).
- **Datos de entrada:** comando B1.
- **Pasos:**
  1. Ejecutar B1.
  2. Revisar estado y cuerpo.
- **Resultado esperado:** `HTTP/1.0 200 OK` y cuerpo `{"herramienta": "conversion-bases", "parametros": {}, "resultado": null}`. Observación: no hay validación de campos requeridos.

### CALC-API-05 | Tipo: Borde
- **Escenario:** JSON válido que no es un objeto (arreglo).
- **Datos de entrada:** comando B2.
- **Pasos:**
  1. Ejecutar B2.
  2. Revisar estado y cuerpo.
- **Resultado esperado:** `HTTP/1.0 200 OK` y cuerpo `{"herramienta": "conversion-bases", "parametros": [1, 2, 3], "resultado": null}`. Observación: se acepta un arreglo como parámetros; documentar como posible falta de validación.

### CALC-API-06 | Tipo: Borde
- **Escenario:** `Content-Type: text/plain` con cuerpo JSON válido.
- **Datos de entrada:** comando B3.
- **Pasos:**
  1. Ejecutar B3.
  2. Comparar la respuesta con la de CALC-API-02.
- **Resultado esperado:** `HTTP/1.0 200 OK` con el mismo cuerpo que CALC-API-02: el servidor ignora el `Content-Type` de la petición (no responde 415). Documentar como observación.

### CALC-API-07 | Tipo: Borde
- **Escenario:** POST sin cabecera `Content-Type`.
- **Datos de entrada:** comando B4.
- **Pasos:**
  1. Ejecutar B4.
  2. Comparar la respuesta con la de CALC-API-02.
- **Resultado esperado:** `HTTP/1.0 200 OK` con el mismo cuerpo que CALC-API-02. La respuesta incluye `Content-Type: application/json`.

### CALC-API-08 | Tipo: Borde
- **Escenario:** herramienta inexistente bajo `/calcular/`.
- **Datos de entrada:** comando B5.
- **Pasos:**
  1. Ejecutar B5.
  2. Revisar estado y cuerpo.
- **Resultado esperado:** `HTTP/1.0 200 OK` y cuerpo `{"herramienta": "herramienta-inexistente", "parametros": {"x": 1}, "resultado": null}`. **No devuelve 404 porque el nombre no se valida: documentar como posible defecto.**

### CALC-API-09 | Tipo: Inválido
- **Escenario:** ruta fuera de `/calcular/` (ruta inexistente).
- **Datos de entrada:** los dos comandos de I1 (`/otra-ruta` y `/calcular` sin barra final).
- **Pasos:**
  1. Ejecutar `POST /otra-ruta`.
  2. Ejecutar `POST /calcular`.
  3. Verificar que el servidor sigue respondiendo ejecutando V1.
- **Resultado esperado:** ambas respuestas son `HTTP/1.0 404 Not Found` sin cuerpo; V1 sigue respondiendo 200.

### CALC-API-10 | Tipo: Inválido
- **Escenario:** JSON malformado.
- **Datos de entrada:** comando I2 (`{"valor": "255", `).
- **Pasos:**
  1. Ejecutar I2.
  2. Verificar estado y cuerpo.
  3. Verificar que el servidor sigue respondiendo ejecutando V1.
- **Resultado esperado:** `HTTP/1.0 400 Bad Request` sin cuerpo; sin errores en la consola del servidor; V1 sigue respondiendo 200.

### CALC-API-11 | Tipo: Inválido
- **Escenario:** cuerpo vacío en POST.
- **Datos de entrada:** comando I3.
- **Pasos:**
  1. Ejecutar I3.
  2. Verificar estado y cuerpo.
- **Resultado esperado:** `HTTP/1.0 400 Bad Request` sin cuerpo (una cadena vacía no es JSON válido); sin errores en la consola del servidor.

### CALC-API-12 | Tipo: Inválido
- **Escenario:** método `GET` no soportado.
- **Datos de entrada:** comando I4.
- **Pasos:**
  1. Ejecutar I4.
  2. Revisar la línea de estado, `Content-Type` y cuerpo.
- **Resultado esperado:** `HTTP/1.0 501 Unsupported method ('GET')` con `Content-Type: text/html;charset=utf-8` y cuerpo HTML de error. No es 405: documentar como observación.

### CALC-API-13 | Tipo: Inválido
- **Escenario:** cuerpo con bytes que no son UTF-8 válidos.
- **Datos de entrada:** comando I5 (bytes `FF FE`).
- **Pasos:**
  1. Ejecutar I5.
  2. Anotar el mensaje de curl y lo que aparece en la consola del servidor.
  3. Ejecutar V1 para comprobar si el servidor sigue activo.
- **Resultado esperado:** el servidor no responde y curl falla con `curl: (52) Empty reply from server` (o similar); en la consola aparece un `Traceback` con `UnicodeDecodeError`; V1 sigue respondiendo 200. **Excepción no controlada (esperable: 400): documentar como posible defecto.**

## 5. Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|----|----------------|-------------------------------|-----------|---------|
| CALC-API-01 | | | | |
| CALC-API-02 | | | | |
| CALC-API-03 | | | | |
| CALC-API-04 | | | | |
| CALC-API-05 | | | | |
| CALC-API-06 | | | | |
| CALC-API-07 | | | | |
| CALC-API-08 | | | | |
| CALC-API-09 | | | | |
| CALC-API-10 | | | | |
| CALC-API-11 | | | | |
| CALC-API-12 | | | | |
| CALC-API-13 | | | | |
