# Evaluación heurística de Nielsen de la interfaz de ChuspaCalc

> **Issue:** #2412 · **Alcance:** `src/chuspacalc/ui/`

## 1. Alcance y método

**Pantallas evaluadas**

| Archivo | Qué es |
|---|---|
| `ventana_principal.py` | Ventana principal: menús, área central, barra de estado y atajos |
| `widget_herramienta.py` | Clase base de todas las herramientas: encabezado, área de contenido y botón "Copiar resultado" |
| `panel_historial.py` | Lista del historial de cálculos con edición de notas |
| `dialogo_comparar_historial.py` | Comparación lado a lado de dos entradas del historial |
| `dialogo_preview_exportacion.py` | Vista previa antes de confirmar una exportación |

Como archivo de apoyo se revisó `mensajes.py`, que centraliza los mensajes de error que usan todas las pantallas anteriores.

**Método.** Inspección del código fuente: se evaluó lo que cada pantalla construye, muestra y permite hacer. No se ejecutó la aplicación con usuarios, y las severidades son una estimación de una sola persona evaluadora. Nielsen recomienda de 3 a 5 evaluadores, por lo que conviene contrastar este informe antes de rediseñar.

**Limitaciones**

- `panel_historial.py` está incompleto: contiene el comentario `# ... resto del código previo ...` y no define `__init__`, la lista ni los botones. Solo se evaluó lo que existe en el archivo.
- Los menús **Carrera** y **Herramientas** se llenan en otro módulo, fuera del alcance de esta evaluación.
- Para saber si las pantallas se pueden abrir desde la aplicación se buscaron sus clases en `src/` y `tests/`.

**Escala de severidad (Nielsen)**

| Valor | Significado |
|---|---|
| 0 | No es un problema de usabilidad |
| 1 | Cosmético: solo corregir si sobra tiempo |
| 2 | Menor: baja prioridad |
| 3 | Mayor: importante corregir, prioridad alta |
| 4 | Catastrófico: imprescindible corregir antes de lanzar |

---

## 2. Resumen ejecutivo

Se identificaron **32 hallazgos** en las 10 heurísticas: 1 de severidad 4, 4 de severidad 3 y el resto de severidad 1 o 2. La interfaz base es coherente y tiene buenas prácticas (encabezado uniforme, errores con sugerencias, vista previa antes de exportar). Los problemas principales son de **descubribilidad** y de **retroalimentación**.

**Los 5 ajustes de mayor impacto UX**

| # | Ajuste | Hallazgo | Severidad |
|---|---|---|---|
| 1 | Dar un punto de entrada visible al historial, a la comparación y a la exportación desde la ventana principal | 6.1 | 4 |
| 2 | Confirmar al usuario cuando copia un resultado y avisar cuando no hay nada que copiar | 1.1 | 3 |
| 3 | Evitar que se pierdan los datos ingresados al cambiar de herramienta | 3.1 | 3 |
| 4 | Hacer visible en el historial la nota editada y confirmar que se guardó | 1.2 | 3 |
| 5 | Ampliar el menú Ayuda con guía rápida, atajos y ayuda contextual | 10.1 | 3 |

**Resumen por heurística**

| Heurística | Hallazgos | Severidad máxima |
|---|---|---|
| H1. Visibilidad del estado del sistema | 5 | 3 |
| H2. Coincidencia entre el sistema y el mundo real | 3 | 2 |
| H3. Control y libertad del usuario | 2 | 3 |
| H4. Consistencia y estándares | 4 | 2 |
| H5. Prevención de errores | 2 | 2 |
| H6. Reconocer en lugar de recordar | 4 | 4 |
| H7. Flexibilidad y eficiencia de uso | 4 | 2 |
| H8. Diseño estético y minimalista | 2 | 2 |
| H9. Ayudar a reconocer, diagnosticar y recuperarse de errores | 4 | 2 |
| H10. Ayuda y documentación | 2 | 3 |

---

## 3. Evaluación por heurística

### H1. Visibilidad del estado del sistema

**Aciertos:** la barra de estado muestra "Lista para usar" y existe `mostrar_mensaje_estado` con tiempo de expiración (`ventana_principal.py`). Además, `ejecutar_con_progreso_ui` muestra un indicador si el cálculo tarda más de 0,5 s (`widget_herramienta.py`).

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 1.1 | `widget_herramienta.py` · `copiar_al_portapapeles`, botón "Copiar resultado" | Al copiar no hay ninguna confirmación. Si no hay resultado, el botón no hace nada y no explica por qué. | 3 | Cambiar el texto del botón a "Copiado" durante 2 s. Deshabilitar el botón hasta que exista un resultado, o mostrar "Aún no hay resultado para copiar". |
| 1.2 | `panel_historial.py` · `_refrescar_lista` | Cada ítem se muestra como `herramienta - timestamp`. La nota editada no aparece en el texto, así que tras "Anotar entrada" no hay ningún cambio visible. | 3 | Incluir la nota (o una marca visual de que existe) en el ítem y mostrar "Nota guardada" en la barra de estado. |
| 1.3 | `panel_historial.py` · `_editar_nota_seleccionada` | Si hay 0 o más de 1 ítem seleccionado, no ocurre nada y no se explica. | 2 | Deshabilitar la acción hasta que haya exactamente una selección, con tooltip "Seleccione una sola entrada". |
| 1.4 | `widget_herramienta.py` · `ejecutar_con_progreso_ui` | La espera usa `hilo.join()` en el hilo de la interfaz, lo que puede congelar la ventana. El indicador solo ayuda si `progress.py` se muestra sin depender del bucle de eventos (por verificar). | 2 | Ejecutar la tarea en `QThread` o `QRunnable` y reportar el progreso mediante señales. |
| 1.5 | `ventana_principal.py` · `setWindowTitle` | El título es siempre "ChuspaCalc"; no indica qué herramienta está activa. | 1 | Mostrar "Nombre de la herramienta - ChuspaCalc" al cambiar de herramienta. |

### H2. Coincidencia entre el sistema y el mundo real

**Aciertos:** menús, botones y mensajes en español; cada herramienta muestra nombre y descripción corta en su encabezado.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 2.1 | `dialogo_comparar_historial.py` · `_formatear_entrada` | Muestra las claves internas del diccionario tal cual (por ejemplo `expresion`) y todos los valores con el mismo peso. | 2 | Usar etiquetas legibles ("Expresión", "Fecha y hora", "Herramienta", "Nota") y un formato de fecha local. |
| 2.2 | `dialogo_comparar_historial.py` · `_crear_panel` | Los paneles se titulan "Entrada 1" y "Entrada 2", sin herramienta ni fecha. | 2 | Titular cada panel con herramienta y fecha, por ejemplo "Entrada 1: Ley de Ohm · 03/12/2026 10:15". |
| 2.3 | `dialogo_preview_exportacion.py` · `_actualizar_visor` | Los botones "Ver crudo" / "Ver preliminar" usan jerga, y el formato aparece como "[CSV]". | 1 | Renombrar a "Ver texto original" / "Ver tabla". |

### H3. Control y libertad del usuario

**Aciertos:** la vista previa ofrece "Cancelar" y "Confirmar exportación" (`cancelar_exportacion`), y alternar entre vistas es reversible.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 3.1 | `ventana_principal.py` · `mostrar_herramienta` | Al abrir otra herramienta se elimina la anterior (`removeWidget` + `deleteLater`). Los datos ingresados se pierden sin aviso y no hay forma de volver. | 3 | Conservar las herramientas abiertas (pestañas o caché por herramienta) o guardar y restaurar sus entradas. Como mínimo, avisar si hay datos sin guardar. |
| 3.2 | `panel_historial.py` · `_editar_nota_seleccionada` | La nota se sobrescribe sin opción de deshacer. | 1 | Ofrecer "Restaurar nota anterior" o pedir confirmación al dejar la nota vacía. |

### H4. Consistencia y estándares

**Aciertos:** `WidgetHerramienta` da a todas las herramientas el mismo encabezado, separador y botón de copiar; `mensajes.py` centraliza los errores.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 4.1 | `widget_herramienta.py` · estilo del encabezado | Usa un fondo fijo (`#EAEAEA`) sin definir el color del texto. Con un tema oscuro del sistema el texto podría quedar con bajo contraste (por verificar). | 2 | Usar colores de la paleta de Qt o definir fondo y texto juntos. |
| 4.2 | `widget_herramienta.py` y `dialogo_preview_exportacion.py` | La misma acción se llama "Copiar resultado" en un sitio y "Copiar" en otro. | 1 | Unificar la etiqueta. |
| 4.3 | `dialogo_preview_exportacion.py` · `_mostrar_error` | Usa `QMessageBox.warning` directamente, mientras el resto de las pantallas usa las funciones de `mensajes.py`. | 1 | Reutilizar `mensajes.py` para que ícono y tono sean iguales. |
| 4.4 | `mensajes.py` · `mostrar_error_contextualizado` | `ErrorParametros` se muestra como advertencia y `ErrorValidacion` como error crítico, aunque ambos son datos inválidos. | 1 | Definir y documentar un criterio único de severidad visual. |

### H5. Prevención de errores

**Aciertos:** la vista previa permite revisar antes de exportar; `_validar_entradas` comprueba los datos del diálogo de comparación; el panel consulta el historial antes de limpiar la lista.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 5.1 | `dialogo_comparar_historial.py` · `__init__` | Ante entradas inválidas muestra un error y abre igualmente el diálogo con "No hay datos disponibles". | 2 | No abrir el diálogo si los datos no son válidos, y habilitar "Comparar" solo cuando haya exactamente 2 entradas seleccionadas. |
| 5.2 | `dialogo_preview_exportacion.py` · "Confirmar exportación" | El diálogo no indica destino, nombre ni tamaño de lo que se va a exportar. | 2 | Añadir sobre el visor un resumen: formato, destino y número de filas. |

### H6. Reconocer en lugar de recordar

**Aciertos:** la vista previa muestra el contenido final antes de exportar; los menús agrupan las herramientas por carrera.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 6.1 | `ventana_principal.py` · menús Archivo, Carrera, Herramientas y Ayuda | La búsqueda en `src/` y `tests/` no encontró uso de `PanelHistorial`, `DialogoCompararHistorial` ni `DialogoPreviewExportacion` fuera de sus propios archivos y de los tests. Ningún menú de la ventana principal abre el historial, la comparación ni la exportación. Salvo carga dinámica por nombre (a confirmar con el equipo), son funciones sin punto de entrada visible. | 4 | Añadir un menú "Historial" (ver historial, comparar entradas) y la opción "Archivo → Exportar resultado…" que abra la vista previa. |
| 6.2 | `ventana_principal.py` · `_configurar_atajos_teclado` | Hay atajos Ctrl+1 a Ctrl+9 para herramientas recientes, pero en este archivo nada indica qué herramienta corresponde a cada número. | 2 | Mostrar un submenú "Recientes" con el atajo visible junto a cada herramienta. |
| 6.3 | `ventana_principal.py` · `_configurar_area_central` | Al iniciar, el área central está vacía y solo se lee "Lista para usar". | 2 | Pantalla de inicio con herramientas recientes y acceso al historial. |
| 6.4 | `panel_historial.py` · `_refrescar_lista` | Cada ítem solo dice herramienta y fecha, sin los datos del cálculo. Para saber de qué trataba hay que abrirlo. | 2 | Mostrar un resumen del cálculo (por ejemplo expresión y resultado) en el ítem o en un panel de detalle. |

### H7. Flexibilidad y eficiencia de uso

**Aciertos:** los atajos Ctrl+1 a Ctrl+9 permiten volver rápido a las herramientas recientes.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 7.1 | `widget_herramienta.py` · `btn_copiar` | El botón de copiar no tiene atajo de teclado. | 2 | Asignar un atajo (por ejemplo `Ctrl+Shift+C`) y mostrarlo en el tooltip. |
| 7.2 | `dialogo_preview_exportacion.py` · botones | Ningún botón se marca como predeterminado. Es probable que Enter active "Ver crudo", el primer botón creado, en lugar de confirmar (por verificar). | 1 | `_btn_confirmar.setDefault(True)` y atajos para copiar y alternar la vista. |
| 7.3 | `ventana_principal.py` · `accion_salir` | "Salir" no tiene el atajo estándar. | 1 | `accion_salir.setShortcut(QKeySequence.StandardKey.Quit)`. |
| 7.4 | `ventana_principal.py` · menús | Las herramientas solo se encuentran navegando los menús; no hay buscador. | 2 | Añadir un buscador de herramientas o una paleta de comandos (por ejemplo `Ctrl+K`). |

### H8. Diseño estético y minimalista

**Aciertos:** encabezado limpio con nombre y descripción; la vista previa usa fuente monoespaciada sin ajuste de línea, lo que mantiene las columnas alineadas.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 8.1 | `dialogo_comparar_historial.py` · `_formatear_entrada` | Muestra todos los campos (salvo `id`) con la misma jerarquía y no resalta qué cambia entre las dos entradas. | 2 | Resaltar los campos que difieren y ofrecer "Mostrar solo diferencias". |
| 8.2 | `widget_herramienta.py` · encabezado | La descripción en cursiva sobre fondo gris puede resultar poco legible. | 1 | Usar peso y tamaño normales con color de texto secundario. |

### H9. Ayudar a reconocer, diagnosticar y recuperarse de errores

**Aciertos:** los errores de cálculo y validación incluyen una indicación de qué hacer; el panel conserva la lista visible si falla la consulta; la vista previa vuelve al texto original si no puede procesarlo.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 9.1 | `mensajes.py` · rama `ErrorValidacion` | Siempre añade "Verifique que los valores estén dentro del rango permitido", aunque el error no sea de rango (por ejemplo "La entrada 1 del historial no es válida"). | 2 | Dejar que cada excepción aporte su sugerencia, o usar un texto neutro como "Revise los datos e intente de nuevo". |
| 9.2 | `mensajes.py` · rama "Error inesperado" | Muestra el texto crudo de la excepción, sin decir qué hacer ni cómo reportarlo. | 2 | Mensaje claro con acción sugerida y los detalles técnicos en "Mostrar detalles" (`setDetailedText`). |
| 9.3 | `dialogo_preview_exportacion.py` · `_mostrar_error` | Inserta el texto técnico de la excepción en el cuerpo del mensaje. | 1 | Mover el detalle técnico a `setDetailedText`. |
| 9.4 | `widget_herramienta.py` · `ejecutar_con_progreso_ui` | Al fallar muestra el error con `parent=None` y devuelve `None` sin avisar al llamador. | 1 | Pasar la ventana activa como `parent` y documentar el valor devuelto. |

### H10. Ayuda y documentación

**Aciertos:** existe el menú Ayuda con "Acerca de"; cada herramienta muestra una descripción corta.

| ID | Archivo / pantalla | Hallazgo | Sev. | Recomendación |
|---|---|---|---|---|
| 10.1 | `ventana_principal.py` · menú Ayuda | Solo contiene "Acerca de": no hay guía de uso, lista de atajos ni ayuda por herramienta. | 3 | Añadir "Guía rápida" y "Atajos de teclado" (con Ctrl+1 a Ctrl+9) y un enlace a la documentación. |
| 10.2 | `widget_herramienta.py`, `dialogo_preview_exportacion.py`, `panel_historial.py` | Ningún control define tooltips (`setToolTip`) en estos archivos. | 2 | Añadir tooltips a "Copiar resultado", "Ver crudo", "Confirmar exportación" y a la edición de notas. |

---

## 4. Próximos pasos sugeridos

1. Confirmar con el equipo si el historial, la comparación y la exportación se integran por otra vía (hallazgo 6.1).
2. Verificar los hallazgos marcados "por verificar" (1.4, 4.1, 7.2) ejecutando la aplicación.
3. Contrastar las severidades con 2 o 3 evaluadores más, o con una prueba corta con usuarios reales.
4. Abrir issues separados para los 5 ajustes del resumen ejecutivo, priorizados por severidad.