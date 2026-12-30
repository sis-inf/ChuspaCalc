# Modelo de amenazas STRIDE — ChuspaCalc

> Estado: versión 1 · Alcance: aplicación de escritorio, CLI, servidor HTTP local y entrada/salida de archivos
> Metodología: STRIDE (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege)
> Issue: #2371
> Commit de referencia de `dev`: `bd6c5df`

## 1. Alcance, método y fuentes

ChuspaCalc es una aplicación de cálculo de ingeniería civil y eléctrica con cuatro superficies principales:

- **GUI de escritorio** construida con PySide6 (`app.py`, `ui/`).
- **CLI** (`cli.py`, `cli_interactivo.py`, `__main__.py`).
- **Servidor HTTP local** opcional para integraciones (`api/servidor_local.py`).
- **Entrada/salida de archivos**: CSV (`io/csv_parser.py`), exportadores JSON/LaTeX/Markdown (`io/exportador_*.py`) y configuración YAML (`config/loader.py`).

Este modelo evalúa esas superficies con STRIDE. Se revisaron de forma estática los archivos indicados en el issue y, como contexto, la GUI, la CLI, el registry de herramientas y las utilidades de escritura de archivos.

Fuentes utilizadas:

- Revisión estática de `src/chuspacalc/api/servidor_local.py`, `src/chuspacalc/io/csv_parser.py`, `src/chuspacalc/io/exportador_json.py`, `src/chuspacalc/io/exportador_latex.py`, `src/chuspacalc/io/exportador_markdown.py` y `src/chuspacalc/config/loader.py` en `dev` (`bd6c5df`).
- Revisión de seguridad ya existente del servidor local: `security/revisiones/api-local.md`.
- Casos de prueba de seguridad de entradas y CSV: `tests/casos/no-funcionales/seguridad/validacion-entradas-y-csv.md`.
- Contexto de GUI/CLI: `src/chuspacalc/app.py`, `src/chuspacalc/cli.py`, `src/chuspacalc/core/registry.py`, `src/chuspacalc/ui/` y `src/chuspacalc/utils/helpers.py`.

**Método:** análisis estático y revisión de los casos de prueba existentes. No se ejecutaron ataques nuevos contra una instancia real para este documento; las afirmaciones sobre el servidor que ya fueron medidas se remiten a `security/revisiones/api-local.md` y pueden variar si el código cambia.

**Fuera de alcance:** seguridad del sistema operativo, del intérprete de Python, de PySide6 o de PyYAML; seguridad de la red doméstica; acceso físico al equipo; y la corrección matemática de las herramientas de cálculo.

Los identificadores usados en este documento son:

- **A**: activo.
- **TB**: frontera de confianza.
- **S/T/R/I/D/E**: amenaza STRIDE.
- **M**: mitigación o control propuesto.

## 2. Inventario de activos

| ID | Activo | Descripción | Impacto si se compromete |
|----|--------|-------------|--------------------------|
| A1 | Parámetros y resultados de cálculo | Datos introducidos por la persona usuaria, fórmulas, resultados e historial | Cálculos alterados, información técnica o académica expuesta o pérdida de confianza |
| A2 | Configuración de usuario | `~/.config/chuspacalc/config.yaml` (hoy `font_scale`; puede crecer) | Cambio de comportamiento, corrupción de preferencias, exposición de configuración futura |
| A3 | Archivos CSV de entrada | CSV aportados por terceros o generados por otros sistemas | Datos corruptos, denegación de servicio o contenido malicioso para hojas de cálculo |
| A4 | Archivos exportados | JSON, Markdown, LaTeX y CSV generados por la aplicación | Fuga de datos, inyección de contenido al abrirlos con otras herramientas, pérdida de integridad |
| A5 | Servicio HTTP local | `POST /calcular/<herramienta>` en `localhost:8000` | Disponibilidad del equipo, exposición de parámetros y, cuando existan herramientas reales, ejecución no deseada |
| A6 | Código, módulos y dependencias | Paquete `chuspacalc`, módulos `herramienta_*`, PySide6, PyYAML, argcomplete y empaquetado | Ejecución de código no confiable o compromiso de la cadena de suministro |
| A7 | Sistema de archivos de la persona usuaria | Rutas elegidas para leer o escribir archivos | Sobrescritura, borrado o exposición de archivos fuera del área esperada |
| A8 | Historial, mensajes y logs | Historial de cálculos, diálogos de error y salida por `stderr` | Divulgación de rutas, datos de entrada o detalles internos |

No se identifican credenciales, tokens ni secretos persistidos por ChuspaCalc en esta versión. Si se incorporan en el futuro, deberán añadirse como activos de máxima confidencialidad.

## 3. Fronteras de confianza

| ID | Frontera | Qué cruza |
|----|----------|-----------|
| TB1 | Persona usuaria ↔ GUI | Parámetros de herramientas, rutas de archivos, selección de herramientas |
| TB2 | Persona usuaria ↔ CLI | Argumentos, subcomandos, rutas y salida JSON |
| TB3 | GUI/CLI ↔ registry y ejecución de herramientas | Nombres de herramientas, importación de módulos y ejecución de cálculos |
| TB4 | Aplicación ↔ sistema de archivos | Lectura de CSV/YAML y escritura de exportaciones/configuración |
| TB5 | Archivos externos ↔ parsers | CSV y YAML no confiables que entran a la aplicación |
| TB6 | Red local ↔ servidor HTTP | Peticiones HTTP, encabezados y cuerpos JSON |
| TB7 | Exportaciones ↔ consumidores externos | Hojas de cálculo, visores Markdown, compiladores LaTeX, navegadores u otras aplicaciones |
| TB8 | Archivo de configuración ↔ loader/saver | Contenido YAML leído y escrito por la aplicación |
| TB9 | Aplicación ↔ dependencias de terceros | PySide6, PyYAML, argcomplete, PyInstaller y sus cadenas de suministro |

```mermaid
flowchart LR
    U[Persona usuaria] -->|TB1: GUI| APP[ChuspaCalc]
    U -->|TB2: CLI| APP
    APP -->|TB3: registry / herramientas| CALC[Cálculo]
    APP <-->|TB4| FS[(Sistema de archivos)]
    EXT[CSV / YAML externos] -->|TB5| PARSE[Parsers]
    PARSE --> APP
    NET[Proceso local o navegador] -->|TB6: HTTP| SRV[Servidor local]
    SRV --> APP
    APP -->|TB4| OUT[Exportaciones]
    OUT -->|TB7| EXT2[Hoja de cálculo / visor / LaTeX]
    FS <-->|TB8| CFG[config.yaml]
    APP <-->|TB9| DEP[Dependencias]
```

## 4. Cobertura STRIDE por componente

La siguiente matriz resume qué categorías aplican a cada componente. Los detalles están en las secciones 5 y 6.

| Componente | S | T | R | I | D | E |
|------------|---|---|---|---|---|---|
| GUI | S4 | T2, T5 | R1 | I4 | D8 | E1, E3 |
| CLI | S4 | T2 | R1 | I4 | D8 | E1 |
| `servidor_local.py` | S1, S2, S3 | T8 | R2 | I1, I2 | D1, D2, D3, D4 | E5 |
| `csv_parser.py` | — | T1, T6 | R3 | I7 | D5 | E4 |
| `exportador_json.py` | — | T2, T7 | R3 | I3, I7 | D7 | — |
| `exportador_latex.py` | — | T3 | R3 | I3, I7 | D7 | E2 |
| `exportador_markdown.py` | — | T4 | R3 | I3, I7 | D7 | E3 |
| `config/loader.py` | — | T5 | R4 | I5 | D6 | — |
| Registry y dependencias | S4 | — | — | — | — | E1, E6 |

## 5. Amenazas STRIDE

### S — Spoofing (suplantación)

| ID | Amenaza | Activo | Frontera | Componente | Severidad |
|----|---------|--------|----------|------------|-----------|
| S1 | Cualquier proceso local puede invocar el servidor HTTP sin autenticación y hacerse pasar por un cliente legítimo; el servidor no distingue origen ni identidad | A5, A1 | TB6 | `servidor_local.py` | Media |
| S2 | El servidor no valida `Host` ni `Origin`; una página web maliciosa puede usar DNS rebinding para que el navegador envíe peticiones a `localhost` creyendo que habla con el dominio del atacante | A5, A1 | TB6 | `servidor_local.py` | Alta |
| S3 | El nombre de la herramienta se toma del resto de la ruta sin validar formato, sin separar la query string y sin comprobar el registro; hoy solo se refleja, pero al conectar herramientas reales podría usarse para buscar módulos o rutas no previstas | A5, A6 | TB6, TB3 | `servidor_local.py` | Media (latente) |
| S4 | El descubrimiento de herramientas importa automáticamente módulos `herramienta_*` y la CLI importa `chuspacalc.modulos.<herramienta>`; si un atacante local puede escribir en el paquete, en el entorno virtual o controlar `PYTHONPATH`, puede inyectar una herramienta falsa que se ejecute como código legítimo | A6 | TB3, TB9 | `core/registry.py`, `cli.py`, GUI | Alta (requiere escritura local) |

### T — Tampering (manipulación)

| ID | Amenaza | Activo | Frontera | Componente | Severidad |
|----|---------|--------|----------|------------|-----------|
| T1 | Celdas CSV que comienzan con `=`, `+`, `-`, `@`, tabulador o retorno de carro se conservan sin neutralizar; al exportarlas o abrirlas en una hoja de cálculo pueden interpretarse como fórmulas (CSV/formula injection) | A3, A4 | TB5, TB7 | `csv_parser.py`, salida CSV/genérica | Alta |
| T2 | Los exportadores aceptan rutas arbitrarias y `sobreescribir=True`; una ruta con `..` o absoluta puede sobrescribir archivos fuera del directorio esperado, incluida configuración del usuario | A4, A7 | TB4 | `exportador_json.py` y exportadores en general | Media/Alta |
| T3 | `exportador_latex.py` solo escapa `& % $ # _`; no escapa `\`, `{`, `}`, `~` ni `^`, y la fórmula se inserta sin escapar. Un valor o fórmula manipulada puede inyectar comandos LaTeX o romper el documento | A4 | TB7 | `exportador_latex.py` | Alta |
| T4 | `exportador_markdown.py` inserta `titulo`, `descripcion`, `unidad`, `resultado`, elementos de lista y el cuerpo de `exportar_codigo` sin neutralizar; un ` ``` ` dentro de `resultado` o `codigo` rompe el bloque y permite inyectar Markdown/HTML | A4 | TB7 | `exportador_markdown.py` | Media |
| T5 | `config/loader.py` escribe `config.yaml` truncando el archivo en sitio, sin escritura atómica ni bloqueo; una interrupción o dos procesos concurrentes pueden corromper la configuración. Además, un proceso local puede modificarla | A2 | TB8 | `config/loader.py` | Media/Baja |
| T6 | Si falla la decodificación UTF-8, `csv_parser.py` reintenta silenciosamente con Latin-1; el mismo archivo puede interpretarse con caracteres distintos según el entorno, alterando datos sin avisar | A3, A1 | TB5 | `csv_parser.py` | Baja |
| T7 | La comprobación `os.path.exists()` seguida de `open()` en los exportadores es vulnerable a condiciones de carrera y enlaces simbólicos: entre ambas operaciones la ruta puede cambiar y escribirse en otro archivo | A7, A4 | TB4 | `exportador_json.py` y utilidades de escritura | Baja |
| T8 | El servidor acepta cualquier JSON como `parametros` y lo refleja sin validar que sea un objeto con los parámetros esperados por la herramienta; cuando se conecten herramientas reales, tipos inesperados podrían alterar su comportamiento | A1, A5 | TB6 | `servidor_local.py` | Media (latente) |

### R — Repudiation (repudio)

| ID | Amenaza | Activo | Frontera | Componente | Severidad |
|----|---------|--------|----------|------------|-----------|
| R1 | No existe bitácora de auditoría de cálculos, importaciones y exportaciones; no se puede reconstruir quién hizo qué ni cuándo | A1, A4 | TB1, TB4 | GUI, CLI, exportadores | Baja |
| R2 | El servidor HTTP no registra peticiones, respuestas ni errores con datos suficientes para reconstruir un abuso; un proceso local puede atacarlo sin dejar traza útil | A5 | TB6 | `servidor_local.py` | Media/Baja |
| R3 | Los archivos exportados no incluyen metadatos de origen (herramienta, versión, fecha, parámetros); no se puede verificar su procedencia ni detectar una modificación posterior | A4 | TB7 | Exportadores | Baja |
| R4 | Los cambios de configuración de usuario no se registran; un cambio de comportamiento o una corrupción de `config.yaml` no deja rastro | A2 | TB8 | `config/loader.py` | Baja |

### I — Information disclosure (divulgación de información)

| ID | Amenaza | Activo | Frontera | Componente | Severidad |
|----|---------|--------|----------|------------|-----------|
| I1 | El servidor devuelve en la respuesta el nombre de la herramienta y **todos** los parámetros recibidos; si se combina con DNS rebinding, con un binding en `0.0.0.0` o con procesos locales, se exponen datos de entrada | A1 | TB6 | `servidor_local.py` | Media |
| I2 | El banner HTTP y los tracebacks revelan la versión de Python, rutas locales y detalles internos del servidor; las respuestas de error no tienen cuerpo JSON controlado | A6, A8 | TB6 | `servidor_local.py` | Baja |
| I3 | Las exportaciones y `config.yaml` se crean con los permisos por defecto del `umask`; en un equipo compartido pueden quedar legibles para otras cuentas | A4, A2 | TB4 | Exportadores, `config/loader.py` | Media |
| I4 | Los diálogos y mensajes de error de GUI/CLI muestran el texto original de excepciones, incluidos rutas y detalles internos; no hay redacción centralizada | A8 | TB1, TB2 | GUI, CLI | Baja |
| I5 | Los errores de PyYAML pueden incluir fragmentos del archivo de configuración; si en el futuro contiene datos sensibles, esos fragmentos podrían aparecer en la consola o en un diálogo | A2, A8 | TB8 | `config/loader.py` | Baja (latente) |
| I6 | Los logs de la aplicación se escriben en `stderr` sin una política de redacción; mensajes de excepción pueden incluir datos de entrada o rutas | A8 | TB1, TB2 | `utils/logging_config.py`, GUI/CLI | Baja |
| I7 | Las exportaciones contienen por diseño los parámetros y resultados del cálculo; no hay advertencia ni clasificación antes de escribir el archivo | A4, A1 | TB7 | Exportadores | Baja |

### D — Denial of service (denegación de servicio)

| ID | Amenaza | Activo | Frontera | Componente | Severidad |
|----|---------|--------|----------|------------|-----------|
| D1 | El servidor no limita el tamaño de `Content-Length`; un cuerpo enorme se lee y se copia varias veces en memoria, lo que puede agotar la RAM del equipo | A5, A1 | TB6 | `servidor_local.py` | Alta |
| D2 | El servidor no define `timeout` y usa `HTTPServer` de un solo hilo; una conexión lenta o incompleta (slowloris) bloquea a todos los clientes | A5 | TB6 | `servidor_local.py` | Alta |
| D3 | `Content-Length` inválido o negativo no se valida: `int()` lanza `ValueError` sin capturar y `read(-1)` puede bloquearse hasta que el cliente cierre la conexión | A5 | TB6 | `servidor_local.py` | Media/Alta |
| D4 | JSON con anidamiento profundo, enteros gigantes o bytes no UTF-8 provocan `RecursionError`, `ValueError` o `UnicodeDecodeError`; solo se captura `JSONDecodeError`, por lo que la conexión se cierra sin respuesta y se imprime un traceback | A5 | TB6 | `servidor_local.py` | Media |
| D5 | `csv_parser.py` materializa el archivo completo en memoria (`list(reader)` o lista de diccionarios) sin límites de tamaño, filas, columnas ni longitud de campo; un CSV enorme o patológico puede agotar memoria o CPU | A3, A1 | TB5 | `csv_parser.py` | Alta/Media |
| D6 | `yaml.safe_load` no tiene límite de tamaño, profundidad ni de expansión de alias/anchors; un YAML enorme o con “billion laughs” puede consumir memoria o CPU | A2, A1 | TB8 | `config/loader.py` | Media |
| D7 | Los exportadores construyen la salida completa en memoria (`json.dumps`, concatenación de Markdown, listas de líneas LaTeX) sin límite de tamaño; datos muy grandes pueden agotar memoria | A4, A1 | TB4 | Exportadores | Media/Baja |
| D8 | El parser CSV y varias operaciones de exportación se ejecutan de forma síncrona; un archivo grande puede congelar la GUI aunque exista un helper de progreso para algunas herramientas | A5, A1 | TB1 | GUI, `csv_parser.py` | Media/Baja |

### E — Elevation of privilege (elevación de privilegios)

| ID | Amenaza | Activo | Frontera | Componente | Severidad |
|----|---------|--------|----------|------------|-----------|
| E1 | La importación dinámica de módulos `herramienta_*` y de `chuspacalc.modulos.<herramienta>` ejecuta código del paquete; un atacante con escritura en el paquete, el entorno virtual o `PYTHONPATH` obtiene ejecución de código con los privilegios de la persona usuaria | A6, A7 | TB3, TB9 | `core/registry.py`, `cli.py`, GUI | Alta (requiere escritura local) |
| E2 | La inyección LaTeX de T3 puede escalar a ejecución de comandos si el archivo `.tex` se compila con `\write18` o shell escape habilitado, o si se permite `\input` de archivos locales | A4, A7 | TB7 | `exportador_latex.py` | Alta (depende del compilador) |
| E3 | La inyección Markdown/HTML de T4 puede escalar a XSS o ejecución de JavaScript si el documento se renderiza en un visor o portal que permite HTML/JS sin sanear | A4 | TB7 | `exportador_markdown.py` | Media |
| E4 | La inyección de fórmulas CSV de T1 puede escalar a ejecución de macros o DDE cuando el archivo se abre en una hoja de cálculo con macros habilitadas | A3, A4 | TB7 | `csv_parser.py` y salida CSV | Alta (depende del cliente) |
| E5 | `iniciar_servidor()` acepta cualquier `host`; con `0.0.0.0` el servicio sin autenticación queda expuesto a la red local y, cuando existan herramientas con efectos, un tercero podría ejecutar operaciones | A5 | TB6 | `servidor_local.py` | Media |
| E6 | Una dependencia comprometida o vulnerable (PySide6, PyYAML, argcomplete, PyInstaller) se ejecuta con los privilegios de la aplicación | A6 | TB9 | Dependencias | Media |
| E7 | La escritura arbitraria de T2 puede sobrescribir archivos de configuración, scripts de inicio o documentos de la persona usuaria si se elige una ruta sensible; el impacto final depende de qué archivo se sobrescriba | A7, A4 | TB4 | Exportadores | Media |

**Control ya presente frente a la deserialización YAML:** `config/loader.py` usa `yaml.safe_load`, que no construye objetos Python arbitrarios. Esto evita la deserialización insegura clásica de `yaml.load`; no elimina los riesgos de tamaño, alias o corrupción (T5/D6).

## 6. Análisis por componente

### 6.1 `servidor_local.py`

**Qué hace:** expone `POST /calcular/<herramienta>`. Lee `Content-Length`, interpreta el cuerpo como JSON UTF-8 y responde con `herramienta`, `parametros` y `resultado: null`. Por defecto escucha en `localhost:8000`; el servidor está desactivado hasta que se inicia explícitamente.

**Controles actuales:** binding por defecto en `localhost` (línea 74); solo atiende rutas que empiezan con `/calcular/` (línea 45); devuelve 404 para otras rutas; captura `json.JSONDecodeError` y devuelve 400 (línea 69); no añade cabeceras CORS.

**Brechas principales:**

- Sin límite de tamaño, timeout, concurrencia ni validación de `Content-Length` (líneas 50-51; D1-D3).
- Solo captura `JSONDecodeError`; `ValueError`, `RecursionError`, `UnicodeDecodeError` y `MemoryError` quedan fuera (línea 69; D4).
- No valida `Host`, `Origin`, `Content-Type` ni el método más allá de `do_POST`; no hay autenticación (S1, S2, E5).
- El nombre de herramienta se obtiene con `self.path.replace(...)` y no se valida ni se separa de la query string (línea 57; S3).
- Devuelve todos los parámetros y el nombre de la herramienta (líneas 56-59; I1).
- No define cabeceras de endurecimiento ni oculta el banner `Server` (I2).
- `iniciar_servidor(host=...)` no restringe el host a loopback (línea 88; E5).

**Referencias:** `security/revisiones/api-local.md` documenta mediciones de consumo de memoria, slowloris, `Content-Length` inválido y binding en `0.0.0.0`. Este modelo reutiliza esos hallazgos y los integra con el resto de la aplicación.

### 6.2 `csv_parser.py`

**Qué hace:** lee CSV con `csv.reader(strict=True)`, valida encabezados no vacíos y no duplicados, exige un delimitador de un carácter distinto de salto de línea/NUL, valida el ancho de cada fila cuando hay encabezados y devuelve una lista de diccionarios o de listas. Si falla UTF-8, reintenta con Latin-1.

**Controles actuales:** validación de tipos de `has_header`, `delimiter` y `encoding`; rechazo de encabezados vacíos/duplicados (líneas 7-16); validación de ancho de fila (líneas 36-40); uso de `strict=True` para comillas mal formadas; traducción de `csv.Error` a `ValueError` (líneas 43-46).

**Brechas principales:**

- Carga todo el archivo en memoria y no impone límites de tamaño, filas, columnas ni longitud de campo (D5).
- No neutraliza valores que comienzan con caracteres de fórmula; el parser no los ejecuta, pero los conserva para cualquier exportación o uso posterior (T1; el riesgo se materializa en TB7).
- El fallback silencioso a Latin-1 puede cambiar la interpretación de los datos (T6).
- Acepta una ruta arbitraria; es una capacidad esperada para una herramienta local, pero debe considerarse al exponer el parser a entradas no confiables.
- Los mensajes de error incluyen nombres de encabezados y números de fila; no exponen el contenido completo, pero deben revisarse si se registran (I4).

**Nota sobre CSV de salida:** en `dev` no existe un `exportador_csv.py` dedicado. `io/plantilla_exportacion.py` declara `csv` entre los formatos válidos y `utils/helpers.py::exportar_a_archivo` escribe texto sin neutralizar fórmulas. Por eso T1/E4 aplica a cualquier flujo que exporte CSV o que copie los valores a una hoja de cálculo.

### 6.3 `exportador_json.py`

**Qué hace:** valida que el resultado sea `dict` o `list`, que la ruta sea texto no vacío, serializa con `json.dumps(..., ensure_ascii=False)`, crea el directorio si falta y escribe el archivo. Por defecto no sobrescribe (`sobreescribir=False`).

**Controles actuales:** validación de tipos (líneas 31-37, 85-90, 108-113); error controlado si los datos no son serializables (líneas 55-60); `FileExistsError` si el archivo existe y no se permite sobrescribir (líneas 52-53); creación de directorios controlada (líneas 62-64).

**Brechas principales:**

- No restringe la ruta a un directorio permitido; acepta `..` y rutas absolutas, y con `sobreescribir=True` puede reemplazar archivos existentes (T2, E7).
- `os.path.exists()` + `open()` no protege contra enlaces simbólicos ni condiciones de carrera (T7).
- Crea archivos con los permisos por defecto del sistema (I3).
- Construye todo el JSON en memoria y no limita su tamaño (D7).
- No añade metadatos de origen ni una advertencia sobre datos sensibles (R3, I7).

### 6.4 `exportador_latex.py`

**Qué hace:** genera una tabla LaTeX a partir de parámetros y un resultado; valida que los valores sean texto o números finitos, rechaza `None`, booleanos y no finitos; permite una fórmula LaTeX opcional que se inserta sin escapar.

**Controles actuales:** validación de tipos y de números finitos (líneas 38-60); escape de `& % $ # _` (líneas 13-19); validación de `Mapping` y de que `formula` sea texto o `None` (líneas 95-102).

**Brechas principales:**

- `escapar_latex` no escapa `\`, `{`, `}`, `~`, `^` ni otros caracteres de control; un valor puede inyectar comandos LaTeX (T3, E2).
- La `formula` se inserta deliberadamente sin escapar (líneas 79-80 y 128-135); es una decisión de diseño que traslada toda la confianza al llamador y al consumidor del `.tex`.
- No limita la longitud de los valores ni el número de filas; la salida completa se acumula en memoria (D7).
- No neutraliza saltos de línea ni caracteres que rompan la estructura de la tabla.
- No añade metadatos de origen (R3).

### 6.5 `exportador_markdown.py`

**Qué hace:** genera Markdown para resultados, tablas, bloques de código y listas. En tablas escapa `|` y reemplaza saltos de línea por espacios; en bloques de código valida que el lenguaje no contenga backticks ni saltos de línea.

**Controles actuales:** validación de tipos y secuencias (líneas 11-18); escape de celdas de tabla (líneas 21-29); validación de encabezados y ancho de filas (líneas 109-119); validación del lenguaje de código (líneas 155-159).

**Brechas principales:**

- `titulo`, `descripcion`, `unidad`, `resultado`, los elementos de lista y el cuerpo de `codigo` se insertan sin neutralizar (líneas 66, 79, 82-84, 161, 195-197).
- Un ` ``` ` dentro de `resultado` o `codigo` puede cerrar el bloque y permitir inyección de Markdown/HTML (T4, E3).
- No escapa HTML ni entidades; un visor que permita HTML podría ejecutar contenido inyectado.
- No limita longitudes ni cantidad de elementos; la salida se construye por concatenación en memoria (D7).
- No añade metadatos de origen (R3).

### 6.6 `config/loader.py`

**Qué hace:** carga YAML con `yaml.safe_load`, exige que la raíz sea un diccionario, lee `font_scale` con una lista blanca (`1.0`, `1.25`, `1.5`) y guarda la escala truncando `~/.config/chuspacalc/config.yaml` en sitio.

**Controles actuales:** `safe_load` evita la construcción de objetos Python arbitrarios; comprobación de raíz `dict` (líneas 58-62); lista blanca de escalas (líneas 81-83); valores por defecto si el archivo no existe o es inválido (líneas 74-85); `ValueError` para escalas no permitidas (líneas 98-101).

**Brechas principales:**

- Sin límites de tamaño, profundidad ni expansión de alias/anchors (D6).
- `save_font_scale` abre el archivo en modo `"w"`, lo trunca y escribe sin operación atómica ni bloqueo; una interrupción o concurrencia puede corromperlo (T5).
- Crea el directorio y el archivo con permisos por defecto (I3).
- Los errores de PyYAML pueden incluir fragmentos del contenido (I5).
- `load(path)` acepta una ruta arbitraria si se usa como biblioteca; la GUI usa la ruta fija de configuración. Es una capacidad local que debe tenerse en cuenta al exponer el módulo.

### 6.7 GUI, CLI y registry

**GUI (`app.py`, `ui/`):** construye menús dinámicos a partir del registry, carga herramientas por clase y muestra errores con el texto de la excepción (I4). El historial y los diálogos manejan datos de cálculo (A1). La GUI puede congelarse si una operación de CSV/exportación es grande (D8). La selección de una herramienta confía en el registry (S4/E1).

**CLI (`cli.py`, `cli_interactivo.py`):** valida la versión de Python y la presencia de PySide6, descubre herramientas, importa `chuspacalc.modulos.<herramienta>` y permite salida `--json`. La importación dinámica es la misma superficie S4/E1; los argumentos y la salida pueden contener datos de cálculo que terminan en la terminal (I4/R1). El modo interactivo no es un límite de seguridad: los tipos se validan, pero la confianza sigue puesta en las herramientas.

**Registry (`core/registry.py`):** recorre `pkgutil.walk_packages` y usa `importlib.import_module` para todo módulo cuyo nombre empiece con `herramienta_`. No verifica firma, hash ni ruta absoluta; si el árbol de instalación o `PYTHONPATH` es escribible por un atacante, se ejecuta código (S4/E1). La caché evita reimportaciones, pero no cambia el modelo de confianza.

### 6.8 Exportadores y consumidores externos (TB7)

Los exportadores generan contenido para **otras** aplicaciones. La seguridad de la aplicación termina en el archivo, pero el impacto continúa cuando ese archivo se abre:

- **CSV** → hoja de cálculo: fórmulas, macros y DDE (T1/E4).
- **LaTeX** → compilador: comandos, `\input`, `\write18` si hay shell escape (T3/E2).
- **Markdown** → visor o portal: HTML/JS si el renderizador lo permite (T4/E3).
- **JSON** → otras herramientas: estructura y tamaño; no hay ejecución directa, pero puede contener datos sensibles (I7, D7).

La mitigación correcta no es solo “escapar” en el exportador: también hay que documentar el supuesto de que el archivo se abre en un consumidor seguro y ofrecer un modo seguro por defecto.

## 7. Riesgos priorizados y controles propuestos

Severidad: **Alta / Media / Baja**. Prioridad 1 es lo más urgente. El “Estado actual” se refiere al código de `dev` en el commit de referencia.

| Prioridad | ID | Amenaza(s) | Componente | Control propuesto | Severidad | Estado actual |
|-----------|----|-----------|------------|-------------------|-----------|---------------|
| 1 | M1 | D1, D2, D3, D4 | `servidor_local.py` | Limitar el cuerpo (por ejemplo 1 MiB) y responder 413; validar `Content-Length` entero/no negativo y responder 400; definir `timeout` (por ejemplo 10 s) y responder 408; usar `ThreadingHTTPServer` con límite de conexiones; capturar `ValueError`, `RecursionError` y `UnicodeDecodeError` y responder 400 sin traceback | Alta | Parcial: solo `JSONDecodeError` → 400; sin límites ni timeout |
| 1 | M2 | S1, S2, S3, E5 | `servidor_local.py` | Fijar el binding a loopback (`127.0.0.1`/`::1`) y rechazar otros hosts; validar `Host` contra una lista permitida (403); exigir `Content-Type: application/json` (415); no habilitar CORS; si se necesita acceso remoto, exigir autenticación y TLS | Alta | Parcial: el valor por defecto es `localhost`, pero no se valida el host ni las cabeceras |
| 1 | M3 | T1, E4 | `csv_parser.py` y salida CSV | Neutralizar en la exportación las celdas que empiecen con `=`, `+`, `-`, `@`, tabulador o `\r` (por ejemplo prefijando `'`), sin alterar números; advertir al abrir CSV en hojas de cálculo; conservar el valor original solo en el parser, no en la salida segura | Alta | No implementado |
| 1 | M4 | T3, E2 | `exportador_latex.py` | Escapar `\`, `{`, `}`, `~`, `^` y saltos de línea además de los caracteres actuales; tratar `formula` como entrada no confiable o exigir una opción explícita “fórmula confiable”; documentar que el `.tex` debe compilarse sin shell escape | Alta | Parcial: escapa `& % $ # _`; `formula` se inserta sin escapar |
| 2 | M5 | T2, T7, E7 | Exportadores y utilidades de escritura | Resolver la ruta canónica (`Path.resolve`), restringirla a un directorio base autorizado o pedir confirmación explícita para rutas externas; no seguir enlaces simbólicos; escribir de forma atómica y con permisos restrictivos | Media/Alta | Parcial: `sobreescribir=False` por defecto, pero no hay restricción de ruta ni protección de symlinks |
| 2 | M6 | D5, D6, D7 | `csv_parser.py`, `config/loader.py`, exportadores | Definir máximos de tamaño de archivo, filas, columnas, longitud de campo, profundidad YAML y expansión de alias; leer CSV por streaming; limitar la salida de los exportadores; mostrar progreso/cancelación | Alta/Media | No implementado |
| 2 | M7 | T4, E3 | `exportador_markdown.py` | Neutralizar o rechazar ` ``` ` en `resultado`/`codigo`; escapar HTML y caracteres de control en títulos, descripciones, unidades y listas; ofrecer un modo “Markdown seguro” por defecto | Media | Parcial: escapa celdas de tabla y valida el lenguaje de código |
| 2 | M8 | I1, I2 | `servidor_local.py` | No devolver los parámetros completos ni el nombre sin validar; usar mensajes de error JSON genéricos; ocultar `Server`/versión de Python; añadir `X-Content-Type-Options: nosniff`, `Cache-Control: no-store` y `Content-Length` | Media | Parcial: devuelve `Content-Type: application/json`; sin cabeceras de endurecimiento y con eco de parámetros |
| 2 | M9 | I3, T5 | Exportadores, `config/loader.py` | Crear archivos con permisos `600` y directorios `700`; escribir `config.yaml` en un archivo temporal y reemplazarlo con `os.replace`; validar que no sea un symlink | Media | No implementado |
| 2 | M10 | S3 | `servidor_local.py` | Separar ruta y query con `urlsplit`; exigir exactamente `/calcular/<nombre>`; validar el nombre con una expresión regular estricta y comprobar que exista en el registro; responder 404 en otro caso | Media (latente) | No implementado |
| 2 | M11 | S4, E1, E6 | Registry, CLI, dependencias | Limitar la importación a rutas conocidas y no escribibles; verificar hashes/firmas del paquete; fijar y auditar dependencias; documentar que `PYTHONPATH` y el entorno virtual son parte de la base de confianza | Alta (requiere escritura local) | Parcial: solo se importan módulos del paquete, sin verificación de integridad |
| 3 | M12 | T6 | `csv_parser.py` | No reinterpretar silenciosamente con Latin-1: fallar con un error claro o exigir una opción explícita `encoding_fallback="latin-1"`; registrar la codificación usada | Baja | No implementado: el fallback es automático |
| 3 | M13 | R1, R2, R3 | GUI, CLI, servidor, exportadores | Añadir un registro local de cálculos, importaciones, exportaciones y peticiones HTTP con fecha, herramienta, ruta y resultado, sin datos sensibles; incluir metadatos de origen en las exportaciones | Baja/Media | No implementado |
| 3 | M14 | I4, I5, I6 | GUI, CLI, `config/loader.py`, logging | Centralizar el tratamiento de errores: mensaje genérico al usuario, detalle solo en un log local con redacción de rutas y datos; no imprimir tracebacks en el servidor; sanear los errores de PyYAML | Baja | Parcial: hay capturas puntuales, pero se muestran textos originales y tracebacks |
| 3 | M15 | D8 | GUI, `csv_parser.py` | Ejecutar CSV y exportaciones grandes en un hilo de trabajo con progreso y cancelación, sin bloquear el hilo de la GUI; reutilizar `ejecutar_con_progreso_ui` donde corresponda | Media/Baja | Parcial: existe el helper, pero no todas las rutas lo usan |

## 8. Supuestos y riesgos residuales

- El equipo es de uso personal y la cuenta del sistema operativo no está comprometida; un atacante con escritura en el paquete, el entorno virtual o `PYTHONPATH` ya tiene ejecución de código y el riesgo S4/E1 deja de ser prevenible desde la aplicación.
- El servidor HTTP está desactivado por defecto y, si se inicia, se asume que escucha solo en loopback. Un binding explícito a `0.0.0.0` elimina esa suposición.
- La aplicación no almacena credenciales en esta versión. `config.yaml` solo contiene preferencias; si se añaden secretos, hay que revisar I3/I5 y la política de permisos.
- Las exportaciones se abren en herramientas externas. La seguridad del visor, de la hoja de cálculo o del compilador LaTeX no está bajo control de ChuspaCalc; por eso los controles M3/M4/M7 reducen el contenido peligroso, pero no garantizan que un consumidor inseguro sea seguro.
- La inyección de fórmulas CSV y la inyección LaTeX dependen de que la persona usuaria abra el archivo en un cliente vulnerable o compile con opciones peligrosas. El riesgo es real, pero su explotación no ocurre solo por generar el archivo.
- La escritura en rutas elegidas por la persona usuaria es una funcionalidad esperada; el riesgo residual es que se elija una ruta sensible o que una biblioteca llamadora la construya con datos no confiables.
- El análisis es estático. No se midió el comportamiento exacto de PyYAML frente a alias, ni el de todas las versiones de hojas de cálculo, visores Markdown o motores LaTeX.

## 9. Limitaciones y verificación pendiente

- No se ejecutaron pruebas dinámicas nuevas para este modelo; los hallazgos del servidor se apoyan en `security/revisiones/api-local.md` y los casos de `tests/casos/no-funcionales/seguridad/validacion-entradas-y-csv.md`.
- No se verificó el comportamiento en Windows ni macOS: permisos, rutas, `umask`, enlaces simbólicos y disponibilidad de compiladores pueden cambiar el impacto.
- No se verificó el comportamiento de PyInstaller ni del empaquetado: una instalación congelada puede cambiar la ubicación de los módulos y la superficie de S4/E1.
- No se verificó si las herramientas de exportación se conectan ya a la GUI; el análisis cubre los módulos de `io/` y el flujo genérico de escritura.
- No existe un `exportador_csv.py` dedicado en `dev`; si se añade, debe aplicar M3 y M5 desde su diseño.
- Los números de línea son los del commit `bd6c5df` y pueden cambiar con refactorizaciones posteriores.

## 10. Próximos pasos

1. Abrir issues de prioridad 1 para M1 (límites y timeout del servidor), M2 (binding y cabeceras), M3 (neutralización de fórmulas CSV) y M4 (escape LaTeX).
2. Continuar con M5 a M11, en especial la restricción de rutas de exportación y la validación del nombre de herramienta.
3. Añadir pruebas negativas automatizadas para: cuerpo HTTP enorme, `Content-Length` inválido/negativo, JSON profundo, CSV con fórmulas, YAML con alias, LaTeX con `\write18` y Markdown con fences.
4. Revisar este modelo cuando se conecten herramientas reales al servidor o cuando `config.yaml` incorpore nuevos campos.
