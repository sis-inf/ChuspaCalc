# Empaquetado y Distribución de ChuspaCalc (Windows y Linux)

Esta guía describe el procedimiento reproducible para generar ejecutables independientes (*standalone*) de **ChuspaCalc** con **PyInstaller** y verificar su integridad mediante sumas de comprobación **SHA-256**.

---

## 1. Preparación del entorno

Ejecutar los siguientes pasos desde la raíz del repositorio (`ChuspaCalc/`) utilizando **Python 3.10 o superior**.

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

## 2. Compilación reproducible con PyInstaller

El paquete define el punto de entrada `chuspacalc = "chuspacalc.cli:main"` en `pyproject.toml`. Para generar un binario autocontenido con todas las dependencias de interfaz gráfica (`PySide6`), ejecutar desde la raíz del proyecto:

### 2.1 Compilación en Linux

```bash
pyinstaller --noconfirm --clean --onefile --windowed \
  --name chuspacalc-linux-x86_64 \
  --paths src \
  --collect-all PySide6 \
  src/chuspacalc/cli.py
```

- **Artefacto generado:** `dist/chuspacalc-linux-x86_64`

### 2.2 Compilación en Windows

```bat
pyinstaller --noconfirm --clean --onefile --windowed ^
  --name chuspacalc-windows-x86_64 ^
  --paths src ^
  --collect-all PySide6 ^
  src/chuspacalc/cli.py
```

- **Artefacto generado:** `dist\chuspacalc-windows-x86_64.exe`

---

## 3. Generación y verificación de integridad (`SHA256SUMS`)

Antes de distribuir los binarios compilados, se debe generar el archivo `SHA256SUMS` dentro de `dist/` y comprobar que los hashes coincidan exactamente.

### 3.1 En Linux

1. **Generar `SHA256SUMS`:**
   ```bash
   cd dist
   sha256sum chuspacalc-linux-x86_64 > SHA256SUMS
   ```

2. **Verificar integridad:**
   ```bash
   sha256sum -c SHA256SUMS
   ```
   *Salida esperada:* `chuspacalc-linux-x86_64: OK`

### 3.2 En Windows

1. **Generar `SHA256SUMS`:**
   ```bat
   cd dist
   python -c "import hashlib, pathlib; p = pathlib.Path('chuspacalc-windows-x86_64.exe'); h = hashlib.sha256(p.read_bytes()).hexdigest(); pathlib.Path('SHA256SUMS').write_text(f'{h}  {p.name}\n', encoding='utf-8')"
   ```

2. **Verificar integridad:**
   ```bat
   python -c "import hashlib, pathlib; expected, name = pathlib.Path('SHA256SUMS').read_text(encoding='utf-8').split(); actual = hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest(); assert expected == actual, 'Hash no coincide'; print(f'{name}: OK')"
   ```
   *Salida esperada:* `chuspacalc-windows-x86_64.exe: OK`