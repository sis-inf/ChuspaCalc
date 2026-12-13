# Plan de Pruebas Manuales: Vista Previa y Exportación GUI

## 1. Objetivo y alcance

### Objetivo

Definir los casos de prueba manuales para verificar el funcionamiento de la vista previa y exportación de resultados desde la interfaz gráfica de ChuspaCalc.

### Alcance

Se verificarán las siguientes funcionalidades:

- Apertura y visualización de la vista previa.
- Representación de contenido tabular.
- Alternancia entre vista preliminar y contenido original.
- Copia del contenido al portapapeles.
- Confirmación y cancelación de exportaciones.
- Selección de formatos.
- Manejo de errores y advertencias.
- Comportamiento durante operaciones prolongadas.

### Componentes involucrados

- `src/chuspacalc/ui/dialogo_preview_exportacion.py`
- `src/chuspacalc/ui/mensajes.py`
- `src/chuspacalc/ui/progress.py`
- `src/chuspacalc/ui/widget_herramienta.py`

### Fuera del alcance

- Validación matemática de algoritmos de cálculo.
- Pruebas unitarias y automatizadas.
- Pruebas de rendimiento y estrés.
- Modificación de los componentes de la interfaz.
- Validación de formatos no implementados.

## 2. Entorno y precondiciones

### Requisitos

| Elemento | Requisito |
|---|---|
| Sistema operativo | Windows 10/11 o Linux |
| Python | 3.10 o superior |
| Interfaz gráfica | PySide6 instalado |
| Repositorio | ChuspaCalc |
| Rama | dev |

### Preparación del entorno

1. Obtener el repositorio ChuspaCalc.
2. Cambiar a la rama `dev`.
3. Crear y activar el entorno virtual.
4. Instalar las dependencias del proyecto.
5. Iniciar la aplicación gráfica:

```bash
python -m chuspacalc.app
```

6. Iniciar el CLI:

```bash
python -m chuspacalc
```

### Datos de prueba

Contenido CSV:

```csv
id,nombre,edad
1,Ana,21
2,Carlos,25
3,Maria,22
```

Contenido Markdown:

```markdown
| ID | Nombre | Edad |
| --- | --- | --- |
| 1 | Ana | 21 |
| 2 | Carlos | 25 |
```

Contenido de texto:

```text
Resultado de prueba
Exportación manual
ChuspaCalc
```

### Estado actual de integración

La revisión del código fuente confirma que `DialogoPreviewExportacion`
está implementado como componente independiente, pero no se encontraron
llamadas que lo integren con el flujo principal de exportación de la aplicación.

Asimismo, `ProgressIndicator` está implementado como componente auxiliar,
pero no se encontraron llamadas a `ejecutar_con_progreso_ui` en el proyecto.

Por tanto, los casos que dependen de estos flujos deben considerarse
pendientes de integración. No deben registrarse como aprobados mediante
pruebas de la interfaz hasta que exista un flujo que permita ejecutarlos.

## 3. Casos de prueba

### CALC-PREV-01: Apertura de vista previa

- **Tipo:** Válido
- **Escenario:** Apertura de vista previa con resultado CSV válido.
- **Datos de entrada:** CSV con tres registros:

```csv
id,nombre,edad
1,Ana,21
2,Carlos,25
3,Maria,22
```

- **Pasos de ejecución:**
  1. Iniciar la aplicación gráfica.
  2. Abrir una herramienta que produzca resultados.
  3. Ejecutar un cálculo válido.
  4. Solicitar la vista previa de exportación.
  5. Seleccionar CSV.
  6. Revisar el contenido mostrado.

- **Resultado esperado:** El diálogo se abre y presenta correctamente el contenido preparado para exportación, sin perder registros ni encabezados.

### CALC-PREV-02: Representación del contenido tabular

- **Tipo:** Válido
- **Escenario:** Visualización de una tabla Markdown.
- **Datos de entrada:** Tabla Markdown incluida en los datos de prueba.

- **Pasos de ejecución:**
  1. Preparar el contenido Markdown.
  2. Abrir el diálogo de vista previa.
  3. Revisar la representación de la tabla.
  4. Comprobar encabezados y registros.

- **Resultado esperado:** Los encabezados y valores se presentan organizados y legibles, sin pérdida de información.

### CALC-PREV-03: Alternancia de visualización

- **Tipo:** Válido
- **Escenario:** Alternancia entre vista preliminar y texto original.
- **Datos de entrada:** Contenido CSV del caso CALC-PREV-01.

- **Pasos de ejecución:**
  1. Abrir la vista previa.
  2. Comprobar la representación inicial.
  3. Pulsar `Ver crudo`.
  4. Comprobar el contenido original.
  5. Pulsar `Ver preliminar`.
  6. Comprobar nuevamente la representación tabular.

- **Resultado esperado:** La alternancia funciona correctamente y conserva el contenido original.

### CALC-PREV-04: Copia al portapapeles

- **Tipo:** Válido
- **Escenario:** Copia del contenido visible al portapapeles.
- **Datos de entrada:** Contenido CSV del caso CALC-PREV-01.

- **Pasos de ejecución:**
  1. Abrir la vista previa.
  2. Pulsar `Copiar`.
  3. Abrir un editor de texto.
  4. Pegar el contenido.
  5. Comparar el texto pegado con la vista seleccionada.

- **Resultado esperado:** El portapapeles contiene el texto correspondiente a la vista seleccionada y el diálogo permanece abierto.

### CALC-PREV-05: Cancelación de exportación

- **Tipo:** Válido
- **Escenario:** Cancelación de una exportación.
- **Datos de entrada:** Resultado CSV válido.

- **Pasos de ejecución:**
  1. Abrir el diálogo de vista previa.
  2. Revisar el contenido.
  3. Pulsar `Cancelar`.
  4. Comprobar el estado del diálogo.
  5. Verificar que no se genera ningún archivo.

- **Resultado esperado:** El diálogo se cierra, la operación queda cancelada y el atributo `confirmado` permanece en `False`.

### CALC-PREV-06: Confirmación de exportación

- **Tipo:** Válido
- **Escenario:** Confirmación de una exportación.
- **Datos de entrada:** Resultado CSV válido y ubicación de guardado disponible.

- **Pasos de ejecución:**
  1. Abrir la vista previa.
  2. Revisar el contenido.
  3. Pulsar `Confirmar exportación`.
  4. Comprobar el cierre del diálogo.
  5. Verificar el estado de confirmación.
  6. Completar el guardado desde el flujo de exportación.

- **Resultado esperado:** El diálogo acepta la operación, el atributo `confirmado` toma el valor `True` y el flujo de exportación recibe la confirmación.

### CALC-PREV-07: Selección de formatos

- **Tipo:** Válido
- **Escenario:** Selección de diferentes formatos disponibles.
- **Datos de entrada:** Resultado válido y formatos CSV y JSON.

- **Pasos de ejecución:**
  1. Ejecutar un cálculo válido.
  2. Iniciar el flujo de exportación.
  3. Seleccionar CSV.
  4. Comprobar el título y contenido.
  5. Repetir el procedimiento seleccionando JSON.
  6. Comparar los resultados.

- **Resultado esperado:** El formato seleccionado se identifica correctamente y el contenido corresponde al formato preparado para exportación.

### CALC-PREV-08: Ausencia de resultados

- **Tipo:** Inválido
- **Escenario:** Intento de exportar sin realizar un cálculo previo.
- **Datos de entrada:** No existe ningún resultado calculado.

- **Pasos de ejecución:**
  1. Iniciar la aplicación gráfica.
  2. No ejecutar ningún cálculo.
  3. Intentar iniciar una exportación.
  4. Observar la respuesta de la interfaz.

- **Resultado esperado:** No se exportan datos inexistentes y la aplicación informa al usuario o impide iniciar la operación.

### CALC-PREV-09: Sobrescritura de archivo

- **Tipo:** Borde
- **Escenario:** Selección de un archivo existente.
- **Datos de entrada:**
  - Archivo: `resultado_prueba.csv`.
  - Contenido original: `archivo anterior`.
  - Nuevo contenido: CSV del caso CALC-PREV-01.

- **Pasos de ejecución:**
  1. Crear el archivo indicado.
  2. Iniciar una exportación.
  3. Seleccionar el archivo existente.
  4. Observar la confirmación de sobrescritura.
  5. Confirmar o cancelar.
  6. Revisar el contenido final.

- **Resultado esperado:** Si se cancela, el archivo original permanece intacto. Si se confirma, contiene los nuevos resultados.

### CALC-PREV-10: Error al guardar

- **Tipo:** Inválido
- **Escenario:** Intento de guardar en una ubicación sin permisos.
- **Datos de entrada:** Ruta de directorio protegida contra escritura.

- **Pasos de ejecución:**
  1. Iniciar una exportación válida.
  2. Seleccionar una ubicación sin permisos de escritura.
  3. Intentar guardar.
  4. Observar los mensajes presentados.
  5. Comprobar que la aplicación continúa funcionando.

- **Resultado esperado:** Se informa que no fue posible guardar el archivo y no se comunica una exportación exitosa.

### CALC-PREV-11: Mensajes de error y advertencia

- **Tipo:** Inválido
- **Escenario:** Validación de mensajes presentados al usuario.
- **Datos de entrada:** Parámetros inválidos y situaciones de error de cálculo y validación.

- **Pasos de ejecución:**
  1. Abrir una herramienta de cálculo.
  2. Introducir parámetros inválidos.
  3. Ejecutar la operación.
  4. Observar el mensaje mostrado.
  5. Repetir con errores de cálculo y validación.
  6. Comprobar el título y contenido de cada mensaje.

- **Resultado esperado:** Los mensajes identifican correctamente el tipo de problema y proporcionan información comprensible.

### CALC-PREV-12: Indicadores de progreso

- **Tipo:** Válido
- **Escenario:** Visualización del progreso de una operación prolongada.
- **Datos de entrada:** Operación disponible que utilice el indicador de progreso.

- **Pasos de ejecución:**
  1. Abrir una terminal.
  2. Iniciar el CLI con `python -m chuspacalc`.
  3. Ejecutar una operación que utilice el indicador.
  4. Observar la salida de consola.
  5. Esperar a que finalice.

- **Resultado esperado:** Cuando se utiliza el indicador, aparece el mensaje `Procesando...`, se muestra el progreso y se informa su finalización.

## 4. Plantilla de registro de resultados

Registrar el resultado de cada caso durante la ejecución manual.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-PREV-01 | | | | |
| CALC-PREV-02 | | | | |
| CALC-PREV-03 | | | | |
| CALC-PREV-04 | | | | |
| CALC-PREV-05 | | | | |
| CALC-PREV-06 | | | | |
| CALC-PREV-07 | | | | |
| CALC-PREV-08 | | | | |
| CALC-PREV-09 | | | | |
| CALC-PREV-10 | | | | |
| CALC-PREV-11 | | | | |
| CALC-PREV-12 | | | | |

### Información complementaria de ejecución

| Elemento | Registro |
|---|---|
| Responsable de ejecución | |
| Fecha de ejecución | |
| Sistema operativo | |
| Versión de Python | |
| Versión de PySide6 | |
| Commit SHA probado | |
| Casos ejecutados | |
| Casos aprobados | |
| Casos fallidos | |
| Casos bloqueados | |

### Criterio de finalización

La ejecución se considera completada cuando todos los casos han sido ejecutados y sus resultados documentados.

Los casos fallidos deben generar una incidencia de tipo bug con evidencia verificable y referencia en el informe de ejecución.