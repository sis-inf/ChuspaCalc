# Plan de pruebas manuales: módulos de Física, Mecánica y Topografía

## 1. Objetivo y alcance

**Objetivo:** verificar manualmente las funciones de cálculo de Física, Mecánica y Topografía disponibles en la rama `dev` de ChuspaCalc, utilizando datos concretos, comandos ejecutables y resultados observables.

**Cubierto:**

- Dilatación lineal: `calcular_dilatacion_lineal` en `src/chuspacalc/modulos/fisica/dilatacion_lineal.py`.
- Energía cinética: `calcular_energia_cinetica` en `src/chuspacalc/modulos/fisica/energia_cinetica.py`.
- Fuerza elástica: `calcular_fuerza_elastica` en `src/chuspacalc/modulos/fisica/fuerza_elastica.py`.
- Fuerza peso: `calcular_fuerza_peso` en `src/chuspacalc/modulos/fisica/fuerza_peso.py`.
- Presión hidrostática: `calcular_presion_hidrostatica` en `src/chuspacalc/modulos/fisica/presion_hidrostatica.py`.
- Torque: `calcular_torque` en `src/chuspacalc/modulos/fisica/torque.py`.
- Trabajo mecánico: `calcular_trabajo_mecanico` en `src/chuspacalc/modulos/fisica/trabajo_mecanico.py`.
- Velocidad media: `calcular_velocidad_media` en `src/chuspacalc/modulos/fisica/velocidad_media.py`.
- Densidad: `calcular_densidad` en `src/chuspacalc/modulos/mecanica/densidad.py`.
- Desnivel: `calcular_desnivel` en `src/chuspacalc/modulos/topografia/desnivel.py`.
- Comprobación del registro automático de herramientas para estas tres áreas.

**Fuera de esta suite:**

- Pruebas de interfaz gráfica para estas operaciones: en los directorios revisados no se encontraron clases `herramienta_*.py` que expongan estas funciones como herramientas de la GUI.
- Ejecución de estos cálculos mediante comandos propios del CLI: no se identificaron comandos específicos del CLI para las diez funciones.
- API, historial, exportación, persistencia y rendimiento.
- Cambios o correcciones en el código fuente de los módulos.

**Limitaciones y observaciones conocidas de `dev` al preparar este plan:**

- Los módulos contienen funciones Python importables directamente, pero no se encontraron envoltorios `Herramienta` en las carpetas `fisica`, `mecanica` y `topografia`. El registro automático descubre clases definidas en módulos cuyo nombre comienza con `herramienta_`; por ello, estas operaciones no tienen una pantalla propia identificada en la GUI.
- El CLI se puede iniciar con `python -m chuspacalc`, pero no se encontraron comandos específicos para ejecutar estas diez funciones. Las pruebas de cálculo de este documento se realizan directamente desde Python.
- La función `calcular_densidad` rechaza masas negativas, pero acepta masa igual a cero y devuelve `0.0`. Esto contradice el criterio de este plan, que considera inválida una masa menor o igual a cero. El caso `CALC-FIS-16` debe dejar visible esta discrepancia.
- Algunos resultados decimales presentan la precisión binaria propia de `float` de Python. Por ejemplo, la dilatación lineal devuelve `0.0012000000000000001` y la fuerza peso devuelve `98.10000000000001`. En los casos se conservan las salidas reales observadas, sin redondearlas manualmente.

## 2. Entorno y precondiciones

- Python 3.10 o superior.
- PySide6 instalado si se desea comprobar el arranque general de la GUI.
- Rama `dev` actualizada y commit bajo prueba identificado.
- Terminal PowerShell ubicada en la carpeta raíz del clon del repositorio.
- Configurar la ruta del paquete en cada nueva sesión de PowerShell, desde la raíz del repositorio:

  ```powershell
  $env:PYTHONPATH = "$PWD\src"
  ```

- Verificar que Python encuentra el paquete:

  ```powershell
  python -c "import chuspacalc; print(chuspacalc.__file__)"
  ```

  **Resultado verificable:** la ruta mostrada debe terminar en `src\chuspacalc\__init__.py` dentro del clon bajo prueba.

- Arranque general de la GUI: `python -m chuspacalc.app`.
- Arranque general del CLI: `python -m chuspacalc`.
- Los comandos de cálculo de esta suite se ejecutan con el mismo intérprete de Python que se utiliza para iniciar ChuspaCalc y con `PYTHONPATH` apuntando a `src`.
- Registrar el sistema operativo, la versión de Python, la versión de PySide6 (si se usa la GUI) y el SHA del commit probado.
- Comparar las salidas con los resultados indicados. Para casos inválidos, verificar el tipo y el mensaje final de la excepción; el texto completo del traceback puede variar según la versión de Python y la ubicación del clon.

## 3. Casos de prueba

### CALC-FIS-01
- **Tipo:** Válido
- **Escenario:** cálculo de dilatación lineal con longitud inicial, coeficiente de dilatación y variación de temperatura positivos.
- **Datos de entrada concretos:** `calcular_dilatacion_lineal(2, 0.000012, 50)`.
- **Pasos de ejecución:**
  1. Abrir PowerShell en la raíz del repositorio.
  2. Configurar `PYTHONPATH` con `$env:PYTHONPATH = "$PWD\src"` si aún no está configurado.
  3. Ejecutar: `python -c "from chuspacalc.modulos.fisica.dilatacion_lineal import calcular_dilatacion_lineal as c; print(c(2, 0.000012, 50))"`.
- **Resultado esperado verificable:** `0.0012000000000000001`.

### CALC-FIS-02
- **Tipo:** Válido
- **Escenario:** cálculo de energía cinética con masa de 10 kg y velocidad de 5 m/s.
- **Datos de entrada concretos:** `calcular_energia_cinetica(10, 5)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.energia_cinetica import calcular_energia_cinetica as c; print(c(10, 5))"`.
- **Resultado esperado verificable:** `125.0` joules.

### CALC-FIS-03
- **Tipo:** Borde
- **Escenario:** cálculo de energía cinética con velocidad igual a cero.
- **Datos de entrada concretos:** `calcular_energia_cinetica(10, 0)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.energia_cinetica import calcular_energia_cinetica as c; print(c(10, 0))"`.
- **Resultado esperado verificable:** `0.0` joules; la función acepta velocidad cero.

### CALC-FIS-04
- **Tipo:** Válido
- **Escenario:** cálculo de fuerza elástica para un resorte con constante de 200 N/m y deformación de 0.05 m.
- **Datos de entrada concretos:** `calcular_fuerza_elastica(200, 0.05)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.fuerza_elastica import calcular_fuerza_elastica as c; print(c(200, 0.05))"`.
- **Resultado esperado verificable:** `-10.0` N.

### CALC-FIS-05
- **Tipo:** Válido
- **Escenario:** cálculo del peso de un cuerpo de 10 kg con gravedad de 9.81 m/s².
- **Datos de entrada concretos:** `calcular_fuerza_peso(10, 9.81)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.fuerza_peso import calcular_fuerza_peso as c; print(c(10, 9.81))"`.
- **Resultado esperado verificable:** `98.10000000000001` N.

### CALC-FIS-06
- **Tipo:** Válido
- **Escenario:** cálculo de presión hidrostática en un líquido de densidad 1000 kg/m³, gravedad 9.81 m/s² y profundidad 2 m.
- **Datos de entrada concretos:** `calcular_presion_hidrostatica(1000, 9.81, 2)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.presion_hidrostatica import calcular_presion_hidrostatica as c; print(c(1000, 9.81, 2))"`.
- **Resultado esperado verificable:** `19620.0` Pa.

### CALC-FIS-07
- **Tipo:** Borde
- **Escenario:** cálculo de presión hidrostática en la superficie, con profundidad igual a cero.
- **Datos de entrada concretos:** `calcular_presion_hidrostatica(1000, 9.81, 0)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.presion_hidrostatica import calcular_presion_hidrostatica as c; print(c(1000, 9.81, 0))"`.
- **Resultado esperado verificable:** `0.0` Pa; la función acepta profundidad cero.

### CALC-FIS-08
- **Tipo:** Válido
- **Escenario:** cálculo de torque con fuerza de 10 N, brazo de palanca de 2 m y ángulo de 90 grados.
- **Datos de entrada concretos:** `calcular_torque(10, 2, 90)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.torque import calcular_torque as c; print(c(10, 2, 90))"`.
- **Resultado esperado verificable:** `20.0` N·m.

### CALC-FIS-09
- **Tipo:** Válido
- **Escenario:** cálculo de trabajo mecánico con fuerza de 10 N, desplazamiento de 3 m y ángulo de 0 grados.
- **Datos de entrada concretos:** `calcular_trabajo_mecanico(10, 3, 0)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.trabajo_mecanico import calcular_trabajo_mecanico as c; print(c(10, 3, 0))"`.
- **Resultado esperado verificable:** `30.0` J.

### CALC-FIS-10
- **Tipo:** Válido
- **Escenario:** cálculo de velocidad media para un desplazamiento de 100 m durante 20 s.
- **Datos de entrada concretos:** `calcular_velocidad_media(100, 20)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.velocidad_media import calcular_velocidad_media as c; print(c(100, 20))"`.
- **Resultado esperado verificable:** `5.0` m/s.

### CALC-FIS-11
- **Tipo:** Inválido
- **Escenario:** intento de calcular velocidad media con tiempo igual a cero.
- **Datos de entrada concretos:** `calcular_velocidad_media(100, 0)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.velocidad_media import calcular_velocidad_media as c; print(c(100, 0))"`.
  2. Revisar la última línea del traceback.
- **Resultado esperado verificable:** se lanza `ValueError` con el mensaje `El tiempo debe ser positivo.`; no se devuelve una velocidad numérica.

### CALC-FIS-12
- **Tipo:** Válido
- **Escenario:** cálculo de densidad con masa de 10 kg y volumen de 2 m³.
- **Datos de entrada concretos:** `calcular_densidad(10, 2)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(10, 2))"`.
- **Resultado esperado verificable:** `5.0` kg/m³.

### CALC-FIS-13
- **Tipo:** Inválido
- **Escenario:** cálculo de densidad con volumen igual a cero.
- **Datos de entrada concretos:** `calcular_densidad(10, 0)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(10, 0))"`.
  2. Revisar la última línea del traceback.
- **Resultado esperado verificable:** se lanza `ErrorValidacion` con el mensaje `El volumen debe ser positivo.`; no se devuelve una densidad numérica.

### CALC-FIS-14
- **Tipo:** Inválido
- **Escenario:** cálculo de densidad con volumen negativo.
- **Datos de entrada concretos:** `calcular_densidad(10, -2)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(10, -2))"`.
  2. Revisar la última línea del traceback.
- **Resultado esperado verificable:** se lanza `ErrorValidacion` con el mensaje `El volumen debe ser positivo.`; no se devuelve una densidad numérica.

### CALC-FIS-15
- **Tipo:** Inválido
- **Escenario:** cálculo de densidad con masa negativa.
- **Datos de entrada concretos:** `calcular_densidad(-10, 2)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(-10, 2))"`.
  2. Revisar la última línea del traceback.
- **Resultado esperado verificable:** se lanza `ErrorValidacion` con el mensaje `La masa no puede ser negativa.`; no se devuelve una densidad numérica.

### CALC-FIS-16
- **Tipo:** Inválido
- **Escenario:** cálculo de densidad con masa igual a cero. Este caso comprueba el criterio de que la masa debe ser mayor que cero.
- **Datos de entrada concretos:** `calcular_densidad(0, 2)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(0, 2))"`.
  2. Comprobar si la función rechaza la masa cero o devuelve un resultado.
- **Resultado esperado verificable:** la masa igual a cero debe rechazarse mediante `ErrorValidacion`, de acuerdo con el criterio de este caso. **Discrepancia conocida al preparar el plan:** la versión de `dev` probada devuelve `0.0` en lugar de lanzar la excepción. Si se reproduce, registrar el caso como `Falla` y abrir un issue `bug` relacionado.

### CALC-FIS-17
- **Tipo:** Válido
- **Escenario:** cálculo de desnivel entre una cota inicial de 100 m y una cota final de 125 m.
- **Datos de entrada concretos:** `calcular_desnivel(100, 125)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.topografia.desnivel import calcular_desnivel as c; print(c(100, 125))"`.
- **Resultado esperado verificable:** `25` m.

### CALC-FIS-18
- **Tipo:** Inválido
- **Escenario:** intento de calcular velocidad media con tiempo negativo.
- **Datos de entrada concretos:** `calcular_velocidad_media(100, -5)`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.modulos.fisica.velocidad_media import calcular_velocidad_media as c; print(c(100, -5))"`.
  2. Revisar la última línea del traceback.
- **Resultado esperado verificable:** se lanza `ValueError` con el mensaje `El tiempo debe ser positivo.`; no se devuelve una velocidad numérica.

### CALC-FIS-19
- **Tipo:** Borde
- **Escenario:** comprobar si el registro automático descubre herramientas de las áreas Física, Mecánica y Topografía.
- **Datos de entrada concretos:** consulta de las clases registradas cuyo módulo pertenece a `fisica`, `mecanica` o `topografia`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.core.registry import descubrir_herramientas as d; print([h.__module__ for h in d() if any('.' + area + '.' in h.__module__ for area in ('fisica', 'mecanica', 'topografia'))])"`.
  2. Revisar la lista mostrada.
- **Resultado esperado verificable:** con la estructura revisada en `dev`, la salida esperada es `[]`. Esto confirma que no se descubren clases de herramienta de esas tres áreas y que los casos de cálculo de este plan se ejecutan directamente mediante Python, no desde una pantalla propia de la GUI.

## 4. Tabla de resultados de la ejecución

Completar esta tabla durante la ejecución manual. Registrar la salida real y adjuntar una ruta o nombre de archivo de evidencia verificable para cada caso.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-FIS-01 |  |  |  |  |
| CALC-FIS-02 |  |  |  |  |
| CALC-FIS-03 |  |  |  |  |
| CALC-FIS-04 |  |  |  |  |
| CALC-FIS-05 |  |  |  |  |
| CALC-FIS-06 |  |  |  |  |
| CALC-FIS-07 |  |  |  |  |
| CALC-FIS-08 |  |  |  |  |
| CALC-FIS-09 |  |  |  |  |
| CALC-FIS-10 |  |  |  |  |
| CALC-FIS-11 |  |  |  |  |
| CALC-FIS-12 |  |  |  |  |
| CALC-FIS-13 |  |  |  |  |
| CALC-FIS-14 |  |  |  |  |
| CALC-FIS-15 |  |  |  |  |
| CALC-FIS-16 |  |  |  |  |
| CALC-FIS-17 |  |  |  |  |
| CALC-FIS-18 |  |  |  |  |
| CALC-FIS-19 |  |  |  |  |
