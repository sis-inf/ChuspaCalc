# Runbook de operación y soporte

Guía rápida para diagnosticar y resolver los fallos más comunes al instalar y ejecutar ChuspaCalc en Windows y Linux. Cada problema indica el síntoma, el comando de diagnóstico y la solución.

Antes de empezar, anota estos datos (sirven para pedir ayuda):

```
python -m chuspacalc version
```

La salida muestra la versión de ChuspaCalc, de Python, de PySide6 y la plataforma.

## Resumen de problemas

| N.º | Problema | Sistema |
|---|---|---|
| 1 | Error de Qt: `Could not load the Qt platform plugin "xcb"` | Linux |
| 2 | Python anterior a 3.10 | Windows y Linux |
| 3 | Conflicto entre varias versiones de Python | Windows y Linux |
| 4 | `PySide6 no está instalado` | Windows y Linux |
| 5 | PowerShell no deja activar el entorno virtual | Windows |
| 6 | La instalación falla por rutas largas | Windows |
| 7 | La escala de fuente no se aplica | Windows y Linux |
| 8 | Error de permisos en la carpeta de configuración | Linux |
| 9 | Puerto 8000 ocupado en el servidor local | Windows y Linux |
| 10 | El servidor local responde 404 o no responde | Windows y Linux |

## 1. Error de Qt: `Could not load the Qt platform plugin "xcb"` (Linux)

**Síntoma:** al abrir la aplicación aparece `qt.qpa.plugin: Could not load the Qt platform plugin "xcb"`.

**Diagnóstico:** activa el registro de plugins de Qt para ver qué biblioteca falta:

```bash
QT_DEBUG_PLUGINS=1 python -m chuspacalc
```

**Solución:** instala las bibliotecas del sistema que Qt necesita (Ubuntu/Debian):

```bash
sudo apt-get update
sudo apt-get install --yes libegl1 libgl1 libxcb-cursor0
```

`libegl1` y `libgl1` son las que instala la integración continua del proyecto en Ubuntu; `libxcb-cursor0` suele ser la que falta con las versiones recientes de Qt. Si la línea `QT_DEBUG_PLUGINS` nombra otra biblioteca, instala esa. Si el equipo no tiene pantalla (por ejemplo, por SSH), usa el modo sin ventana de la sección *Ejecución sin pantalla (headless)*.

## 2. Python anterior a 3.10

**Síntoma:** al ejecutar ChuspaCalc aparece `Error: ChuspaCalc requiere Python 3.10 o superior.`

**Diagnóstico:**

```
python --version
```

**Solución:** instala Python 3.10 o superior, crea de nuevo el entorno virtual con esa versión e instala el proyecto otra vez (ver el problema 3).

## 3. Conflicto entre varias versiones de Python

**Síntoma:** `python` abre una versión distinta a la esperada, o `pip` instala los paquetes en otro Python y luego aparece `ModuleNotFoundError`.

**Diagnóstico:**

Windows (PowerShell):

```powershell
where.exe python
python -c "import sys; print(sys.executable)"
```

Linux:

```bash
which -a python3
python3 -c "import sys; print(sys.executable)"
```

**Solución:** trabaja siempre dentro de un entorno virtual y llama a `pip` a través de Python:

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Comprueba que `python -m chuspacalc version` muestra la versión de Python que esperabas.

## 4. `PySide6 no está instalado`

**Síntoma:** aparece `Error: PySide6 no está instalado.`

**Diagnóstico:**

```
python -m pip show PySide6
```

Si no muestra información, el paquete no está en ese Python.

**Solución:** con el entorno virtual activo:

```
python -m pip install PySide6
```

## 5. PowerShell no deja activar el entorno virtual (Windows)

**Síntoma:** al ejecutar `.\.venv\Scripts\Activate.ps1` aparece un error indicando que la ejecución de scripts está deshabilitada.

**Diagnóstico:**

```powershell
Get-ExecutionPolicy -List
```

**Solución:** permite scripts firmados localmente solo para la ventana actual de PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

El cambio se pierde al cerrar la ventana.

## 6. La instalación falla por rutas largas (Windows)

**Síntoma:** `pip install` termina con `OSError: [Errno 2] No such file or directory` y un aviso sobre *Windows Long Path support*. Suele pasar cuando el proyecto está en carpetas con nombres largos.

**Diagnóstico:** la ruta de la carpeta del proyecto es larga (por ejemplo, dentro de varias carpetas anidadas):

```powershell
(Get-Location).Path.Length
```

**Solución:** crea el entorno virtual en una ruta corta, fuera del proyecto, e instala desde allí:

```powershell
python -m venv C:\venv-chuspacalc
C:\venv-chuspacalc\Scripts\python.exe -m pip install -e ".[dev]"
C:\venv-chuspacalc\Scripts\python.exe -m chuspacalc version
```

Otra opción es habilitar las rutas largas de Windows (requiere permisos de administrador).

## 7. La escala de fuente no se aplica

**Síntoma:** el texto se ve demasiado pequeño o grande, o el valor configurado se ignora.

**Diagnóstico:** revisa el archivo de configuración. La clave es `font_scale` y solo se aceptan los valores `1.0`, `1.25` y `1.5`; cualquier otro valor, o un archivo YAML dañado, hace que se use `1.0`.

Windows (PowerShell):

```powershell
Get-Content "$HOME\.config\chuspacalc\config.yaml"
```

Linux:

```bash
cat ~/.config/chuspacalc/config.yaml
```

**Solución:** edita el archivo y deja solo uno de los valores válidos:

```yaml
font_scale: 1.25
```

Cierra y vuelve a abrir ChuspaCalc. Si el archivo está dañado, bórralo; se usará la escala `1.0` por defecto.

## 8. Error de permisos en la carpeta de configuración (Linux)

**Síntoma:** al iniciar la aplicación aparece `PermissionError` y menciona `~/.config` o `~/.config/chuspacalc`.

**Diagnóstico:** ChuspaCalc crea la carpeta `~/.config/chuspacalc` para guardar `config.yaml`. Revisa quién es el dueño y los permisos:

```bash
ls -ld ~/.config ~/.config/chuspacalc
whoami
```

El historial de cálculos se guarda solo en memoria (los últimos 20 de la sesión), por lo que no depende de permisos de archivos.

**Solución:** si el dueño es `root` (por ejemplo, porque la aplicación se ejecutó alguna vez con `sudo`), devuelve la propiedad a tu usuario:

```bash
sudo chown -R "$USER":"$USER" ~/.config/chuspacalc
```

Evita ejecutar ChuspaCalc con `sudo`.

## 9. Puerto 8000 ocupado en el servidor local

**Síntoma:** al iniciar el servidor aparece `Address already in use` o no abre el puerto.

**Diagnóstico:**

Windows (PowerShell):

```powershell
netstat -ano | findstr :8000
```

La última columna es el número de proceso (PID). Para ver qué programa es:

```powershell
tasklist /FI "PID eq <PID>"
```

Linux:

```bash
ss -ltnp | grep :8000
```

**Solución:** cierra el programa que usa el puerto (por ejemplo, otro servidor de ChuspaCalc) y vuelve a iniciar:

```
python -m chuspacalc.api.servidor_local
```

Si no puedes cerrarlo, inicia el servidor en otro puerto:

```
python -c "from chuspacalc.api.servidor_local import iniciar_servidor; iniciar_servidor(puerto=8001)"
```

Recuerda usar ese puerto en las direcciones, por ejemplo `http://localhost:8001/calcular/<herramienta>`.

## 10. El servidor local responde 404 o no responde

**Síntoma:** el cliente recibe `404 Not Found` o no obtiene respuesta.

**Diagnóstico:** el servidor solo atiende solicitudes **POST** en rutas que empiezan con `/calcular/`. Confirma que la terminal del servidor sigue abierta y muestra `Servidor iniciado en http://localhost:8000`.

**Solución:** inicia el servidor y usa una ruta válida:

```
python -m chuspacalc.api.servidor_local
```

Dirección de ejemplo: `http://localhost:8000/calcular/<herramienta>`. Más detalles en el [capítulo del servidor HTTP local](usuario/07-servidor-http-local/README.md).

## Ejecución sin pantalla (headless)

Para ejecutar la interfaz o las pruebas en un equipo sin pantalla (servidores, SSH, contenedores) usa la plataforma `offscreen` de Qt.

Linux o macOS:

```bash
export QT_QPA_PLATFORM=offscreen
```

Windows (PowerShell):

```powershell
$env:QT_QPA_PLATFORM = "offscreen"
```

Comprueba que PySide6 puede iniciar sin ventana:

```
python -c "from PySide6.QtWidgets import QApplication; QApplication([])"
```

Si no muestra errores, la plataforma funciona. Para ejecutar las pruebas:

```
python -m pytest -m "not slow"
```

Las pruebas del proyecto ya usan `offscreen` por defecto, pero conviene definir la variable para ejecutar la interfaz.

## ¿Sigues con problemas?

Abre un Issue e incluye la salida de `python -m chuspacalc version`, tu sistema operativo, los pasos para reproducir el problema y el mensaje de error completo.