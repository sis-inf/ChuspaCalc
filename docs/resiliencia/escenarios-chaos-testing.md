# Escenarios de Chaos Testing

## Objetivo

Este documento define pruebas controladas para comprobar cómo ChuspaCalc se comporta ante fallos del entorno. Las pruebas deben ejecutarse localmente, sin afectar archivos personales ni datos reales.

> Ejecuta los comandos desde la raíz del repositorio y conserva abierta la misma terminal de PowerShell hasta completar la restauración de cada prueba. Los escenarios que modifican la configuración guardan primero una copia para poder recuperarla.

## Alcance y reglas generales

Los escenarios cubren configuración YAML, permisos de archivos, entorno gráfico, exportación, archivos CSV, servidor HTTP local y escala de fuente.

Antes de empezar:

```powershell
git rev-parse HEAD
python --version
```

Si el proyecto utiliza un entorno virtual, actívalo antes de ejecutar los comandos. Después de cada escenario, realiza los pasos de restauración indicados.

## 1. Configuración YAML corrupta

**Módulo relacionado:** `src/chuspacalc/config/loader.py`, funciones `load()` y `load_font_scale()`.

**Inyección del fallo:**

El comando guarda una copia de la configuración si ya existe. Si la copia de seguridad indicada ya existe, detente y no la sobrescribas.

```powershell
$configDir = Join-Path $env:USERPROFILE ".config\chuspacalc"
New-Item -ItemType Directory -Force $configDir | Out-Null
$config = Join-Path $configDir "config.yaml"
$backup = Join-Path $env:TEMP "chuspacalc-chaos-s1-config.yaml"
$hadConfig = Test-Path $config

if (Test-Path $backup) {
    throw "Ya existe una copia de seguridad: $backup. Consérvala y elige otro nombre antes de continuar."
}
if ($hadConfig) {
    Copy-Item $config $backup
}

Set-Content $config "font_scale: ["
```

**Comportamiento esperado:**

- `load()` rechaza el YAML malformado.
- `load_font_scale()` captura el error de YAML y devuelve la escala predeterminada `1.0`.

**Verificación:**

```powershell
python -c "from chuspacalc.config.loader import load_font_scale; print(load_font_scale())"
```

Debe mostrarse:

```text
1.0
```

**Restauración:**

```powershell
if ($hadConfig) {
    Copy-Item $backup $config -Force
    Remove-Item $backup -Force
} else {
    Remove-Item $config -Force -ErrorAction SilentlyContinue
}
```

## 2. Configuración YAML con raíz incorrecta

**Módulo relacionado:** `src/chuspacalc/config/loader.py`.

**Inyección del fallo:**

El comando guarda una copia de la configuración si ya existe. Si la copia de seguridad indicada ya existe, detente y no la sobrescribas.

```powershell
$configDir = Join-Path $env:USERPROFILE ".config\chuspacalc"
New-Item -ItemType Directory -Force $configDir | Out-Null
$config = Join-Path $configDir "config.yaml"
$backup = Join-Path $env:TEMP "chuspacalc-chaos-s2-config.yaml"
$hadConfig = Test-Path $config

if (Test-Path $backup) {
    throw "Ya existe una copia de seguridad: $backup. Consérvala y elige otro nombre antes de continuar."
}
if ($hadConfig) {
    Copy-Item $config $backup
}

Set-Content $config "- 1.0`n- 1.25"
```

**Comportamiento esperado:**

- `load()` rechaza el contenido porque su raíz es una lista y no un diccionario.
- `load_font_scale()` devuelve la escala predeterminada `1.0`.

**Verificación:**

```powershell
python -c "from chuspacalc.config.loader import load_font_scale; print(load_font_scale())"
```

Debe mostrarse:

```text
1.0
```

**Restauración:**

```powershell
if ($hadConfig) {
    Copy-Item $backup $config -Force
    Remove-Item $backup -Force
} else {
    Remove-Item $config -Force -ErrorAction SilentlyContinue
}
```

## 3. Archivo de configuración protegido contra escritura

**Módulo relacionado:** `src/chuspacalc/config/loader.py`, función `save_font_scale()`.

**Inyección del fallo:**

El comando guarda una copia de la configuración si ya existe. Si la copia de seguridad indicada ya existe, detente y no la sobrescribas.

```powershell
$configDir = Join-Path $env:USERPROFILE ".config\chuspacalc"
New-Item -ItemType Directory -Force $configDir | Out-Null
$config = Join-Path $configDir "config.yaml"
$backup = Join-Path $env:TEMP "chuspacalc-chaos-s3-config.yaml"
$hadConfig = Test-Path $config

if (Test-Path $backup) {
    throw "Ya existe una copia de seguridad: $backup. Consérvala y elige otro nombre antes de continuar."
}
if ($hadConfig) {
    Copy-Item $config $backup
}

Set-Content $config "font_scale: 1.0"
Set-ItemProperty $config -Name IsReadOnly -Value $true
```

**Comportamiento esperado:**

- `save_font_scale(1.25)` intenta abrir el archivo para escribir.
- Si Windows deniega la escritura por el atributo de solo lectura, la llamada falla con un error de acceso o permisos.
- La operación no debe presentarse como guardada correctamente.

**Verificación:**

```powershell
python -c "from chuspacalc.config.loader import save_font_scale; save_font_scale(1.25)"
```

La prueba es válida si la llamada falla por permisos. Si la escritura se completa, el entorno no impidió la escritura y la prueba no es concluyente.

**Restauración:**

Quita primero el atributo de solo lectura y restaura la copia original, si existía:

```powershell
Set-ItemProperty $config -Name IsReadOnly -Value $false -ErrorAction SilentlyContinue

if ($hadConfig) {
    Copy-Item $backup $config -Force
    Remove-Item $backup -Force
} else {
    Remove-Item $config -Force -ErrorAction SilentlyContinue
}
```

## 4. Historial de cálculos en memoria

**Módulo relacionado:** `src/chuspacalc/core/historial.py`.

**Comportamiento real:** el historial funciona en memoria; mantiene como máximo 20 entradas y no escribe en archivos.

**Inyección y verificación:**

```powershell
python -c "from chuspacalc.core.historial import Historial; h=Historial(); h.agregar_calculo('prueba', {'x': 1}, {'y': 2}); print(h.obtener_ultimo())"
```

Debe mostrarse la entrada recién agregada. Para comprobar el límite:

```powershell
python -c "from chuspacalc.core.historial import Historial; h=Historial(); [(h.agregar_calculo(str(i), {'i': i}, {'resultado': i})) for i in range(25)]; print(len(h.obtener_historial()))"
```

Debe mostrarse:

```text
20
```

**Restauración:**

No se modifican archivos. La instancia de historial de la prueba es temporal y desaparece al terminar el proceso de Python.

## 5. Plataforma Qt inválida

**Módulo relacionado:** `src/chuspacalc/app.py`.

**Inyección del fallo:**

```powershell
$plataformaAnterior = $env:QT_QPA_PLATFORM
$teniaPlataforma = Test-Path Env:QT_QPA_PLATFORM

$env:QT_QPA_PLATFORM = "plataforma-inexistente"
python -m chuspacalc.app
```

**Comportamiento esperado:**

- Qt no puede iniciar con una plataforma inexistente.
- La aplicación termina con un error relacionado con la plataforma no disponible.
- No se debe mostrar la aplicación como iniciada correctamente.

**Verificación:**

Observa la salida de la terminal. La prueba se limita a verificar el error de inicio de Qt; no asume que se muestre un diálogo si la plataforma gráfica no puede iniciarse.

**Restauración:**

```powershell
if ($teniaPlataforma) {
    $env:QT_QPA_PLATFORM = $plataformaAnterior
} else {
    Remove-Item Env:QT_QPA_PLATFORM -ErrorAction SilentlyContinue
}
```

## 6. Fallo en la capa de escritura de exportaciones

**Módulo relacionado:** `src/chuspacalc/utils/helpers.py`, función `exportar_a_archivo()`.

Los exportadores Markdown y LaTeX generan texto; la escritura se realiza por separado. Esta prueba invoca la función real de escritura de ChuspaCalc y usa un directorio temporal como destino de archivo.

**Inyección del fallo:**

```powershell
$destino = Join-Path $env:TEMP "chuspacalc-chaos-destino"
New-Item -ItemType Directory -Force $destino | Out-Null

python -c "from chuspacalc.utils.helpers import exportar_a_archivo; exportar_a_archivo('contenido de prueba', r'$destino')"
```

**Comportamiento esperado:**

- `exportar_a_archivo()` intenta abrir el directorio como si fuera un archivo.
- La escritura falla con una excepción `OSError` o una excepción derivada, como `IsADirectoryError` o `PermissionError`.
- La aplicación no debe informar que el archivo se exportó correctamente.

**Verificación:**

Observa la excepción producida por el comando anterior. Esta prueba verifica la capa de escritura real, no solo la generación de contenido Markdown.

**Restauración:**

```powershell
Remove-Item $destino -Recurse -Force -ErrorAction SilentlyContinue
```

## 7. CSV malformado de exactamente 10 MiB

**Módulo relacionado:** `src/chuspacalc/io/csv_parser.py`.

**Inyección del fallo:**

El archivo se crea fuera del repositorio, mide exactamente 10 MiB y termina con una fila que tiene más campos que el encabezado.

```powershell
$ruta = Join-Path $env:TEMP "chuspacalc-chaos.csv"

@'
import pathlib
import sys

ruta = pathlib.Path(sys.argv[1])
objetivo = 10 * 1024 * 1024
datos = bytearray(b"a,b\n")
fila_valida = b"1,x\n"
fila_malformada = b"1,2,3\n"

while len(datos) + len(fila_valida) + len(fila_malformada) <= objetivo:
    datos.extend(fila_valida)

restante = objetivo - len(datos) - len(fila_malformada)
if restante < 4:
    raise RuntimeError("No se pudo completar el tamaño solicitado")

datos.extend(b"1," + b"x" * (restante - 3) + b"\n")
datos.extend(fila_malformada)
ruta.write_bytes(datos)

print(f"Tamaño creado: {ruta.stat().st_size} bytes")
print(f"Tamaño esperado: {objetivo} bytes")
'@ | python - $ruta
```

Comprueba que ambos tamaños sean `10485760` bytes.

**Comportamiento esperado:**

- El parser lee las filas con encabezado y valida su cantidad de campos.
- La última fila contiene tres campos, aunque el encabezado tiene dos.
- `parse_csv()` eleva `ValueError` indicando la fila problemática y los campos esperados y encontrados.

**Verificación:**

```powershell
python -c "from chuspacalc.io.csv_parser import parse_csv; parse_csv(r'$ruta')"
```

Debe producir un `ValueError` que indique que se esperaban 2 campos y se encontraron 3. El número de fila debe corresponder a la última fila del archivo.

**Restauración:**

```powershell
Remove-Item $ruta -Force -ErrorAction SilentlyContinue
```

## 8. Puerto 8000 ocupado

**Módulo relacionado:** `src/chuspacalc/api/servidor_local.py`.

**Inyección del fallo:**

En la primera terminal, inicia un servidor temporal que ocupe el puerto:

```powershell
python -m http.server 8000
```

En una segunda terminal, intenta iniciar el servidor de ChuspaCalc:

```powershell
python -m chuspacalc.api.servidor_local
```

**Comportamiento esperado:**

- El servidor de ChuspaCalc no puede enlazar el puerto 8000 mientras está ocupado.
- El inicio informa del error de puerto ocupado.
- La aplicación no debe indicar que el servidor inició correctamente.

**Verificación:**

En Windows, comprueba que existe un proceso escuchando en el puerto:

```powershell
netstat -ano | findstr ":8000"
```

**Restauración:**

1. Detén `python -m http.server 8000` con `Ctrl+C` en la primera terminal.
2. Vuelve a iniciar el servidor de ChuspaCalc:

   ```powershell
   python -m chuspacalc.api.servidor_local
   ```

3. Detén el servidor de ChuspaCalc con `Ctrl+C` al terminar.

## 9. CSV con bytes no válidos en UTF-8 y contenido válido en Latin-1

**Módulo relacionado:** `src/chuspacalc/io/csv_parser.py`.

El parser reintenta con Latin-1 si falla la decodificación con la codificación solicitada. Por eso, esta prueba usa un byte que no es válido en esa posición de UTF-8, pero que representa `ñ` en Latin-1. El contenido resultante es un CSV válido.

**Inyección del fallo:**

```powershell
$ruta = Join-Path $env:TEMP "chuspacalc-latin1.csv"

[IO.File]::WriteAllBytes(
    $ruta,
    [byte[]](0x6E, 0x6F, 0x6D, 0x62, 0x72, 0x65, 0x0A, 0x50, 0x65, 0xF1, 0x61, 0x0A)
)
```

**Comportamiento esperado:**

- La primera lectura con UTF-8 falla al decodificar el byte `0xF1`.
- `parse_csv()` reintenta con Latin-1.
- El parser devuelve el registro `{"nombre": "Peña"}`.

**Verificación:**

```powershell
python -c "from chuspacalc.io.csv_parser import parse_csv; print(parse_csv(r'$ruta'))"
```

Debe mostrarse:

```text
[{'nombre': 'Peña'}]
```

**Restauración:**

```powershell
Remove-Item $ruta -Force -ErrorAction SilentlyContinue
```

## 10. Escala de fuente fuera de las opciones admitidas

**Módulo relacionado:** `src/chuspacalc/config/loader.py`, función `save_font_scale()`.

La escala se valida antes de escribir la configuración. Esta prueba conserva una copia del archivo original para poder restaurarlo exactamente.

**Inyección del fallo:**

```powershell
$configDir = Join-Path $env:USERPROFILE ".config\chuspacalc"
New-Item -ItemType Directory -Force $configDir | Out-Null
$config = Join-Path $configDir "config.yaml"
$backup = Join-Path $env:TEMP "chuspacalc-chaos-s10-config.yaml"
$hadConfig = Test-Path $config

if (Test-Path $backup) {
    throw "Ya existe una copia de seguridad: $backup. Consérvala y elige otro nombre antes de continuar."
}
if ($hadConfig) {
    Copy-Item $config $backup
}

python -c "from chuspacalc.config.loader import save_font_scale; save_font_scale(2.5)"
```

**Comportamiento esperado:**

- `save_font_scale(2.5)` eleva `ValueError`.
- El mensaje indica que la escala es inválida y enumera las opciones permitidas.
- La llamada rechazada no debe guardar `1.0` ni reemplazar la configuración existente.

**Verificación:**

```powershell
python -c "from chuspacalc.config.loader import save_font_scale; save_font_scale(2.5)"
```

Debe producir una excepción `ValueError` cuyo mensaje contiene `Escala inválida`.

**Restauración:**

Restaura la copia exacta si había configuración antes de la prueba; si no había, elimina cualquier archivo que pudiera haberse creado.

```powershell
if ($hadConfig) {
    Copy-Item $backup $config -Force
    Remove-Item $backup -Force
} else {
    Remove-Item $config -Force -ErrorAction SilentlyContinue
}
```

## Resultados aceptables

Una prueba pasa si:

- el fallo se reproduce de forma controlada;
- el comportamiento observado coincide con el módulo real invocado;
- la aplicación no informa como exitosa una operación que falló;
- los archivos originales se restauran cuando una prueba los modifica;
- los archivos temporales se eliminan al terminar.

Una prueba falla si:

- no se reproduce el fallo esperado;
- se pierden o sobrescriben datos originales;
- se reporta éxito cuando la operación no se completó;
- no se puede restaurar el entorno de prueba.