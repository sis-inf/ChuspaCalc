@'
# Empaquetado y distribucion de ChuspaCalc (Windows y Linux)

Guia para compilar ejecutables de ChuspaCalc con PyInstaller (build_app.py y chuspacalc.spec / escuadra.spec), generar y verificar SHA256SUMS, validar en maquina limpia y manejar falsos positivos de antivirus.

## 1. Requisitos de build
* Python compatible y entorno virtual (venv)
* Dependencias del proyecto y PyInstaller: pip install -r requirements.txt pyinstaller
* Scripts y archivos spec en la raiz: build_app.py, chuspacalc.spec o escuadra.spec

## 2. Compilacion en Windows y Linux
* Windows: activar venv y ejecutar python build_app.py; revisar salida en dist/
* Linux: activar venv, ejecutar python3 build_app.py y asignar chmod +x al binario en dist/

## 3. Generacion y verificacion de SHA256SUMS
* Generar en Linux / Git Bash: sha256sum * > SHA256SUMS
* Verificar en Linux / macOS / Git Bash: sha256sum -c SHA256SUMS
* Verificar en Windows (PowerShell): Get-FileHash .\<archivo> -Algorithm SHA256

## 4. Checklist en maquina limpia
* Probar sin Python instalado ni dependencias de desarrollo
* Comprobar el hash SHA-256 antes de ejecutar
* Ejecutar el binario y verificar que inicia y completa una operacion basica
* Confirmar que no depende de rutas locales del equipo de compilacion

## 5. Falsos positivos de antivirus
* Los binarios de PyInstaller sin firma comercial pueden generar falsos positivos
* Revisar cuarentena/historial si bloquea el archivo y validar siempre con SHA256SUMS
* Avisar a estudiantes sobre posibles alertas de antivirus y como verificar el hash
'@ | Set-Content -Path docs/empaquetado-distribucion.md -Encoding UTF8s