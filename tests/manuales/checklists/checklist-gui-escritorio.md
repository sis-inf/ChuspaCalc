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
```

## Casos de prueba

### CALC-CHK-GUI-01
- **Tipo:** Válido
- **Escenario:** Inicio correcto de la aplicación.
- **Datos de entrada concretos:** `python -m chuspacalc.app`
- **Pasos de ejecución numerados:**
  1. Abrir una terminal en la raíz del repositorio.
  2. Ejecutar `python -m chuspacalc.app`.
  3. Esperar a que aparezca la ventana.
- **Resultado esperado verificable:** Se abre la ventana titulada `ChuspaCalc`, sin error fatal, con menús y barra de estado visibles.

### CALC-CHK-GUI-02
- **Tipo:** Válido
- **Escenario:** Navegación por menús con teclado.
- **Datos de entrada concretos:** Secuencia `Alt`, `←`, `→`, `↓`, `↑`, `Tab` y `Enter`.
- **Pasos de ejecución numerados:**
  1. Iniciar la aplicación.
  2. Pulsar `Alt` para activar la barra de menús.
  3. Recorrer los menús con las flechas.
  4. Pulsar `Enter` sobre una herramienta disponible.
- **Resultado esperado verificable:** El foco es visible, las opciones se recorren con teclado y la herramienta reemplaza el panel central.

### CALC-CHK-GUI-03
- **Tipo:** Válido
- **Escenario:** Navegación con Tab dentro de Cálculo de áreas.
- **Datos de entrada concretos:** Abrir `Cálculo de áreas`.
- **Pasos de ejecución numerados:**
  1. Entrar en la herramienta.
  2. Pulsar `Tab` repetidamente.
  3. Completar los campos visibles.
  4. Pulsar `Enter` sobre `Calcular área`.
- **Resultado esperado verificable:** El foco avanza en orden lógico y es visible en todos los controles.

### CALC-CHK-GUI-04
- **Tipo:** Válido
- **Escenario:** Legibilidad con escala de fuente normal.
- **Datos de entrada concretos:** Archivo `~/.config/chuspacalc/config.yaml`; `font_scale: 1.0`.
- **Pasos de ejecución numerados:**
  1. Guardar una copia del archivo `~/.config/chuspacalc/config.yaml` si existe.
  2. Crear o editar el archivo con `font_scale: 1.0`.
  3. Abrir `Cálculo de áreas`.
  4. Abrir `Conversión de unidades`.
  5. Revisar etiquetas, campos, resultados y unidades.
- **Resultado esperado verificable:** Los textos son legibles, no existen recortes ni superposiciones y las unidades permanecen visibles.

### CALC-CHK-GUI-05
- **Tipo:** Borde
- **Escenario:** Legibilidad con escala de fuente aumentada.
- **Datos de entrada concretos:** Archivo `~/.config/chuspacalc/config.yaml`; valores `font_scale: 1.25` y `font_scale: 1.5`; resolución `1920x1080`.
- **Pasos de ejecución numerados:**
  1. Editar el archivo con `font_scale: 1.25`.
  2. Reiniciar la aplicación.
  3. Abrir ambas herramientas y recorrer todos los controles.
  4. Editar el archivo con `font_scale: 1.5`.
  5. Reiniciar nuevamente la aplicación.
  6. Repetir la revisión y capturar una imagen de cada escala.
- **Resultado esperado verificable:** Los controles siguen legibles, los menús no se solapan y ninguna etiqueta ni unidad queda cortada u ocultada.

### CALC-CHK-GUI-06
- **Tipo:** Válido
- **Escenario:** Conversión válida de longitud.
- **Datos de entrada concretos:** Categoría `Longitud`; origen `m`; destino `cm`; valor `1.5`.
- **Pasos de ejecución numerados:**
  1. Abrir `Conversión de unidades`.
  2. Seleccionar `Longitud`, `m` y `cm`.
  3. Escribir `1.5`.
- **Resultado esperado verificable:** El resultado es `150.0` o `150` y no se muestra error.

### CALC-CHK-GUI-07
- **Tipo:** Válido
- **Escenario:** Cálculo válido de área.
- **Datos de entrada concretos:** Figura `Rectángulo`; `Base: 4`; `Altura: 3`.
- **Pasos de ejecución numerados:**
  1. Abrir `Cálculo de áreas`.
  2. Seleccionar `Rectángulo`.
  3. Introducir `4` y `3`.
  4. Pulsar `Calcular área`.
- **Resultado esperado verificable:** El resultado es `12.000000` y se muestra `m²`.

### CALC-CHK-GUI-08
- **Tipo:** Borde
- **Escenario:** Cambio de figura y limpieza.
- **Datos de entrada concretos:** `Rectángulo` → `Círculo` → `Triángulo`.
- **Pasos de ejecución numerados:**
  1. Abrir `Cálculo de áreas`.
  2. Introducir valores válidos en `Rectángulo`.
  3. Cambiar a `Círculo`.
  4. Cambiar a `Triángulo`.
- **Resultado esperado verificable:** Se limpian resultado y errores; solo aparecen los campos de la figura activa.

### CALC-CHK-GUI-09
- **Tipo:** Inválido
- **Escenario:** Campo vacío en área.
- **Datos de entrada concretos:** Figura `Triángulo`; `Base: 5`; `Altura: ` vacía.
- **Pasos de ejecución numerados:**
  1. Abrir `Cálculo de áreas`.
  2. Seleccionar `Triángulo`.
  3. Escribir `5` en `Base (m)`.
  4. Dejar `Altura (m)` vacío.
  5. Pulsar `Calcular área`.
- **Resultado esperado verificable:** Aparece `Error: el campo «Altura» está vacío.` y la aplicación permanece abierta.

### CALC-CHK-GUI-10
- **Tipo:** Inválido
- **Escenario:** Texto no numérico en conversión.
- **Datos de entrada concretos:** `Valor: abc`.
- **Pasos de ejecución numerados:**
  1. Abrir `Conversión de unidades`.
  2. Seleccionar `Longitud`, `m` y `km`.
  3. Escribir `abc`.
- **Resultado esperado verificable:** Se limpia el resultado y aparece un mensaje claro de valor numérico inválido.

### CALC-CHK-GUI-11
- **Tipo:** Borde
- **Escenario:** Temperatura bajo cero absoluto.
- **Datos de entrada concretos:** Categoría `Temperatura`; origen `°C`; destino `K`; valor `-274`.
- **Pasos de ejecución numerados:**
  1. Abrir `Conversión de unidades`.
  2. Seleccionar `Temperatura`, `°C` y `K`.
  3. Escribir `-274`.
- **Resultado esperado verificable:** Se muestra un error que indique que no puede ser menor que el cero absoluto.

### CALC-CHK-GUI-12
- **Tipo:** Inválido
- **Escenario:** Texto no numérico en área.
- **Datos de entrada concretos:** Figura `Círculo`; `Radio: texto`.
- **Pasos de ejecución numerados:**
  1. Abrir `Cálculo de áreas`.
  2. Seleccionar `Círculo`.
  3. Escribir `texto` en `Radio (m)`.
  4. Pulsar `Calcular área`.
- **Resultado esperado verificable:** Aparece `texto` no es un número válido y la ventana permanece abierta.

### CALC-CHK-GUI-13
- **Tipo:** Borde
- **Escenario:** Redimensionado en resolución pequeña.
- **Datos de entrada concretos:** Ventana `800x600` o pantalla `1024x768`; escala `100 %`.
- **Pasos de ejecución numerados:**
  1. Abrir la aplicación.
  2. Probar `Cálculo de áreas`.
  3. Cambiar figuras.
  4. Probar `Conversión de unidades`.
- **Resultado esperado verificable:** No hay controles cortados ni superpuestos.

### CALC-CHK-GUI-14
- **Tipo:** Válido
- **Escenario:** Redimensionado en resolución grande.
- **Datos de entrada concretos:** Resolución `1920x1080`; ventana maximizada.
- **Pasos de ejecución numerados:**
  1. Maximizar la ventana.
  2. Abrir `Cálculo de áreas`.
  3. Seleccionar `Trapecio`.
  4. Introducir `10`, `6` y `4`.
  5. Pulsar calcular.
- **Resultado esperado verificable:** El resultado es `32.000000` y se muestra `m²`.

### CALC-CHK-GUI-15
- **Tipo:** Válido
- **Escenario:** Diálogo Acerca de.
- **Datos de entrada concretos:** `Ayuda > Acerca de`.
- **Pasos de ejecución numerados:**
  1. Abrir `Ayuda`.
  2. Seleccionar `Acerca de`.
  3. Revisar el diálogo.
  4. Cerrar el diálogo.
- **Resultado esperado verificable:** El contenido es claro y el foco vuelve a la ventana principal.

### CALC-CHK-GUI-16
- **Tipo:** Inválido
- **Escenario:** Limpieza después de un resultado válido y error posterior.
- **Datos de entrada concretos:** Rectángulo `4`, `3`; luego círculo `Radio: -2`.
- **Pasos de ejecución numerados:**
  1. Calcular el rectángulo.
  2. Cambiar a círculo.
  3. Escribir `-2`.
  4. Pulsar calcular.
  5. Cambiar a `2`.
- **Resultado esperado verificable:** Al introducir `-2`, desaparece el resultado anterior y aparece el mensaje `El radio debe ser mayor que cero` junto al formulario. Al cambiar el valor a `2` y pulsar calcular, desaparece el error y se muestra `12.566400` junto a `m²`.

### CALC-CHK-GUI-17
- **Tipo:** Inválido
- **Escenario:** Claridad y cierre de un diálogo de error de validación.
- **Datos de entrada concretos:** Ejecutar en la raíz del proyecto: `python -c "from PySide6.QtWidgets import QApplication; from chuspacalc.ui.mensajes import mostrar_error_contextualizado; from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion; app=QApplication([]); mostrar_error_contextualizado(None, ErrorValidacion('El radio debe ser mayor que cero'))"`
- **Pasos de ejecución numerados:**
  1. Ejecutar el comando indicado desde una terminal con el entorno del proyecto activado.
  2. Revisar el título y el texto del diálogo.
  3. Cerrar el diálogo con su botón o con `Esc`.
- **Resultado esperado verificable:** Aparece un diálogo titulado `Error de validación`. El mensaje explica el problema y recomienda verificar los valores, sin mostrar una traza técnica. Al cerrarlo, el proceso termina sin error.

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-CHK-GUI-01 | | | | |
| CALC-CHK-GUI-02 | | | | |
| CALC-CHK-GUI-03 | | | | |
| CALC-CHK-GUI-04 | | | | |
| CALC-CHK-GUI-05 | | | | |
| CALC-CHK-GUI-06 | | | | |
| CALC-CHK-GUI-07 | | | | |
| CALC-CHK-GUI-08 | | | | |
| CALC-CHK-GUI-09 | | | | |
| CALC-CHK-GUI-10 | | | | |
| CALC-CHK-GUI-11 | | | | |
| CALC-CHK-GUI-12 | | | | |
| CALC-CHK-GUI-13 | | | | |
| CALC-CHK-GUI-14 | | | | |
| CALC-CHK-GUI-15 | | | | |
| CALC-CHK-GUI-16 | | | | |
| CALC-CHK-GUI-17 | | | | |