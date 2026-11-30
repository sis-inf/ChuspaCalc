# Guía de Testing

## Introducción

Las pruebas automatizadas son una parte fundamental del desarrollo en ChuspaCalc. Permiten verificar que los cambios realizados no introduzcan errores y facilitan el mantenimiento del código a largo plazo.

Esta guía explica cómo configurar el entorno de pruebas, ejecutar los distintos tipos de tests, escribir nuevas pruebas y seguir las convenciones utilizadas por el proyecto.

---

## Configuración del entorno de test

Antes de ejecutar las pruebas es necesario instalar las dependencias de desarrollo.

### Crear entorno virtual

```bash
python -m venv .venv
```

Activar el entorno:

### Windows

```bash
.venv\Scripts\activate
```

### Linux/macOS

```bash
source .venv/bin/activate
```

### Instalar dependencias

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Instalar pytest

```bash
pip install pytest
```

### Instalar cobertura

```bash
pip install pytest-cov
```

---

## Ejecutar los tests

### Ejecutar todas las pruebas

```bash
pytest
```

### Ejecutar únicamente pruebas unitarias

```bash
pytest tests/unit
```

### Ejecutar únicamente pruebas de integración

```bash
pytest tests/integration
```

### Ejecutar una prueba específica

```bash
pytest tests/unit/test_calculadora.py
```

### Ejecutar una función específica

```bash
pytest tests/unit/test_calculadora.py::test_sumar_dos_numeros
```

### Ejecutar con cobertura

```bash
python -m pytest -m "not slow" --cov=chuspacalc --cov-report=term-missing
```

### Generar reporte HTML de cobertura

```bash
python -m pytest -m "not slow" --cov=chuspacalc --cov-report=html
```

---

## Cobertura de la interfaz Qt

El informe incluye el paquete canónico `chuspacalc.ui`. La configuración de
coverage solo omite `*/main.py`; los archivos de interfaz ya no se excluyen.
Incluirlos cambia el conjunto de líneas medidas y puede reducir el porcentaje
total sin que cambie la cantidad de pruebas o su resultado.

### Dependencias y ejecución sin pantalla

Desde la raíz del repositorio, instala el paquete y sus dependencias de desarrollo:

```bash
python -m pip install -e .
python -m pip install -r requirements-dev.txt
```

Esto incluye PySide6 (Qt), pytest, pytest-qt y pytest-cov. Usa el mismo entorno
virtual e intérprete antes y después de medir. No se usa PyQt6. En Ubuntu, Qt
también necesita las bibliotecas del sistema `libegl1` y `libgl1`, como indica
`.github/workflows/ci.yml`.

Configura `QT_QPA_PLATFORM=offscreen` antes de iniciar pytest para crear los
widgets sin una pantalla. CI ya configura esta variable; no es necesario
modificar sus workflows.

**Windows PowerShell:**

```powershell
$python = ".\.venv\Scripts\python.exe"
$env:QT_QPA_PLATFORM = "offscreen"
& $python -m pytest -m "not slow" --cov=chuspacalc --cov-report=term-missing
```

**Linux/macOS (Bash):**

```bash
export QT_QPA_PLATFORM=offscreen
.venv/bin/python -m pytest -m "not slow" --cov=chuspacalc --cov-report=term-missing
```

Si pytest no puede escribir en la carpeta temporal de Windows, añade
`--basetemp=.pytest_cache/tmp` a ambos comandos de la comparación. Esa carpeta
queda reservada a pytest, que elimina su contenido antes de cada ejecución.

### Comparar el porcentaje antes y después

1. Registra el commit de partida con `git rev-parse HEAD` y mide con la exclusión
   `*/ui/*` todavía presente en `[tool.coverage.run].omit`.
2. Guarda el resultado completo, el porcentaje total y el número de pruebas.
3. Retira únicamente esa exclusión y repite exactamente el mismo comando, con
   el mismo intérprete y código funcional, sin cambiar tests, marcadores,
   workflows ni umbrales.
4. Comprueba que el segundo informe enumera archivos de `src/chuspacalc/ui/`
   y registra ambos porcentajes. No uses `--cov-append`, para que los datos
   previos no se acumulen en la nueva medición.

Las cantidades de pruebas varían con la revisión vigente. Las cifras históricas
de 1224 pruebas aprobadas y 2 xfailed no son requisitos ni resultados esperados
fijos. La configuración no define `fail_under`: esta comparación no agrega,
reduce ni sustituye ningún umbral de cobertura.

### Medición de referencia del 30 de noviembre de 2026

Se midió sobre el código funcional del commit
`24ad94d58d35e6dd0cd2d8d49b3eee2a1e051eda`, con Python 3.12.14,
PySide6 6.12.0, pytest 9.2.0 y pytest-cov 7.1.0 en Windows. Entre ambas
ejecuciones solo cambió la exclusión de UI; no se incorporaron otros cambios
de código ni pruebas. En ambas se usó `QT_QPA_PLATFORM=offscreen` y:

```powershell
& $python -m pytest -m "not slow" --cov=chuspacalc --cov-report=term-missing --basetemp=.pytest_cache/tmp
```

| Medición | Líneas medidas | Líneas sin ejecutar | Total mostrado | Resultado de pytest |
| --- | ---: | ---: | ---: | --- |
| Antes, excluyendo UI | 5170 | 1374 | 73% | 2599 passed, 5 skipped, 2 xfailed |
| Después, incluyendo UI | 5773 | 1518 | 74% | 2599 passed, 5 skipped, 2 xfailed |

El segundo reporte incluye 12 archivos de `src/chuspacalc/ui/`, con 603 líneas
medidas y 144 sin ejecutar (76% mostrado para UI). Los porcentajes de la tabla
están redondeados por coverage: calculados desde las líneas, el total pasa
de 73.42% a 73.71%, aproximadamente +0.29 puntos porcentuales.
Estas cifras describen esta revisión y no fijan un objetivo para revisiones
posteriores.

---

## Estructura de un test unitario

Se recomienda utilizar el patrón Given / When / Then.

### Given

Preparación de datos y dependencias.

### When

Ejecución de la acción que se desea probar.

### Then

Verificación de los resultados esperados.

### Ejemplo completo

```python
import pytest

def sumar(a, b):
    return a + b

def test_sumar_dos_numeros():
    # Given
    numero_a = 10
    numero_b = 5

    # When
    resultado = sumar(numero_a, numero_b)

    # Then
    assert resultado == 15
```

Este patrón facilita la lectura y comprensión de las pruebas.

---

## Fixtures disponibles

Las fixtures permiten reutilizar objetos y configuraciones entre múltiples pruebas.

Generalmente se encuentran definidas en:

```text
tests/conftest.py
```

Ejemplos comunes:

| Fixture             | Descripción                                               |
| ------------------- | --------------------------------------------------------- |
| app                 | Instancia principal de la aplicación para pruebas.        |
| cliente             | Cliente de prueba utilizado para solicitudes simuladas.   |
| datos_prueba        | Conjunto de datos reutilizable para distintos escenarios. |
| directorio_temporal | Directorio temporal para pruebas con archivos.            |
| configuracion_mock  | Configuración simulada para entornos controlados.         |

### Ejemplo de uso

```python
def test_usuario_valido(datos_prueba):
    assert datos_prueba is not None
```

Las fixtures ayudan a reducir código duplicado y mejoran la mantenibilidad de las pruebas.

---

## Convenciones de nomenclatura

### Archivos

Los archivos deben comenzar con:

```text
test_
```

Ejemplos:

```text
test_calculadora.py
test_usuario.py
test_configuracion.py
```

### Funciones

Se recomienda utilizar el formato:

```text
test_nombre_funcion_escenario
```

Ejemplos:

```text
test_sumar_dos_numeros_validos
test_login_usuario_existente
test_cargar_configuracion_archivo_valido
```

### Clases

Cuando se utilicen clases para agrupar pruebas:

```python
class TestCalculadora:
    pass
```

---

## Cobertura mínima requerida

La cobertura ayuda a medir qué porcentaje del código está siendo ejecutado por las pruebas.

Se recomienda mantener los siguientes mínimos:

| Módulo      | Cobertura mínima |
| ----------- | ---------------- |
| Core        | 90%              |
| Servicios   | 85%              |
| Utilidades  | 80%              |
| Interfaces  | 70%              |
| Integración | 70%              |

Cuando sea posible, se debe aumentar la cobertura sin sacrificar la calidad de las pruebas.

---

## Buenas prácticas

* Mantener cada prueba enfocada en un único comportamiento.
* Evitar dependencias entre pruebas.
* Utilizar fixtures para reutilizar configuraciones.
* Nombrar claramente los escenarios evaluados.
* Ejecutar todas las pruebas antes de crear un Pull Request.
* Revisar periódicamente los reportes de cobertura.

---

## Conclusión

Las pruebas automatizadas permiten mantener la estabilidad del proyecto y detectar errores tempranamente. Siguiendo las convenciones descritas en esta guía, los contribuyentes podrán ejecutar, escribir y mantener pruebas de forma consistente utilizando pytest y las herramientas de cobertura del proyecto.
