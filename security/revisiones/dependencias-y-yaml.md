# Revisión de Seguridad: Carga YAML y Dependencias Python/PySide6

- **Issue relacionado:** #2374
- **Archivos auditados:**
  - `src/chuspacalc/config/loader.py`
  - `pyproject.toml`

---

## 1. Auditoría de Deserialización YAML (`src/chuspacalc/config/loader.py`)

### 1.1 Uso seguro de PyYAML (`yaml.safe_load`)
- En la función `load(path: str)`, el archivo de configuración se abre explícitamente con codificación `utf-8` y se deserializa utilizando **`yaml.safe_load(f)`** (línea 55).
- **Evaluación:** **Seguro.** `yaml.safe_load` evita la ejecución de código arbitrario mediante etiquetas YAML peligrosas (como `!!python/object/apply`), mitigando vulnerabilidades críticas de deserialización insegura (CWE-502).
- **Escritura (`save_font_scale`):** Utiliza `yaml.dump(..., default_flow_style=False, allow_unicode=True)` sobre un diccionario controlado previamente validado.

### 1.2 Manejo de tipos inesperados y estructura raíz
- **Validación de tipo raíz:** Después de `yaml.safe_load(f)`, el módulo verifica explícitamente `if not isinstance(contenido, dict):` y lanza `yaml.YAMLError` indicando el tipo recibido (`NoneType`, `list`, `str`, `int`, etc.). Esto protege contra archivos YAML vacíos (`None`) o mal estructurados cuya raíz no sea un mapa clave-valor.
- **Validación de valores fuera de rango y tipos no numéricos:**
  - En `load_font_scale()`: Se valida que el valor asociado a `"font_scale"` pertenezca a la lista blanca `FONT_SCALE_OPTIONS = [1.0, 1.25, 1.5]` mediante el operador `in`. Si el archivo contiene cadenas (ej. `"grande"`), listas, `None` o números fuera de rango (ej. `99.0`), el código descarta el valor y retorna `DEFAULT_FONT_SCALE` (`1.0`).
  - **Comportamiento específico con booleanos (`True` / `False`):** En Python, `bool` es una subclase de `int` donde `True == 1.0` y `False == 0.0`. Si se edita manualmente `config.yaml` con `font_scale: false`, `False in [1.0, 1.25, 1.5]` es `False` y se descarta hacia `1.0`. En cambio, si se coloca `font_scale: true`, la expresión `True in [1.0, 1.25, 1.5]` evalúa como `True` y `float(True)` convierte el valor a `1.0`. Aunque no compromete la seguridad ni produce un valor fuera de rango (ya que resulta en `1.0`), se documenta como recomendación preventiva añadir `not isinstance(scale, bool)` en futuras versiones para rechazar explícitamente tipos booleanos.
  - En `save_font_scale(scale: float)`: Antes de escribir en disco, verifica `if scale not in FONT_SCALE_OPTIONS:` y lanza un `ValueError` si el parámetro está fuera de los valores permitidos.

---

## 2. Auditoría de Dependencias y Cadena de Suministro (`pyproject.toml`)

### 2.1 Clasificación de dependencias (`runtime` vs. `dev`)

| Categoría | Paquete | Restricción de versión | Uso y evaluación |
| :--- | :--- | :--- | :--- |
| **Runtime** | `PySide6` | `>=6.6,<7.0` | Interfaz gráfica (GUI). Acotado correctamente a la rama mayor `6.x`. |
| **Runtime** | `argcomplete` | `>=3.0.0` | Autocompletado en CLI. Sin cota superior (`<4.0`). |
| **Runtime** | `pyyaml` | `>=6.0` | Parseo de configuración YAML. Sin cota superior (`<7.0`). |
| **Dev** | `pytest` | `>=8,<10` | Framework de pruebas unitarias e integración. |
| **Dev** | `pytest-qt` | `>=4.5` | Pruebas de componentes PySide6. |
| **Dev** | `ruff` | `>=0.4` | Linter y formateador estático. |
| **Dev** | `pyinstaller` | `>=6` | Empaquetado de ejecutables standalone. |
| **Dev** | `flake8` | `>=7.0` | Análisis estático adicional. |
| **Dev** | `Flake8-pyproject` | `>=1.2` | Soporte de configuración de Flake8 en `pyproject.toml`. |

### 2.2 Riesgos de cadena de suministro (Supply Chain)
1. **Separación correcta de entornos:** Las herramientas de desarrollo y empaquetado (`pyinstaller`, `pytest`, `ruff`, `flake8`) están aisladas en `[project.optional-dependencies] dev`, evitando aumentar la superficie de ataque en instalaciones de producción/usuario final.
2. **Rangos abiertos sin cota superior:** Dependencias como `pyyaml>=6.0` y `argcomplete>=3.0.0` no tienen límite superior ni un archivo de bloqueo con hashes verificados (`requirements.lock` o `pip-compile`), lo que podría introducir cambios incompatibles o dependencias transitivas no auditadas en instalaciones limpias futuras.
3. **Empaquetado con PyInstaller (`pyinstaller>=6`):** Al generar binarios standalone para distribuir a estudiantes, cualquier vulnerabilidad en `PySide6` o `pyyaml` queda congelada dentro del ejecutable hasta que se recompile con versiones parcheadas.

---

## 3. Comandos de Auditoría Reproducibles

Para verificar vulnerabilidades conocidas (CVE) en las dependencias instaladas y analizar estáticamente el código fuente en busca de patrones inseguros, ejecutar en el entorno virtual del proyecto:

### 3.1 Auditoría de vulnerabilidades en dependencias (`pip-audit`)
```bash
# Instalar herramienta de auditoría (si no está en el entorno)
pip install pip-audit

# Auditar todas las dependencias instaladas en el entorno actual
pip-audit

# Auditar directamente las dependencias declaradas en pyproject.toml
pip-audit -r <(python -c "import tomllib; print('\n'.join(tomllib.load(open('pyproject.toml','rb'))['project']['dependencies']))")
```
*(En Windows PowerShell, se puede ejecutar directamente `pip-audit` tras instalar el proyecto con `pip install -e ".[dev]"`).*

### 3.2 Análisis estático de seguridad en Python (`bandit`)
```bash
# Instalar Bandit
pip install bandit

# Analizar todo el código fuente bajo src/chuspacalc
bandit -r src/chuspacalc -ll

# Analizar específicamente el módulo de carga de configuración YAML
bandit -v src/chuspacalc/config/loader.py
```

---

## 4. Conclusiones y Recomendaciones

1. **Carga YAML segura:** `src/chuspacalc/config/loader.py` cumple con las buenas prácticas al usar `yaml.safe_load`, validar que la raíz sea `dict` y restringir `font_scale` a valores permitidos.
2. **Endurecimiento de dependencias:** Se sugiere acotar las versiones mayores en `pyproject.toml` (ej. `pyyaml>=6.0,<7.0` y `argcomplete>=3.0.0,<4.0.0`) y ejecutar `pip-audit` antes de generar binarios de distribución con PyInstaller.
