# Checklist de usabilidad y pruebas manuales de GUI PySide6

## Objetivo y alcance

Validar la usabilidad y respuesta visual de la interfaz de escritorio basada en PySide6 disponible en la rama `dev`.

Incluye:

- Ventana principal `ChuspaCalc`: título, tamaño inicial, menú Archivo, menú Carrera, menú Herramientas, menú Ayuda y barra de estado.
- Rutas dinámicas mostradas por `src/chuspacalc/ui/constructor_menu.py` y cargadas mediante `src/chuspacalc/ui/cargador_herramienta.py`.
- Widgets derivados de `src/chuspacalc/ui/widget_herramienta.py`.
- Herramientas concretas: `Cálculo de áreas` y `Conversión de unidades`, ubicadas desde los menús dinámicos.
- Navegación con teclado, foco, escalado de fuente, redimensionado, etiquetas, unidades, limpieza de campos y claridad de errores.
- Diálogos de información, advertencia, confirmación y error.
- Atajos `Ctrl+1` a `Ctrl+9` para herramientas recientes.

Fuera de alcance:

- Rendimiento avanzado, pruebas de carga y automatización completa.
- Compatibilidad con sistemas operativos no disponibles en el entorno de ejecución.
- Validaciones internas no relacionadas con la interfaz.
- Pruebas de empaquetado PyInstaller y distribución de binarios.

## Entorno y precondiciones

- Rama probada: `dev`.
- Sistema operativo: Windows, Linux o macOS.
- Python 3.10 o superior.
- PySide6 instalado.
- Dependencias del proyecto instaladas.
- Resoluciones disponibles para comprobar al menos `1280x720`, `1024x768` y `1920x1080`.
- Repositorio actualizado y sin cambios locales no relacionados.

Comandos:

```bash
git switch dev
git pull origin dev
python --version
python -m pip install -e ".[dev]"
python -m chuspacalc.app
python -m chuspacalc
git rev-parse HEAD