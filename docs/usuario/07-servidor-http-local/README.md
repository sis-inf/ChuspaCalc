# Capítulo 07 — Uso del servidor HTTP local

## Propósito y qué aprenderás en este capítulo

Este capítulo explica cómo iniciar el servidor HTTP local de ChuspaCalc y cómo enviar datos a través de una petición `POST`.

Al terminar, podrás:

- iniciar el servidor en `localhost:8000`;
- construir la ruta `POST /calcular/<herramienta>`;
- enviar JSON desde `curl` y Python;
- interpretar las respuestas `200`, `400` y `404`;
- reconocer una limitación importante: en la versión actual, `resultado` siempre se devuelve como `null`.

**Requisitos previos:**

- Python 3.10 o superior.
- ChuspaCalc instalado y el entorno virtual activo.
- El puerto `8000` disponible.
- Una terminal para iniciar el servidor y otra para enviar peticiones.
- `curl.exe` en Windows.

## Explicación detallada paso a paso

### 1. Activar el entorno virtual

Desde la carpeta del proyecto:

```powershell
.\.venv\Scripts\Activate.ps1
```

Debes ver `(.venv)` al inicio del prompt.

### 2. Iniciar el servidor

Ejecuta:

```powershell
python -m chuspacalc.api.servidor_local
```

La respuesta esperada es:

```text
Servidor iniciado en http://localhost:8000
```

El servidor permanece activo hasta que pulses `Ctrl+C`. Por seguridad, escucha únicamente en `localhost`, es decir, en el equipo donde lo iniciaste.

![Terminal con el servidor HTTP local iniciado en localhost:8000](./captura-01-servidor-iniciado.png)

En la captura se ve la terminal con el entorno virtual activo y la línea `Servidor iniciado en http://localhost:8000`. Esta línea confirma que el servidor está escuchando en el puerto 8000.

### 3. Comprender el formato de una petición

La ruta tiene el siguiente formato:

```text
POST http://localhost:8000/calcular/<herramienta>
```

`<herramienta>` es un nombre de texto. Por ejemplo:

- `ley-ohm`
- `conversion-bases`
- `cualquier-nombre`

La versión actual no verifica si la herramienta existe.

El cuerpo debe ser JSON válido. Por ejemplo:

```json
{
  "voltaje": 12,
  "resistencia": 4
}
```

### 4. Enviar una petición válida con curl

Desde una segunda terminal ejecuta:

```powershell
curl.exe -i -X POST http://localhost:8000/calcular/ley-ohm `
  -H "Content-Type: application/json" `
  -d '{\"voltaje\":12,\"resistencia\":4}'
```

Resultado:

```text
HTTP/1.0 200 OK
Content-Type: application/json
```

```json
{"herramienta": "ley-ohm", "parametros": {"voltaje": 12, "resistencia": 4}, "resultado": null}
```

El código `200` significa que el cuerpo recibido era JSON válido.

### 5. Enviar una petición con Python

```python
import json
from urllib.request import Request, urlopen

datos = {
    "voltaje": 12,
    "resistencia": 4,
}

solicitud = Request(
    "http://localhost:8000/calcular/ley-ohm",
    data=json.dumps(datos).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urlopen(solicitud) as respuesta:
    print(respuesta.status)
    print(respuesta.read().decode("utf-8"))
```

Resultado mostrado por el programa:

```text
200
{"herramienta": "ley-ohm", "parametros": {"voltaje": 12, "resistencia": 4}, "resultado": null}
```

### 6. Interpretar los códigos HTTP

| Código | Significado | Comportamiento actual |
|---|---|---|
| `200 OK` | El cuerpo recibido contiene JSON válido | Devuelve herramienta, parámetros y `resultado: null` |
| `400 Bad Request` | El cuerpo no contiene JSON válido | Devuelve una respuesta vacía |
| `404 Not Found` | La ruta no comienza por `/calcular/` | Devuelve una respuesta vacía |
| `501 Unsupported method` | Se utilizó un método distinto de `POST` | Puede aparecer al usar `GET` |

### 7. Advertencia de seguridad

El servidor está diseñado exclusivamente para usarlo en el equipo local. No lo compartas directamente en Internet ni lo publiques mediante un servidor público. Debido a que la versión actual no tiene autenticación ni cifrado HTTPS, no envíes contraseñas, datos personales ni información confidencial.

![Terminal con una petición curl válida y otra inválida](./captura-02-peticiones-curl.png)

En la captura se aprecia una petición válida enviada a `/calcular/ley-ohm`, cuyo cuerpo JSON devuelve `HTTP/1.0 200 OK` y `resultado: null`. También se muestra una petición con JSON incompleto, que recibe `HTTP/1.0 400 Bad Request` sin cuerpo. El servidor continúa ejecutándose después de ambos casos.

## Ejemplos completos de principio a fin

### Ejemplo 1 — Enviar parámetros de Ley de Ohm

**Datos de entrada:**

```json
{
  "voltaje": 12,
  "resistencia": 4
}
```

1. Inicia el servidor con `python -m chuspacalc.api.servidor_local`.
2. Abre otra terminal.
3. Ejecuta:

```powershell
curl.exe -i -X POST http://localhost:8000/calcular/ley-ohm `
  -H "Content-Type: application/json" `
  -d '{\"voltaje\":12,\"resistencia\":4}'
```

**Resultado exacto obtenido:**

```text
HTTP/1.0 200 OK
Content-Type: application/json
```

```json
{"herramienta":"ley-ohm","parametros":{"voltaje":12,"resistencia":4},"resultado":null}
```

La respuesta confirma que la herramienta y los parámetros llegaron al servidor, pero no calcula la corriente ni muestra un resultado numérico.

### Ejemplo 2 — Detectar una ruta incorrecta

**Datos de entrada:**

- Ruta: `/otra-ruta`
- Cuerpo: `{}`

1. Con el servidor activo, abre otra terminal.
2. Ejecuta:

```powershell
curl.exe -i -X POST http://localhost:8000/otra-ruta `
  -H "Content-Type: application/json" `
  -d '{}'
```

**Resultado exacto obtenido:**

```text
HTTP/1.0 404 Not Found
Server: BaseHTTP/0.6 Python/3.15.0
Date: Thu, 03 Dec 2026 17:05:40 GMT
```

La respuesta no contiene cuerpo JSON porque la ruta no comienza por `/calcular/`.

## Errores frecuentes y consejos prácticos

| Problema | Causa probable | Solución |
|---|---|---|
| `Address already in use` o no puede abrir el puerto | Otra aplicación usa el puerto 8000 | Cierra el servidor o aplicación que ocupa ese puerto y vuelve a iniciarlo |
| `400 Bad Request` | El texto enviado no está escrito como JSON válido | Revisa las llaves, las comillas y las comas. Guarda caracteres especiales de Windows entre comillas dobles externas |
| `404 Not Found` | La ruta no empieza por `/calcular/` | Usa `http://localhost:8000/calcular/<herramienta>` |
| La respuesta contiene `"resultado": null` | Comportamiento actual del servidor | No indica un error: el servidor todavía no ejecuta herramientas ni calcula resultados |
| `curl` no se reconoce | En Windows se está ejecutando el alias de PowerShell | Usa `curl.exe` |
| El servidor no responde | No está iniciado o cerraste su terminal | Ejecuta otra vez `python -m chuspacalc.api.servidor_local` |
| `La conexión fue denegada` | El servidor no está activo o está ejecutándose en otro equipo | Mantén la terminal del servidor abierta y utiliza `localhost` |

**Consejos prácticos:**

- Abre una terminal para el servidor y otra para las peticiones.
- Mantén el JSON en una sola línea hasta familiarizarte con la sintaxis.
- Después de una respuesta `400` o `404`, vuelve a ejecutar una petición válida para comprobar que el servidor siga activo.
- No cambies `localhost` por una dirección externa si solo necesitas usar el servidor en tu equipo.

## Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: Exportación y vista previa](../06-exportacion-y-vista-previa/README.md)
- [Capítulo siguiente: Módulo civil y estructuras](../08-modulo-civil-estructuras/README.md)