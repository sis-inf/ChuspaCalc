# Empaquetado y Distribución de ChuspaCalc (Windows y Linux)

Esta guía describe el procedimiento reproducible para generar ejecutables
independientes (*standalone*) de **ChuspaCalc** con **PyInstaller**, verificar su
integridad mediante sumas de comprobación **SHA-256** y validarlos en una máquina
limpia antes de entregarlos.

---

## 1. Preparación del entorno

Ejecutar los siguientes pasos desde la raíz del repositorio (`ChuspaCalc/`)
utilizando **Python 3.10 o superior**. El extra `dev` de `pyproject.toml` ya
incluye `pyinstaller>=6`, de modo que no hace falta instalarlo por separado.

### 1.1 Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

### 1.2 Windows

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

---

## 2. Empaquetado con `build_app.py` y `chuspacalc.spec`

Esta es la ruta oficial del proyecto: `build_app.py` envuelve a PyInstaller y le
pasa el archivo de especificación, de modo que la compilación siempre usa la
misma configuración.

```bash
python build_app.py
```

### 2.1 Qué hace `build_app.py`

1. Busca el archivo de especificación en la raíz, en orden de preferencia:
   primero `chuspacalc.spec` y, como respaldo, el nombre histórico
   `escuadra.spec`. Si usa el histórico lo advierte por pantalla.
2. Si no encuentra ninguno de los dos, informa el error y termina con código 1.
3. Ejecuta `python -m PyInstaller <spec>` con el intérprete activo, de modo que
   la compilación ocurre dentro del entorno virtual preparado en el paso 1.
4. Al terminar informa si la compilación fue exitosa y deja el artefacto en
   `dist/`. Si PyInstaller falla, termina con código 1.

Salida esperada en una corrida correcta:

```text
📄 Archivo spec seleccionado: chuspacalc.spec
🚀 Compilando ChuspaCalc con PyInstaller...
✅ ¡Compilación exitosa!
📁 El ejecutable se encuentra en: dist/
```

### 2.2 Qué define `chuspacalc.spec`

| Aspecto | Valor |
|---|---|
| Punto de entrada | `src/chuspacalc/app.py` |
| Nombre del ejecutable | `chuspacalc` |
| Modo | Un solo archivo, con `upx=True` |
| Consola | `console=False` |
| Imports ocultos | `collect_submodules("chuspacalc.modulos")` más `PySide6.QtCore`, `QtGui` y `QtWidgets` |

El `spec` incorpora además como **datos** diez módulos estudiantiles que siguen
viviendo físicamente bajo el namespace histórico `src/escuadra/modulos/`
(estadística, física y química). Se incluyen de esa forma para que la extensión
de `chuspacalc.modulos.__path__` también funcione dentro del directorio temporal
que crea la aplicación en modo *one-file*. Si se agregan módulos nuevos bajo ese
namespace, hay que sumarlos a la lista `modulos_estudiantiles` del `spec` o no
estarán disponibles en el ejecutable.

El `spec` también filtra de los binarios recolectados las copias externas de ICU
(`icuuc.dll`, `icudt78.dll`) que provengan de una distribución ajena presente en
el `PATH`. Sin ese filtro, PyInstaller las confunde con la ICU del sistema que
necesita Qt6Core y produce un ejecutable que falla con `ERROR_PROC_NOT_FOUND`.
El filtro es selectivo y no descarta las DLL propias de PySide6.

**Artefacto generado:** `dist/chuspacalc` en Linux y `dist\chuspacalc.exe` en
Windows.

En Linux, si el binario no queda con permiso de ejecución, asignarlo antes de
probarlo o distribuirlo:

```bash
chmod +x dist/chuspacalc
```

---

## 3. Compilación manual con PyInstaller (alternativa)

Solo cuando se necesite un binario con un nombre o una configuración distinta a
la del `spec`. Se recomienda preferir el paso 2, porque la invocación manual no
incluye los módulos estudiantiles ni el filtro de ICU descritos arriba.

### 3.1 Compilación en Linux

```bash
pyinstaller --noconfirm --clean --onefile --windowed \
  --name chuspacalc-linux-x86_64 \
  --paths src \
  --collect-all PySide6 \
  src/chuspacalc/app.py
```

### 3.2 Compilación en Windows

```bat
pyinstaller --noconfirm --clean --onefile --windowed ^
  --name chuspacalc-windows-x86_64 ^
  --paths src ^
  --collect-all PySide6 ^
  src/chuspacalc/app.py
```

---

## 4. Generación y verificación de integridad (`SHA256SUMS`)

Antes de distribuir los binarios compilados, se debe generar el archivo
`SHA256SUMS` dentro de `dist/` y comprobar que los hashes coincidan exactamente.
El propio `SHA256SUMS` **no debe listarse dentro de sí mismo**: su hash cambia al
escribirlo, por lo que esa línea nunca verificaría y la comprobación fallaría.

### 4.1 En Linux

1. **Generar `SHA256SUMS`:**
   ```bash
   cd dist
   rm -f SHA256SUMS
   find . -maxdepth 1 -type f ! -name 'SHA256SUMS*' -printf '%P\n' \
     | sort | xargs -d '\n' sha256sum > SHA256SUMS.tmp
   mv SHA256SUMS.tmp SHA256SUMS
   grep -c SHA256SUMS SHA256SUMS   # debe imprimir 0
   ```
   Se escribe primero en un temporal (excluido por el filtro `SHA256SUMS*`) para
   que el archivo de sumas nunca aparezca en su propia lista. No usar
   `sha256sum * > SHA256SUMS`: al regenerarlo, `*` incluye el `SHA256SUMS`
   anterior, que queda listado con un hash que ya no es válido.

2. **Verificar integridad:**
   ```bash
   sha256sum -c SHA256SUMS
   ```
   *Salida esperada:* `chuspacalc: OK`

### 4.2 En Windows

1. **Generar `SHA256SUMS`:**
   ```powershell
   cd dist
   Remove-Item SHA256SUMS -ErrorAction SilentlyContinue
   $lineas = Get-ChildItem -File | Where-Object Name -notlike 'SHA256SUMS*' |
     Sort-Object Name | ForEach-Object {
       '{0}  {1}' -f (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower(), $_.Name
     }
   # Fin de línea LF para que `sha256sum -c` también lo lea en Linux
   [IO.File]::WriteAllText("$PWD\SHA256SUMS", ($lineas -join "`n") + "`n")
   ```
   La lista se calcula completa en `$lineas` antes de crear el archivo, de modo
   que `SHA256SUMS` no se incluye a sí mismo. El formato (`hash  nombre`) es el
   mismo que produce `sha256sum`, así que el archivo también se verifica con
   `sha256sum -c` en Linux. Para consultar un solo hash a mano puede usarse
   `certutil -hashfile chuspacalc.exe SHA256`.

2. **Verificar integridad en PowerShell:**
   ```powershell
   Get-FileHash .\chuspacalc.exe -Algorithm SHA256
   ```
   Comparar la cadena obtenida con la publicada en `SHA256SUMS`. Si difiere, el
   archivo se corrompió en la transferencia o fue alterado, y no debe
   ejecutarse.

Publicar siempre el `SHA256SUMS` junto al binario, nunca dentro del mismo
archivo comprimido que se descarga, para que la comprobación tenga sentido.

---

## 5. Compatibilidad del ejecutable con la CLI

Conviene tener presente que **el ejecutable del `spec` no es la CLI**. Son dos
puntos de entrada distintos del mismo paquete:

| | Interfaz gráfica | Línea de comandos |
|---|---|---|
| Módulo | `chuspacalc.app:main` | `chuspacalc.cli:main` |
| Declarado en | `chuspacalc.spec` | `[project.scripts]` de `pyproject.toml` |
| Consola | `console=False` | requiere consola |

El `spec` compila `src/chuspacalc/app.py` con `console=False`, así que el binario
abre la ventana de PySide6 y, en Windows, no dispone de consola donde escribir.
Un `chuspacalc.exe --help` generado de esa forma no mostrará salida de texto.

### 5.1 Verificar la CLI instalada

Con el entorno virtual activo, el script de consola que declara `pyproject.toml`
queda disponible:

```bash
chuspacalc --help
```

Debe listar los comandos y las opciones de la interfaz de línea de comandos.

### 5.2 Generar un ejecutable de la CLI

Si la entrega también requiere la CLI como binario independiente, hay que
compilarla por separado, con consola y desde `cli.py`:

```bash
pyinstaller --noconfirm --clean --onefile --console \
  --name chuspacalc-cli \
  --paths src \
  --collect-all PySide6 \
  src/chuspacalc/cli.py
```

Y comprobar que responde:

```bash
./dist/chuspacalc-cli --help
```

### 5.3 Qué verificar en cada entrega

- [ ] El binario gráfico abre la ventana principal sin consola de fondo.
- [ ] `chuspacalc --help` funciona dentro del entorno virtual.
- [ ] Si se distribuye el binario de CLI, responde a `--help` y a un cálculo de
      ejemplo mostrando el resultado en la terminal.
- [ ] Ambos binarios reportan la misma versión del paquete.

---

## 6. Checklist de validación en máquina limpia sin Python

El objetivo de esta etapa es confirmar que el ejecutable es realmente
autocontenido. Una máquina de desarrollo siempre tiene Python, PySide6 y las
dependencias instaladas, así que un binario incompleto puede funcionar allí y
fallar en la computadora del estudiante.

### 6.1 Preparar el entorno de prueba

Sirve cualquiera de estas opciones, siempre que **no tenga Python instalado**:

- Una máquina virtual con una instalación limpia de Windows 10/11 o de Ubuntu.
- Un equipo de laboratorio recién formateado.
- Un contenedor sin Python, para el caso de Linux.

Verificar que efectivamente no hay intérprete disponible antes de empezar:

```bash
python --version
python3 --version
```

Ambos comandos deben fallar con "no se encontró" o equivalente. Si alguno
responde con una versión, el entorno no sirve como máquina limpia.

### 6.2 Checklist de validación

Copiar únicamente el ejecutable y el `SHA256SUMS` a la máquina de prueba, sin el
repositorio ni el entorno virtual.

- [ ] El hash del archivo copiado coincide con el publicado en `SHA256SUMS`.
- [ ] El ejecutable arranca con doble clic y también desde la terminal.
- [ ] La ventana principal aparece con sus menús Archivo, Carrera, Herramientas
      y Ayuda.
- [ ] El menú Carrera y el menú Herramientas se llenan con las herramientas
      disponibles, lo que confirma que el descubrimiento de módulos funciona
      dentro del empaquetado.
- [ ] Se abre al menos una herramienta de cada carrera y se ejecuta un cálculo
      con resultado correcto.
- [ ] Se abre una herramienta de los módulos estudiantiles incluidos como datos
      en el `spec` (estadística, física o química), para confirmar que el
      namespace histórico se resolvió dentro del ejecutable.
- [ ] El botón "Copiar resultado" deja el valor en el portapapeles del sistema.
- [ ] Un dato inválido produce el mensaje de error esperado y la aplicación
      sigue abierta.
- [ ] El diálogo "Acerca de" muestra la versión correcta.
- [ ] La aplicación no depende de rutas locales del equipo de compilación: no
      aparecen errores de archivo no encontrado que apunten a carpetas del
      entorno de desarrollo.
- [ ] Al cerrar, no queda ningún proceso residual en el administrador de tareas.
- [ ] El arranque demora menos de lo tolerable para el usuario; el modo
      *one-file* descomprime en un directorio temporal en cada ejecución, de modo
      que el primer inicio siempre es más lento.

Si algún punto falla, no se distribuye el binario: se corrige, se recompila y se
repite la lista completa, porque un cambio en el `spec` puede afectar puntos ya
verificados.

---

## 7. Falsos positivos de antivirus

Los ejecutables generados con PyInstaller son detectados con frecuencia como
sospechosos por los antivirus, sin que haya nada malicioso en ellos. Esto ocurre
porque el binario incluye un *bootloader* que descomprime la aplicación en un
directorio temporal en cada ejecución, un comportamiento que se parece al de
ciertos programas maliciosos. El uso de compresión UPX, habilitado en el `spec`
con `upx=True`, aumenta la probabilidad de la detección.

### 7.1 Recomendaciones para reducir los falsos positivos

- **Compilar sin UPX** cuando la detección sea un problema: poner `upx=False` en
  el `spec` o agregar `--noupx` en la invocación manual. El ejecutable pesa más
  pero levanta menos alertas.
- **Publicar siempre el `SHA256SUMS`**, para que quien descargue pueda comprobar
  que el archivo es el mismo que se generó.
- **Verificar antes de distribuir** subiendo el binario a un servicio de análisis
  con varios motores y revisando cuántos lo marcan y con qué nombre de amenaza.
  Pocas detecciones genéricas pueden indicar un falso positivo de PyInstaller,
  pero eso no lo demuestra: hay que confirmar que el binario se compiló desde el
  código revisado del repositorio, en una máquina limpia, y que su hash coincide
  con el publicado. Ante cualquier duda, tratar la alerta como real.
- **Firmar digitalmente el ejecutable** si se dispone de un certificado de firma
  de código. La firma acredita quién publicó el archivo y que no fue modificado,
  y suele mejorar la reputación en SmartScreen, pero **no garantiza que no haya
  detecciones**: un ejecutable firmado puede seguir siendo marcado por algún
  antivirus.
- **Mantener PyInstaller actualizado**, porque las firmas de los *bootloaders*
  antiguos suelen estar en más listas de detección.

### 7.2 Qué informar a los estudiantes

Conviene acompañar la entrega con una nota breve que explique que la advertencia
puede aparecer y que indique el hash SHA-256 publicado. **No se debe indicar que
ignoren la alerta**: primero deben verificar el binario, y solo si se cumplen
todas estas condiciones pueden continuar:

1. El archivo se descargó del canal oficial del proyecto.
2. Su hash, calculado con `Get-FileHash`, coincide con el de `SHA256SUMS`.
3. El antivirus no reporta una amenaza concreta (si la reporta, no ejecutar y
   avisar al equipo).

Cumplidas esas condiciones, en la pantalla de SmartScreen se puede elegir
"Más información" y luego "Ejecutar de todas formas". Si el hash no coincide o
hay dudas, no ejecutar el archivo y usar la alternativa desde código fuente
(sección 7.3).

### 7.3 Si el antivirus corporativo bloquea el archivo

- Verificar primero el binario (hash publicado y análisis con varios motores) y
  solo entonces solicitar a la administración de sistemas una excepción **por
  hash**, no por nombre de archivo ni por carpeta, que son más fáciles de
  eludir. Nunca desactivar el antivirus para ejecutar el programa.
- Revisar la cuarentena o el historial del antivirus si el archivo desaparece
  después de copiarlo: suele haber sido movido allí en silencio. Restaurarlo solo
  después de comprobar que su hash coincide con el publicado.
- Reportar el falso positivo al fabricante del antivirus; la mayoría tiene un
  formulario para ello y suelen corregirlo en pocos días.
- Como alternativa provisional, distribuir el proyecto para ejecutarlo desde el
  código fuente con el entorno virtual del paso 1, en lugar del ejecutable.
