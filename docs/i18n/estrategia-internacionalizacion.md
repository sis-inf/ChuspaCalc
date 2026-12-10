# Estrategia de internacionalización (ES/EN) para GUI y CLI

> Estado: propuesta de diseño · Issue: [#2431](https://github.com/sis-inf/ChuspaCalc/issues/2431)
> Idiomas objetivo: español (`es`, idioma base) e inglés (`en`).

## 1. Contexto y objetivo

ChuspaCalc tiene hoy todos sus textos fijos en español, escritos directamente en el código:

- **GUI (PySide6):** títulos, botones y mensajes en `src/chuspacalc/ui/` (por ejemplo `mensajes.py` usa `"Error de validación"`, `"Parámetros inválidos"` y los botones `"Sí"`/`"No"`) y etiquetas en cada `herramienta_*.py`.
- **CLI:** `argparse` en `src/chuspacalc/cli.py` (`description`, `help`) y mensajes con `print(...)`, como `"Error en {herramienta}: ..."`.
- **Validación:** las excepciones de `ErrorValidacion` y sus subclases (`ErrorCIDR`, `ErrorDivisionPorCero`, etc.) llevan el mensaje ya redactado en español.

El objetivo es habilitar inglés **sin duplicar lógica**: la GUI y la CLI consumen el mismo catálogo y la misma función `t()`.

**Fuera de alcance de esta propuesta:** traducir la documentación de `docs/`, renombrar herramientas o subcomandos, y soportar idiomas de derecha a izquierda.

## 2. Estructura de catálogos JSON

Un archivo por idioma, dentro del paquete:

```text
src/chuspacalc/i18n/
├── __init__.py      # t(), detectar_idioma(), set_idioma()
├── es.json          # idioma base (fuente de verdad)
└── en.json
```

- Codificación UTF-8. Los archivos JSON deben incluirse como *package data* en `pyproject.toml` y en `chuspacalc.spec` (PyInstaller), porque de lo contrario no estarán en los ejecutables.
- El JSON se escribe **anidado** para que sea legible. Al cargarlo se **aplana** a claves con puntos (`validacion.fuera_de_rango`).
- Los textos usan marcadores `{nombre}` de `str.format`.

Ejemplo de `es.json`:

```json
{
  "validacion": {
    "titulo": "Error de validación",
    "fuera_de_rango": "El valor de {campo} debe estar entre {minimo} y {maximo} {unidad}."
  },
  "cli": {
    "error_herramienta": "Error en {herramienta}: {detalle}"
  }
}
```

Y su par `en.json`:

```json
{
  "validacion": {
    "titulo": "Validation error",
    "fuera_de_rango": "The value of {campo} must be between {minimo} and {maximo} {unidad}."
  },
  "cli": {
    "error_herramienta": "Error in {herramienta}: {detalle}"
  }
}
```

## 3. Convención de claves jerárquicas

Formato: `<superficie>.<área>.<elemento>[.<parte>]`

| Regla | Detalle |
|---|---|
| Caracteres | Minúsculas, `snake_case`, sin tildes ni espacios. Se separan niveles con `.`. |
| Superficie (1.er nivel) | `comun`, `gui`, `cli`, `validacion`, `herramientas`, `unidades`. |
| Herramientas | `herramientas.<id_herramienta>.<elemento>`, por ejemplo `herramientas.divisor_tension.etiqueta_vout`. |
| Nombre por función, no por texto | `gui.botones.calcular`, no `gui.botones.boton_calcular_resultado`. Si el texto cambia, la clave no. |
| Partes comunes | `.titulo`, `.mensaje`, `.ayuda`, `.etiqueta`, `.placeholder`. |
| Plurales | Dos claves hermanas `.uno` y `.otros`; se elige con `count`. |
| Compartidos | Lo que se repite (Aceptar, Cancelar, Sí, No) va en `comun.*`. |
| Los datos no se traducen | Claves de `--json`, nombres de campos exportados y claves de `config.yaml` quedan fijos. |

Ejemplos reales de claves que saldrían del código actual:

| Texto actual | Clave propuesta |
|---|---|
| `"Parámetros inválidos"` (`mensajes.py`) | `validacion.titulo_parametros` |
| `"Error de cálculo"` (`mensajes.py`) | `validacion.titulo_calculo` |
| `"Sí"` / `"No"` (`confirmar`) | `comun.si` / `comun.no` |
| `"Muestra la salida en formato JSON"` (`cli.py`) | `cli.ayuda.json` |
| `"Herramientas de cálculo de ingeniería civil y eléctrica."` | `cli.descripcion` |

## 4. Función `t(clave, **kwargs)`

```python
from chuspacalc.i18n import t, set_idioma

set_idioma("en")
t("validacion.fuera_de_rango", campo="R1", minimo=0, maximo=1000, unidad="Ω")
# -> "The value of R1 must be between 0 and 1000 Ω."

set_idioma("es")
t("validacion.titulo")
# -> "Error de validación"
```

Implementación de referencia para `src/chuspacalc/i18n/__init__.py`:

```python
"""Internacionalización de ChuspaCalc."""
from __future__ import annotations

import json
import logging
import os
import re
from functools import lru_cache
from pathlib import Path

IDIOMA_BASE = "es"
IDIOMAS_SOPORTADOS = ("es", "en")
_DIR = Path(__file__).parent
_registro = logging.getLogger(__name__)
_idioma_actual = IDIOMA_BASE


def _aplanar(arbol: dict, prefijo: str = "") -> dict[str, str]:
    plano: dict[str, str] = {}
    for nombre, valor in arbol.items():
        clave = f"{prefijo}.{nombre}" if prefijo else nombre
        if isinstance(valor, dict):
            plano.update(_aplanar(valor, clave))
        else:
            plano[clave] = valor
    return plano


@lru_cache(maxsize=None)
def _catalogo(idioma: str) -> dict[str, str]:
    with (_DIR / f"{idioma}.json").open(encoding="utf-8") as f:
        return _aplanar(json.load(f))


def normalizar_idioma(valor: str | None) -> str | None:
    """'en_US.UTF-8' -> 'en'. Devuelve None si no está soportado."""
    if not valor:
        return None
    codigo = re.split(r"[_.@-]", valor.strip().lower())[0]
    return codigo if codigo in IDIOMAS_SOPORTADOS else None


def detectar_idioma(flag=None, config=None, entorno=None) -> str:
    """Aplica el orden de prioridad de la sección 5."""
    entorno = os.environ if entorno is None else entorno
    candidatos = [
        flag,
        entorno.get("CHUSPACALC_LANG"),
        config,
        entorno.get("LC_ALL"),
        entorno.get("LC_MESSAGES"),
        entorno.get("LANG"),
    ]
    for candidato in candidatos:
        idioma = normalizar_idioma(candidato)
        if idioma:
            return idioma
    return IDIOMA_BASE


def set_idioma(idioma: str) -> None:
    global _idioma_actual
    _idioma_actual = idioma if idioma in IDIOMAS_SOPORTADOS else IDIOMA_BASE


def t(clave: str, **kwargs) -> str:
    """Devuelve el texto de `clave` en el idioma activo (con fallback a es)."""
    for idioma in (_idioma_actual, IDIOMA_BASE):
        plantilla = _catalogo(idioma).get(clave)
        if plantilla is not None:
            break
    else:
        _registro.warning("Clave i18n inexistente: %s", clave)
        return clave
    try:
        return plantilla.format(**kwargs)
    except (KeyError, IndexError):
        _registro.warning("Parámetros inválidos para %s: %s", clave, kwargs)
        return plantilla
```

> Esta implementación se probó con catálogos de ejemplo: `LANG=en_US.UTF-8` da `en`, `LANG=C` da `es`, el flag gana sobre `LANG`, y una clave que falta en `en.json` cae al español.

## 5. Detección de idioma

Orden de prioridad (gana el primero que dé un idioma soportado):

| # | Fuente | Ejemplo |
|---|---|---|
| 1 | Flag de CLI `--lang` | `chuspacalc --lang en listar` |
| 2 | Variable `CHUSPACALC_LANG` | `CHUSPACALC_LANG=en chuspacalc listar` |
| 3 | Clave `language` en `~/.config/chuspacalc/config.yaml` | `language: en` |
| 4 | Variables del sistema `LC_ALL`, `LC_MESSAGES`, `LANG` | `LANG=en_US.UTF-8` |
| 5 | Idioma base | `es` |

- `config.yaml` ya existe (guarda `font_scale` en `config/loader.py`). Se agregarían `load_language()` y `save_language()` con el mismo patrón, validando contra `IDIOMAS_SOPORTADOS`.
- Valores no soportados (`fr_FR`, `C`, `POSIX`) se ignoran y se pasa a la siguiente fuente.
- **CLI:** el idioma debe resolverse **antes** de construir el `ArgumentParser`, porque `help=` y `description=` se evalúan al construirlo. Se hace un pre-análisis rápido de `--lang` en `sys.argv`.
- **GUI:** se resuelve al arrancar, antes de crear la ventana principal. En la primera versión, cambiar de idioma desde la configuración **requiere reiniciar** la aplicación.

## 6. Fallback a español

Cadena de resolución para cada llamada a `t()`:

1. Catálogo del idioma activo.
2. Catálogo `es` (idioma base).
3. La propia clave como texto (visible y fácil de detectar), más un `warning` en el registro.

Garantías:

- Una traducción incompleta **nunca rompe** la aplicación: muestra español.
- Un marcador mal escrito en la traducción (`{campo}` ausente en los argumentos) devuelve la plantilla sin formatear en lugar de lanzar una excepción.
- `es.json` es la fuente de verdad: toda clave nueva se crea primero en `es.json`.

## 7. Cobertura por componente

### 7.1 GUI PySide6

- Todos los textos visibles pasan por `t()`: `setText`, `setWindowTitle`, `setToolTip`, `setPlaceholderText`, títulos de `QMessageBox` y botones.
- Se usa `t()` y **no** el sistema `tr()`/archivos `.ts` de Qt, para compartir un único catálogo con la CLI.
- `confirmar()` en `mensajes.py` deja de tener `"Sí"` y `"No"` fijos y usa `t("comun.si")` y `t("comun.no")`.
- Los diálogos estándar de Qt (por ejemplo `QFileDialog`) se traducen cargando un `QTranslator` con `qtbase_<idioma>` desde `QLibraryInfo` al arrancar.
- Los textos con valores se arman con marcadores, nunca concatenando cadenas, porque el orden de las palabras cambia entre idiomas.

### 7.2 CLI

- `help=` y `description=` de `argparse` pasan por `t()`.
- **Los nombres de subcomandos y flags no se traducen** (`listar`, `version`, `--carrera`, nombres de herramientas). Son identificadores estables para scripts, autocompletado y `--json`.
- Mensajes de error: `print(t("cli.error_herramienta", herramienta=..., detalle=...), file=sys.stderr)`.
- Argparse genera algunos textos propios (`usage:`, `error:`); en la primera versión quedan en el idioma de Python y no se traducen.
- El modo interactivo (`cli_interactivo.py`) traduce sus indicaciones, como `"Debe ser decimal"`.

### 7.3 Mensajes de validación

Hoy el texto va dentro de la excepción, así que quien la captura solo ve una cadena en español. La propuesta es separar **qué pasó** de **cómo se muestra**:

```python
# Antes
raise ErrorValidacion("El valor de R1 debe estar entre 0 y 1000 Ω.")

# Después
raise ErrorValidacion("validacion.fuera_de_rango",
                      campo="R1", minimo=0, maximo=1000, unidad="Ω")
```

- `ErrorValidacion` guarda `clave` y `parametros`; `str(excepcion)` devuelve `t(clave, **parametros)` en el idioma activo.
- `mostrar_error_contextualizado` usa `t("validacion.titulo_parametros")`, etc., en lugar de textos fijos.
- **Migración compatible:** si `ErrorValidacion` recibe un texto que no es una clave del catálogo, lo muestra tal cual. Así los módulos se migran uno a uno sin romper nada.
- La lógica de `modulos/` y `math/` no importa nada de Qt ni de `argparse`; solo `i18n`.

## 8. Separadores decimales y formato numérico

| Contexto | Regla |
|---|---|
| Valores internos, `--json`, exportaciones, historial, `config.yaml` | Siempre punto decimal (`3.14`), independiente del idioma. |
| Mostrar números al usuario (GUI y CLI) | `es`: coma decimal (`3,14`). `en`: punto (`3.14`). |
| Entrada del usuario | Se aceptan `3,14` y `3.14`. Con ambos signos juntos (`1.234,56` o `1,234.56`) se interpreta como decimal el último que aparece. |
| Separador de miles | No se usa por defecto, para evitar ambigüedad. |
| Mecanismo | Funciones propias `formatear_numero(valor, decimales)` y `parsear_numero(texto)` en `i18n`, basadas en el idioma activo. |

Por qué no `locale.setlocale`: cambia el estado global del proceso, depende de que el sistema operativo tenga instalada esa configuración regional (frecuente en contenedores y ejecutables PyInstaller) y se comporta distinto entre Windows, Linux y macOS.

Cuando se migre `_formatear_resultado` (por ejemplo en `herramienta_divisor_tension.py`, que usa `f"{valor:.2f}"`), pasará por `formatear_numero`. En campos de entrada de PySide6 se debe validar con `parsear_numero`, no con `float()` directo.

## 9. Política sobre unidades del SI

1. **Los símbolos SI no se traducen:** `V`, `A`, `Ω`, `W`, `Hz`, `m`, `kg`, `Pa`, `°C`. Son iguales en español e inglés y no van al catálogo.
2. Se escriben con espacio después del número: `12,5 V`, `12.5 V`.
3. **Los nombres largos sí se traducen** y viven en `unidades.nombre.<id>`: `voltio`/`volt`, `ohmio`/`ohm`, `vatio`/`watt`.
4. Los cálculos se hacen siempre en unidades SI y la conversión es solo de presentación.
5. Unidades no SI que ya existen en alguna herramienta (por ejemplo, de ingeniería civil) se mantienen donde hoy se usan, mostrando el SI primero. Esta propuesta no agrega unidades nuevas.
6. Prefijos SI (`k`, `M`, `m`, `µ`) iguales en ambos idiomas.

## 10. Pruebas y control de calidad

Pruebas propuestas en `tests/`:

- **Paridad de claves:** toda clave de `en.json` existe en `es.json`, y viceversa (con una lista explícita de excepciones temporales).
- **Paridad de marcadores:** los `{marcadores}` de cada clave son los mismos en ambos idiomas.
- **Fallback:** una clave solo presente en `es.json` devuelve el texto en español con idioma `en`.
- **Detección:** casos de `en_US.UTF-8`, `es_BO.UTF-8`, `C`, valor vacío, flag y variable de entorno.
- **Números:** `formatear_numero` y `parsear_numero` ida y vuelta en ambos idiomas.
- **Regla de estilo:** un chequeo (ruff o prueba simple) que avise de textos en español fijos en `ui/` y `cli.py` una vez migrados.

## 11. Plan de adopción por fases

| Fase | Contenido |
|---|---|
| 1 | Crear `i18n/` (`t()`, detección, `es.json`) y el flag `--lang`. Sin cambios visibles. |
| 2 | Migrar `ui/mensajes.py` y los mensajes comunes de la CLI. |
| 3 | Migrar `ErrorValidacion` y los módulos de validación, uno por uno. |
| 4 | Migrar las herramientas (`herramientas.<id>.*`), empezando por una piloto. |
| 5 | Publicar `en.json` completo y pruebas de paridad en CI. |

## 12. Decisiones y riesgos

- **JSON propio en lugar de `gettext`:** más simple para contribuidores y reutilizable en GUI y CLI. A cambio, no hay herramientas de traducción listas ni plurales avanzados. Si el proyecto crece a más idiomas, se puede reevaluar.
- **Reinicio para cambiar de idioma:** simplifica la GUI; se puede mejorar después con un evento de "retraducir".
- **Riesgo de claves huérfanas o duplicadas:** se mitiga con las pruebas de paridad y la regla de claves por función.
- **Riesgo de ejecutables sin catálogos:** se mitiga incluyendo los JSON en `pyproject.toml` y `chuspacalc.spec` y una prueba que cargue ambos catálogos desde el ejecutable.
