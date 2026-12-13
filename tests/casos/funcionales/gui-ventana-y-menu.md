# Plan de pruebas manuales: ventana principal, menú y configuración GUI

## 1. Objetivo y alcance

**Objetivo:** validar a mano el arranque, la navegación y la configuración de la interfaz de escritorio de ChuspaCalc (PySide6) en la rama `dev`.

**Cubierto (pantallas y rutas exactas):**

- Arranque de la ventana con `python -m chuspacalc.app`: título `ChuspaCalc`, tamaño inicial 1000x700, barra de menús y barra de estado.
- Barra de menús: **Archivo → Salir**, **Carrera → (5 carreras) → herramienta**, **Herramientas → herramienta** y **Ayuda → Acerca de**.
- Carga dinámica de las 21 herramientas registradas: 3 de Ingeniería Civil, 4 de Ingeniería Eléctrica, 4 de Geometría, 5 de Matemáticas y 5 de Ingeniería de Sistemas e Informática.
- Cambio entre herramientas (la herramienta anterior se libera y no queda contenido visible de ella).
- Escala de fuente global (`load_font_scale` en `config/loader.py`), con valores válidos 1.0, 1.25 y 1.5, y valor por defecto 1.0.
- Diálogo **Acerca de ChuspaCalc**.
- Redimensionado y cierre limpio de la ventana.
- CLI (`python -m chuspacalc listar`) solo para comprobar el listado de las 21 herramientas.

**Fuera de alcance:**

- El contenido y los cálculos internos de cada herramienta (cada una tiene su propio plan).
- Los atajos Ctrl+1 a Ctrl+9: solo se prueba que hoy no tienen efecto (CALC-GUI-14).
- Pruebas automatizadas, rendimiento y accesibilidad.
- Apertura real del enlace de documentación en el navegador (depende del sistema).
- Casos no alcanzables desde la interfaz, como el texto "Sin herramientas disponibles", que solo aparece si el registro no encuentra ninguna herramienta.

## 2. Entorno y precondiciones

- Python 3.10 o superior.
- PySide6 instalado.
- ChuspaCalc instalado en modo editable sobre la rama `dev`, con la terminal dentro de la carpeta del proyecto.
- Arranque de la GUI: `python -m chuspacalc.app` (la terminal queda ocupada mientras la ventana está abierta).
- Arranque del CLI: `python -m chuspacalc`.
- Archivo de configuración del usuario: `config.yaml` dentro de la carpeta `.config/chuspacalc/` del directorio personal. En Windows es `%USERPROFILE%\.config\chuspacalc\config.yaml`. Al empezar las pruebas de configuración (CALC-GUI-08 a CALC-GUI-11) ese archivo no debe existir. Si existe, se renombra y se restaura al terminar.
- Versión esperada del paquete: `0.1.0`.
- Los comandos de este plan están escritos para PowerShell. En otro sistema se adaptan las rutas.

## 3. Casos de prueba

### CALC-GUI-01

- **Tipo:** Válido
- **Escenario:** Arranque limpio de la ventana principal.
- **Datos de entrada:** ninguno (sin archivo `config.yaml`).
- **Pasos de ejecución:**
  1. Abrir una terminal en la carpeta del proyecto.
  2. Ejecutar `python -m chuspacalc.app`.
  3. Observar la ventana, la barra de menús, el área central y la barra de estado.
- **Resultado esperado:** se abre una ventana con título `ChuspaCalc` y tamaño inicial de 1000x700. La barra de menús muestra, en este orden, Archivo, Carrera, Herramientas y Ayuda. El área central está vacía (ninguna herramienta cargada). La barra de estado muestra `Lista para usar`. No aparece ningún diálogo de error.

### CALC-GUI-02

- **Tipo:** Válido
- **Escenario:** El menú Carrera muestra las 5 carreras con sus herramientas.
- **Datos de entrada:** menú **Carrera**.
- **Pasos de ejecución:**
  1. Abrir la aplicación (CALC-GUI-01).
  2. Hacer clic en **Carrera**.
  3. Pasar el cursor por cada una de las carreras y anotar las herramientas.
- **Resultado esperado:** el menú muestra, en este orden, Ingeniería Civil, Ingeniería Eléctrica, Geometría, Matemáticas e Ingeniería de Sistemas e Informática. Cada submenú contiene:
  - Ingeniería Civil (3): Carga Crítica de Euler, Combinación de cargas, Diseño Vial.
  - Ingeniería Eléctrica (4): Conversión de unidades eléctricas, Divisor de tensión, Ley de Ohm, Potencia Trifásica.
  - Geometría (4): Cálculo de áreas, Figuras Compuestas, Resolución de triángulos, Transformaciones Geométricas.
  - Matemáticas (5): Calculadora científica, Conversión de unidades, Matemática financiera, Números complejos, Sistemas de ecuaciones lineales.
  - Ingeniería de Sistemas e Informática (5): Complemento a 2, Conversión de bases, Mapas de Karnaugh, Tabla ASCII, Tablas de verdad.

### CALC-GUI-03

- **Tipo:** Válido
- **Escenario:** El menú Herramientas lista las 21 herramientas en una sola lista.
- **Datos de entrada:** menú **Herramientas**.
- **Pasos de ejecución:**
  1. Abrir la aplicación.
  2. Hacer clic en **Herramientas**.
  3. Contar las opciones y compararlas con el CALC-GUI-02.
- **Resultado esperado:** aparecen exactamente 21 opciones, agrupadas en el mismo orden de las carreras del CALC-GUI-02 (las 3 de Civil primero y las 5 de Sistemas al final). No hay opciones repetidas ni la opción "Sin herramientas disponibles".

### CALC-GUI-04

- **Tipo:** Válido
- **Escenario:** Carga dinámica de las 21 herramientas desde el menú Carrera.
- **Datos de entrada:** cada una de las 21 herramientas del CALC-GUI-02.
- **Pasos de ejecución:**
  1. Abrir la aplicación.
  2. Elegir **Carrera → (carrera) → (herramienta)** para la primera herramienta.
  3. Observar el área central y la barra de estado.
  4. Repetir los pasos 2 y 3 para las otras 20 herramientas.
- **Resultado esperado:** con cada herramienta se muestra su pantalla en el área central (por ejemplo, Conversión de bases muestra los campos Decimal, Binario, Octal y Hexadecimal con los botones Convertir y Limpiar). La barra de estado muestra `Herramienta activa: ` seguido del nombre interno de la clase de la herramienta. No aparece ningún diálogo de error ni un área vacía.

### CALC-GUI-05

- **Tipo:** Válido
- **Escenario:** Carga de una herramienta desde el menú Herramientas y mensaje de la barra de estado.
- **Datos de entrada:** **Herramientas → Tabla ASCII**.
- **Pasos de ejecución:**
  1. Abrir la aplicación.
  2. Hacer clic en **Herramientas** y luego en **Tabla ASCII**.
  3. Leer la barra de estado.
- **Resultado esperado:** se muestra la pantalla de Tabla ASCII con las secciones Carácter → ASCII, Código ASCII → Carácter y Listar rango ASCII, y el botón Limpiar todo. La barra de estado muestra exactamente `Herramienta activa: HerramientaTablaAscii`.

### CALC-GUI-06

- **Tipo:** Borde
- **Escenario:** Cambio entre herramientas sin fuga visual (la herramienta anterior no queda a la vista).
- **Datos de entrada:** **Conversión de bases** con el valor `255` escrito en Decimal, y luego **Tablas de verdad**.
- **Pasos de ejecución:**
  1. Abrir la aplicación.
  2. Abrir **Carrera → Ingeniería de Sistemas e Informática → Conversión de bases**.
  3. Escribir `255` en **Decimal** y presionar **Convertir**.
  4. Abrir **Carrera → Ingeniería de Sistemas e Informática → Tablas de verdad**.
  5. Volver a abrir **Conversión de bases**.
  6. Repetir los pasos 4 y 5 al menos 5 veces.
- **Resultado esperado:** al abrir Tablas de verdad desaparece por completo la pantalla de Conversión de bases: no se ven campos, botones ni texto de la herramienta anterior. Al volver a Conversión de bases, los cuatro campos aparecen vacíos con sus ejemplos en gris (no queda el `255`). En todo momento se ve una sola herramienta y no hay parpadeos con contenido mezclado.

### CALC-GUI-07

- **Tipo:** Borde
- **Escenario:** Abrir la misma herramienta dos veces seguidas.
- **Datos de entrada:** **Herramientas → Conversión de bases** dos veces seguidas, con `255` escrito en Decimal después de la primera.
- **Pasos de ejecución:**
  1. Abrir la aplicación.
  2. Elegir **Herramientas → Conversión de bases**.
  3. Escribir `255` en **Decimal** y presionar **Convertir**.
  4. Elegir otra vez **Herramientas → Conversión de bases**.
- **Resultado esperado:** la herramienta se vuelve a cargar con los campos vacíos, sin duplicar contenido ni mostrar dos pantallas a la vez. La barra de estado vuelve a mostrar `Herramienta activa: ` con el nombre de la clase. No aparece ningún diálogo de error.

### CALC-GUI-08

- **Tipo:** Válido
- **Escenario:** Sin archivo de configuración, la escala de fuente es 1.0.
- **Datos de entrada:** ningún archivo `config.yaml`.
- **Pasos de ejecución:**
  1. Comprobar que no existe el archivo con: `Test-Path (Join-Path $HOME ".config\chuspacalc\config.yaml")` (debe dar `False`).
  2. Ejecutar: `python -c "from chuspacalc.config.loader import load_font_scale; print(load_font_scale())"`.
  3. Abrir la aplicación con `python -m chuspacalc.app` y observar el tamaño del texto de los menús.
- **Resultado esperado:** el comando imprime `1.0`. La ventana arranca con el tamaño de texto normal del sistema, sin errores.

### CALC-GUI-09

- **Tipo:** Válido
- **Escenario:** Escala de fuente 1.25 guardada en la configuración.
- **Datos de entrada:** escala `1.25`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.config.loader import save_font_scale, load_font_scale; save_font_scale(1.25); print(load_font_scale())"`.
  2. Abrir la aplicación con `python -m chuspacalc.app` y comparar el tamaño del texto con el del CALC-GUI-08.
  3. Cerrar la aplicación.
  4. Repetir los pasos 1 a 3 con `1.5`.
- **Resultado esperado:** el comando imprime `1.25`, y con `1.5` imprime `1.5`. Con 1.25 el texto de la ventana y de los menús se ve más grande que con 1.0, y con 1.5 se ve más grande aún. Los menús y las herramientas siguen siendo utilizables. El archivo `config.yaml` se crea en la carpeta `.config\chuspacalc` del directorio personal.

### CALC-GUI-10

- **Tipo:** Inválido
- **Escenario:** Escala de fuente con un valor no permitido.
- **Datos de entrada:** escala `2.0`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.config.loader import save_font_scale; save_font_scale(2.0)"`.
  2. Leer el mensaje que aparece en la terminal.
  3. Escribir a mano el archivo con un valor no permitido: `Set-Content (Join-Path $HOME ".config\chuspacalc\config.yaml") "font_scale: 2.0"`.
  4. Ejecutar: `python -c "from chuspacalc.config.loader import load_font_scale; print(load_font_scale())"`.
  5. Abrir la aplicación con `python -m chuspacalc.app`.
- **Resultado esperado:** en el paso 1 el comando falla con `ValueError` y el mensaje `Escala inválida: 2.0. Opciones válidas: [1.0, 1.25, 1.5]`. En el paso 4 imprime `1.0` (valor por defecto). La aplicación arranca con el tamaño de texto normal y sin errores.

### CALC-GUI-11

- **Tipo:** Inválido
- **Escenario:** Archivo de configuración con formato no válido.
- **Datos de entrada:** el texto `[esto no es un mapa` y luego el texto `solo una linea` como contenido de `config.yaml`.
- **Pasos de ejecución:**
  1. Escribir un YAML roto: `Set-Content (Join-Path $HOME ".config\chuspacalc\config.yaml") "[esto no es un mapa"`.
  2. Ejecutar: `python -c "from chuspacalc.config.loader import load_font_scale; print(load_font_scale())"`.
  3. Abrir la aplicación con `python -m chuspacalc.app`.
  4. Cerrar la aplicación y repetir los pasos 1 a 3 con el contenido `solo una linea` (el archivo no es un mapa).
  5. Al terminar, borrar el archivo de prueba: `Remove-Item (Join-Path $HOME ".config\chuspacalc\config.yaml")`.
- **Resultado esperado:** en ambos casos el comando imprime `1.0` y la aplicación arranca con el tamaño de texto normal, sin diálogo de error fatal.

### CALC-GUI-12

- **Tipo:** Válido
- **Escenario:** Diálogo Acerca de.
- **Datos de entrada:** **Ayuda → Acerca de**.
- **Pasos de ejecución:**
  1. Abrir la aplicación.
  2. Hacer clic en **Ayuda** y luego en **Acerca de**.
  3. Leer el contenido del diálogo.
  4. Presionar el botón **Cerrar**.
  5. Abrir el diálogo de nuevo y cerrarlo con la tecla **Esc**.
- **Resultado esperado:** se abre un diálogo con título `Acerca de ChuspaCalc`. Muestra `ChuspaCalc`, `Versión: 0.1.0`, la descripción "Suite de herramientas de cálculo para distintas carreras de ingeniería", la lista de especialidades soportadas (Ingeniería Civil, Ingeniería Eléctrica, Geometría, Matemáticas e Ingeniería de Sistemas e Informática), `Licencia: MIT`, los créditos (Carrera de Ingeniería de Sistemas e Informática, Facultad Nacional de Ingeniería, Universidad Técnica de Oruro) y el enlace `Documentación técnica`. Solo tiene el botón `Cerrar`. El diálogo se cierra con el botón y con Esc, y la ventana principal sigue funcionando.

### CALC-GUI-13

- **Tipo:** Borde
- **Escenario:** Redimensionado de la ventana con una herramienta abierta.
- **Datos de entrada:** herramienta **Tabla ASCII** con el rango `65` a `70` listado.
- **Pasos de ejecución:**
  1. Abrir la aplicación y abrir **Herramientas → Tabla ASCII**.
  2. Escribir `65` en **Desde** y `70` en **Hasta**, y presionar **Listar**.
  3. Maximizar la ventana y luego restaurarla.
  4. Reducir la ventana arrastrando un borde hasta un tamaño pequeño.
  5. Agrandarla de nuevo.
  6. Minimizar la ventana y volver a abrirla desde la barra de tareas.
- **Resultado esperado:** el contenido se adapta al nuevo tamaño en cada paso. Los datos listados (filas A a F) siguen en la tabla, la barra de menús y la barra de estado siguen visibles, y la aplicación no se cierra ni muestra errores.

### CALC-GUI-14

- **Tipo:** Borde
- **Escenario:** Atajos de teclado Ctrl+1 a Ctrl+9.
- **Datos de entrada:** teclas Ctrl+1 y Ctrl+9.
- **Pasos de ejecución:**
  1. Abrir la aplicación.
  2. Abrir **Herramientas → Conversión de bases**.
  3. Presionar Ctrl+1 y luego Ctrl+9.
- **Resultado esperado:** en la versión actual, el código de arranque (`app.py`) no conecta estos atajos a ninguna acción, por lo que no ocurre nada: la herramienta abierta sigue igual y no aparece ningún diálogo de error. Si en el futuro se conectan, este caso debe actualizarse.

### CALC-GUI-15

- **Tipo:** Válido
- **Escenario:** Cierre limpio con Archivo → Salir y con el botón de cerrar de la ventana.
- **Datos de entrada:** **Archivo → Salir** y el botón de cerrar de la ventana.
- **Pasos de ejecución:**
  1. Abrir la aplicación con `python -m chuspacalc.app` en una terminal.
  2. Hacer clic en **Archivo** y luego en **Salir**.
  3. Observar la terminal y ejecutar `$LASTEXITCODE`.
  4. Abrir la aplicación otra vez y cerrarla con el botón de cerrar de la ventana (X).
  5. Ejecutar `$LASTEXITCODE`.
- **Resultado esperado:** la ventana se cierra sin diálogos de error y la terminal vuelve a mostrar el cursor para escribir comandos. `$LASTEXITCODE` muestra `0` en ambos casos.

### CALC-GUI-16

- **Tipo:** Válido
- **Escenario:** El CLI lista las 21 herramientas y muestra la descripción de una herramienta con cálculo disponible.
- **Datos de entrada:** `python -m chuspacalc listar` y `python -m chuspacalc "Ley de Ohm"`.
- **Pasos de ejecución:**
  1. Ejecutar `python -m chuspacalc listar`.
  2. Contar las herramientas por carrera.
  3. Ejecutar `python -m chuspacalc "Ley de Ohm"`.
- **Resultado esperado:** el listado muestra las 5 carreras con 3, 4, 4, 5 y 5 herramientas (21 en total), con los mismos nombres del CALC-GUI-02. El segundo comando imprime la descripción de la herramienta (`Ley de Ohm: Calcula voltaje, corriente o resistencia a partir de las otras dos magnitudes.`) y la línea `Usa --help para consultar las opciones de cálculo.`, con código de salida 0. No aparece ningún mensaje de «en construcción».`

## 4. Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
|  |  |  |  |  |