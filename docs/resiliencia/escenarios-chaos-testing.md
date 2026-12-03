# Escenarios de Chaos Testing

## Objetivo

Este documento define pruebas controladas para comprobar cómo ChuspaCalc se comporta ante fallos del entorno. Las pruebas deben ejecutarse sin afectar archivos personales ni datos reales.

> Trabaja sobre copias temporales, restaura cada configuración y detén los procesos después de cada escenario.

## Alcance y reglas generales

Los escenarios cubren configuración YAML, permisos de archivos, entorno gráfico, espacio en disco, CSV, exportadores y el servidor HTTP local.

Antes de empezar:

```powershell
git rev-parse HEAD
python --version
```

Mantén activos los datos originales cuando existan. Después de cada prueba, ejecuta los pasos de restauración indicados.

## 1. Configuración YAML corrupta

**Módulo relacionado:** `src/chuspacalc/config/loader.py`, mediante `load()` y `load_font_scale()`.

**Inyección del fallo:**

```powershell
$configDir = Join-Path $env:USERPROFILE ".config\chuspacalc"
New-Item -ItemType Directory -Force $configDir

if (Test-Path (Join-Path $configDir "config.yaml")) {
    Copy-Item `
        (Join-Path $configDir "config.yaml") `
        (Join-Path $configDir "config.yaml.chaos-backup") `
        -Force
}

Set-Content (Join-Path $configDir "config.yaml") "font_scale: ["
```

**Comportamiento esperado:**

- `load_font_scale()` captura `yaml.YAMLError`.
- Retorna `1.0`, la escala predeterminada.
- ChuspaCalc puede iniciar sin mostrar la configuración dañada como una escala válida.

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
$configDir = Join-Path $env:USERPROFILE ".config\chuspacalc"
$backup = Join-Path $configDir "config.yaml.chaos-backup"
$config = Join-Path $configDir "config.yaml"

if (Test-Path $backup) {
    Copy-Item $backup $config -Force
    Remove-Item $backup -Force
} else {
    Remove-Item $config -Force -ErrorAction SilentlyContinue
}
```

## 2. Configuración YAML con raíz incorrecta

**Módulo relacionado:** `src/chuspacalc/config/loader.py`.

**Inyección del fallo:**

```powershell
$configDir = Join-Path $env:USERPROFILE ".config\chuspacalc"
New-Item -ItemType Directory -Force $configDir
Set-Content (Join-Path $configDir "config.yaml") "- 1.0`n- 1.25"
```

**Comportamiento esperado:**

- `load()` rechaza el contenido porque su raíz no es un diccionario.
- `load_font_scale()` debe recuperar la escala predeterminada `1.0`.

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
Remove-Item `
    (Join-Path $env:USERPROFILE ".config\chuspacalc\config.yaml") `
    -Force `
    -ErrorAction SilentlyContinue
```

## 3. Archivo de configuración protegido contra escritura

**Módulo relacionado:** `src/chuspacalc/config/loader.py`, método `save_font_scale()`.

**Inyección del fallo:**

```powershell
$configDir = Join-Path $env:USERPROFILE ".config\chuspacalc"
New-Item -ItemType Directory -Force $configDir
$config = Join-Path $configDir "config.yaml"
Set-Content $config "font_scale: 1.0"
Set-ItemProperty $config -Name IsReadOnly -Value $true
```

**Comportamiento esperado:**

- `save_font_scale(1.25)` intenta abrir el archivo con escritura.
- Si el sistema deniega el acceso, la aplicación debe informarlo sin cerrar ni corromper el estado.
- No debe aceptar o perder silenciosamente la operación.

**Verificación:**

```powershell
python -c "from chuspacalc.config.loader import save_font_scale; save_font_scale(1.25)"
```

Debe producir una excepción de acceso o permisos. La GUI, si utiliza esta operación, debe mostrar un mensaje claro.

**Restauración:**

```powershell
$config = Join-Path $env:USERPROFILE ".config\chuspacalc\config.yaml"
Set-ItemProperty $config -Name IsReadOnly -Value $false -ErrorAction SilentlyContinue
Remove-Item $config -Force -ErrorAction SilentlyContinue
```

## 4. Directorio de historial bloqueado o inexistente

**Módulo relacionado:** `src/chuspacalc/core/historial.py`.

**Comportamiento real:** `Historial` funciona exclusivamente en memoria. Mantiene como máximo 20 entradas, elimina la más antigua al exceder el límite y no escribe en archivos.

**Inyección del fallo:**

No se requiere modificar un directorio real. Ejecuta el historial sin infraestructura de disco:

```powershell
python -c "from chuspacalc.core.historial import Historial; h=Historial(); h.agregar_calculo('prueba', {'x': 1}, {'y': 2}); print(h.obtener_ultimo())"
```

**Comportamiento esperado:**

- Se agrega la entrada.
- `obtener_ultimo()` devuelve la entrada reciente.
- Una limitación de archivos no afecta al historial en memoria.

**Verificación adicional:**

```powershell
python -c "from chuspacalc.core.historial import Historial; h=Historial(); [(h.agregar_calculo(str(i), {'i': i}, {'resultado': i})) for i in range(25)]; print(len(h.obtener_historial()))"
```

Debe imprimir:

```text
20
```

**Restauración:**

No hay archivos que restaurar. Para una instancia aislada:

```powershell
python -c "from chuspacalc.core.historial import Historial; h=Historial(); h.limpiar(); print(h.obtener_historial())"
```

Debe imprimir:

```text
[]
```

## 5. Plataforma Qt inválida

**Módulo relacionado:** `src/chuspacalc/app.py`.

**Inyección del fallo:**

```powershell
$env:QT_QPA_PLATFORM = "plataforma-inexistente"
python -m chuspacalc.app
```

**Comportamiento esperado:**

- La aplicación no debe dejar una excepción sin registrar.
- Debe finalizar con un error claro o mostrar el diálogo fatal implementado por `main()`.
- El error debe quedar registrado en el logging.

**Verificación:**

Observa la terminal y el diálogo mostrado por la aplicación. Para una plataforma inválida, se espera un mensaje relacionado con `QT_QPA_PLATFORM` o con la plataforma Qt no disponible.

**Restauración:**

```powershell
Remove-Item Env:QT_QPA_PLATFORM -ErrorAction SilentlyContinue
python -m chuspacalc.app
```

Si el equipo no dispone de entorno gráfico, no sustituyas este escenario por una ejecución de interfaz inexistente.

## 6. Disco lleno o ruta protegida al exportar

**Módulos relacionados:**

- `src/chuspacalc/io/exportador_markdown.py`
- `src/chuspacalc/io/exportador_latex.py`
- capa de escritura que recibe las cadenas generadas.

**Nota:** los exportadores generan texto y realizan validaciones. No escriben archivos directamente.

**Inyección segura del fallo:**

Usa una ruta protegida o inexistente, sin llenar el disco real:

```powershell
$ruta = Join-Path $env:TEMP "carpeta-inexistente\resultado.md"
python -c "from pathlib import Path; p=Path(r'$ruta'); p.write_text('# Prueba', encoding='utf-8')"
```

**Comportamiento esperado:**

- La generación Markdown o LaTeX válida funciona antes de la escritura.
- La capa que escribe informa `FileNotFoundError`, permisos insuficientes o falta de espacio.
- No se debe presentar un cálculo como exportado si la escritura falló.
- No debe borrarse un archivo válido anterior.

**Verificación:**

```powershell
python -c "from chuspacalc.io.exportador_markdown import exportar_markdown; print(exportar_markdown('Prueba', {'x': 1}, 2))"
```

La salida debe contener Markdown válido:

```markdown
# Prueba
```

**Restauración:**

```powershell
Remove-Item `
    (Join-Path $env:TEMP "carpeta-inexistente") `
    -Recurse `
    -Force `
    -ErrorAction SilentlyContinue
```

## 7. CSV de aproximadamente 10 MB malformado

**Módulo relacionado:** `src/chuspacalc/io/csv_parser.py`.

**Inyección del fallo:**

Crea el archivo fuera del repositorio:

```powershell
$ruta = Join-Path $env:TEMP "chuspacalc-chaos.csv"
Set-Content $ruta "nombre,valor"

for ($i = 1; $i -le 70000; $i++) {
    Add-Content $ruta "dato$i,1,valor-extra"
}

Get-Item $ruta | Select-Object Name, Length
```

**Comportamiento esperado:**

- `parse_csv()` usa `csv.reader(..., strict=True)`.
- Cuando una fila tiene más campos que el encabezado, eleva `ValueError`.
- El mensaje debe incluir la fila y la cantidad de campos esperada y encontrada.
- No debe procesarse parcialmente el archivo ni mostrarse un resultado engañoso.

**Verificación:**

```powershell
python -c "from chuspacalc.io.csv_parser import parse_csv; print(parse_csv(r'$ruta'))"
```

El resultado debe ser un `ValueError` del tipo:

```text
Fila 2: se esperaban 2 campos y se encontraron 3
```

**Restauración:**

```powershell
Remove-Item `
    (Join-Path $env:TEMP "chuspacalc-chaos.csv") `
    -Force `
    -ErrorAction SilentlyContinue
```

## 8. Puerto 8000 ocupado

**Módulo relacionado:** `src/chuspacalc/api/servidor_local.py`.

**Inyección del fallo:**

En la primera terminal:

```powershell
python -m http.server 8000
```

En una segunda terminal:

```powershell
python -m chuspacalc.api.servidor_local
```

**Comportamiento esperado:**

- `HTTPServer(("localhost", 8000), ...)` debe fallar al intentar enlazar el puerto.
- Debe mostrar `OSError: Address already in use` o un mensaje equivalente.
- La aplicación no debe indicar que el servidor inició correctamente.

**Verificación:**

```powershell
netstat -ano | findstr ":8000"
```

La salida debe mostrar que el puerto está ocupado.

**Restauración:**

1. Detén el proceso `python -m http.server 8000` con `Ctrl+C`.
2. Ejecuta:

```powershell
python -m chuspacalc.api.servidor_local
```

Debe mostrarse:

```text
Servidor iniciado en http://localhost:8000
```

Detén el servidor al terminar con `Ctrl+C`.

## 9. CSV con codificación UTF-8 inválida

**Módulo relacionado:** `src/chuspacalc/io/csv_parser.py`.

**Inyección del fallo:**

```powershell
$ruta = Join-Path $env:TEMP "chuspacalc-binario.csv"

[IO.File]::WriteAllBytes(
    $ruta,
    [byte[]](0xFF, 0xFE, 0x00, 0x01)
)
```

**Comportamiento esperado:**

- `parse_csv()` falla inicialmente al decodificar UTF-8.
- El parser reintenta automáticamente con `latin-1`.
- Si el nuevo intento tampoco puede producir una estructura válida, debe elevar `ValueError` o `UnicodeDecodeError` de forma controlada.
- No debe detener el proceso completo fuera de la llamada.

**Verificación:**

```powershell
python -c "from chuspacalc.io.csv_parser import parse_csv; print(parse_csv(r'$ruta'))"
```

**Restauración:**

```powershell
Remove-Item `
    (Join-Path $env:TEMP "chuspacalc-binario.csv") `
    -Force `
    -ErrorAction SilentlyContinue
```

## 10. Escala de fuente fuera de las opciones admitidas

**Módulos relacionados:**

- `src/chuspacalc/config/loader.py`
- `src/chuspacalc/app.py`

**Inyección del fallo:**

```powershell
python -c "from chuspacalc.config.loader import save_font_scale; save_font_scale(2.5)"
```

**Comportamiento esperado:**

- `save_font_scale()` eleva `ValueError`.
- El mensaje indica las opciones válidas: `1.0`, `1.25` y `1.5`.
- `load_font_scale()` continúa usando `1.0` si el valor guardado no es válido.

**Verificación:**

Debe mostrarse una excepción que contiene:

```text
Escala inválida
```

Comprobación secundaria:

```powershell
python -c "from chuspacalc.config.loader import load_font_scale; print(load_font_scale())"
```

**Restauración:**

```powershell
python -c "from chuspacalc.config.loader import save_font_scale; save_font_scale(1.0)"
```

## Resultados aceptables

Una prueba pasa si:

- el fallo no bloquea indefinidamente la aplicación;
- se muestra un mensaje comprensible;
- no se corrompen datos válidos;
- se conserva el último estado estable;
- el entorno puede restaurarse;
- el error no es presentado como éxito.

Una prueba falla si:

- la aplicación se bloquea;
- se pierde un archivo válido;
- se ignora la excepción sin registro;
- se informa que se completó una operación que no se realizó;
- no es posible restaurar la prueba.