# Auditoría de accesibilidad y ergonomía de la GUI (PySide6)

Evaluación sistemática de las vistas de `src/chuspacalc/ui/` desde el punto de
vista de usuarios que navegan con teclado, que necesitan ampliar la tipografía
o que trabajan en resoluciones reducidas.

## Alcance y método

Se revisó el código de las vistas principales y de los diálogos, junto con el
arranque de la aplicación, que es donde se aplica la escala tipográfica:

| Archivo | Rol |
|---|---|
| `src/chuspacalc/ui/ventana_principal.py` | Ventana, menús, barra de estado y atajos |
| `src/chuspacalc/ui/widget_herramienta.py` | Clase base de todas las herramientas |
| `src/chuspacalc/ui/panel_historial.py` | Lista de cálculos y edición de notas |
| `src/chuspacalc/ui/panel_estadisticas_uso.py` | Tabla de estadísticas |
| `src/chuspacalc/ui/dialogo_acerca_de.py` | Diálogo informativo con enlace |
| `src/chuspacalc/ui/dialogo_comparar_historial.py` | Comparación de entradas |
| `src/chuspacalc/ui/dialogo_preview_exportacion.py` | Vista previa de exportación |
| `src/chuspacalc/ui/mensajes.py` | Errores, advertencias y confirmaciones |
| `src/chuspacalc/app.py` y `src/chuspacalc/config/loader.py` | Escala de fuente global |

El método fue la lectura del código buscando las APIs de Qt que habilitan
accesibilidad (`setAccessibleName`, `setTabOrder`, `setBuddy`, mnemónicos,
`setShortcut`, `setDefault`, `setToolTip`) y la inspección de los puntos donde
se fijan tamaños, colores y textos.

## Resumen de hallazgos

| # | Hallazgo | Severidad | Archivo |
|---|---|---|---|
| 1 | El encabezado de las herramientas fija 14 pt absolutos e ignora la escala de fuente | Alta | `widget_herramienta.py` |
| 2 | La escala de fuente no se puede cambiar desde la interfaz | Alta | `config/loader.py`, `app.py` |
| 3 | Color de fondo fijo claro en el encabezado, con riesgo de contraste insuficiente | Alta | `widget_herramienta.py` |
| 4 | Ningún widget declara nombre accesible | Alta | todo `src/chuspacalc/ui/` |
| 5 | Los menús no tienen mnemónicos | Media | `ventana_principal.py` |
| 6 | Los atajos `Ctrl+1`–`Ctrl+9` son invisibles para el usuario | Media | `ventana_principal.py` |
| 7 | Ningún botón declara botón por defecto, tooltip ni atajo | Media | todo `src/chuspacalc/ui/` |
| 8 | No se define orden de tabulación en ninguna vista | Media | todo `src/chuspacalc/ui/` |
| 9 | Copiar al portapapeles no da retroalimentación | Media | `widget_herramienta.py` |
| 10 | La ventana no declara tamaño mínimo | Baja | `ventana_principal.py` |
| 11 | Las entradas del historial no muestran unidades ni nota | Baja | `panel_historial.py` |
| 12 | La vista previa fuerza desplazamiento horizontal | Baja | `dialogo_preview_exportacion.py` |

## Escalado de fuente

`src/chuspacalc/app.py` aplica la escala global al arrancar: lee el factor con
`load_font_scale()` y multiplica el tamaño de la fuente base de la aplicación.

```python
font_scale = load_font_scale()
base_font = app.font()
base_font.setPointSizeF(base_font.pointSizeF() * font_scale)
app.setFont(base_font)
```

`src/chuspacalc/config/loader.py` admite tres factores en
`FONT_SCALE_OPTIONS = [1.0, 1.25, 1.5]`, con `1.0` por defecto, y cae a ese
valor si el archivo de configuración no existe, no se puede leer o trae un
factor fuera de la lista. El mecanismo en sí es correcto.

**Hallazgo 1.** `widget_herramienta.py` construye el título del encabezado con
un tamaño absoluto:

```python
fuente_titulo = QFont()
fuente_titulo.setPointSize(14)
```

Una `QFont()` recién creada no parte de la fuente de la aplicación, y
`setPointSize(14)` fija el tamaño en puntos. El resultado es que el título de
cada herramienta se queda en 14 pt aunque el usuario elija escala 1,25 o 1,5:
el resto de la interfaz crece y el encabezado no. Lo mismo ocurre con
`fuente_descripcion`, que al no heredar la fuente base pierde cualquier ajuste
que el usuario haya configurado.

**Hallazgo 2.** `config/loader.py` define `save_font_scale()` con validación de
la escala, pero **ninguna vista la invoca**. No existe un diálogo de
preferencias ni una entrada de menú que permita cambiar el factor. Para ampliar
la tipografía el usuario tiene que editar a mano el `config.yaml` del directorio
de configuración, algo que no está al alcance de quien necesita precisamente esa
ayuda. La función queda como código muerto hasta que exista esa pantalla.

## Navegación por teclado

**Hallazgo 5.** Los cuatro menús de `ventana_principal.py` se crean sin
mnemónicos:

```python
menu_archivo = barra.addMenu("Archivo")
self._menu_carrera = barra.addMenu("Carrera")
self._menu_herramientas = barra.addMenu("Herramientas")
menu_ayuda = barra.addMenu("Ayuda")
```

Sin el prefijo `&` no hay `Alt`+letra para abrirlos. Quien no usa ratón solo
puede llegar a la barra de menús con `F10` y luego moverse con flechas, lo que
es más lento y no está documentado en la interfaz.

**Hallazgo 6.** `_configurar_atajos_teclado()` registra nueve atajos de
`Ctrl+1` a `Ctrl+9` para herramientas recientes, pero esos atajos no aparecen en
ningún menú ni en la barra de estado. Un usuario no tiene forma de descubrirlos
dentro de la aplicación. Además, la acción `Salir` se crea sin
`setShortcut(QKeySequence.Quit)`, de modo que el `Ctrl+Q` habitual no funciona.

**Hallazgo 7.** En todo `src/chuspacalc/ui/` no hay una sola llamada a
`setShortcut`, `setDefault` ni `setToolTip`. En
`dialogo_preview_exportacion.py` conviven cuatro botones —alternar vista,
copiar, cancelar y confirmar— y ninguno se marca como predeterminado, así que
al abrir el diálogo la tecla `Enter` no tiene una acción previsible. El cierre
con `Esc` sí funciona, porque `QDialog` lo trae de fábrica.

El mismo problema aparece en `mensajes.py`, en el diálogo de confirmación: los
botones "Sí" y "No" se agregan con `addButton` sin llamar a `setDefaultButton`,
de modo que `Enter` no confirma ni cancela de forma definida.

**Hallazgo 8.** Tampoco hay ninguna llamada a `setTabOrder` en el paquete. El
recorrido con `Tab` queda en el orden en que se crean los widgets, que no
siempre coincide con el orden visual. En `widget_herramienta.py`, por ejemplo,
el botón "Copiar resultado" se agrega al layout después del área de contenido,
pero el área de contenido la llenan las subclases más tarde, así que el orden
real depende de cada herramienta y no está controlado.

## Etiquetas, unidades y nombres accesibles

**Hallazgo 4.** No hay ninguna llamada a `setAccessibleName` ni
`setAccessibleDescription` en `src/`. Un lector de pantalla anuncia los
controles por su texto visible, y donde no hay texto —como el visor de
`dialogo_preview_exportacion.py` o la tabla de `panel_estadisticas_uso.py`— no
anuncia nada útil. Tampoco se usa `setBuddy` para asociar etiquetas con sus
campos, que es lo que permite que el lector lea la etiqueta al enfocar el campo.

**Hallazgo 11.** En `panel_historial.py` cada entrada se arma así:

```python
item = QListWidgetItem(f"{entrada['herramienta']} - {entrada['timestamp']}")
```

La nota que el usuario escribe con `_editar_nota_seleccionada()` se guarda pero
no se muestra en la lista, y tampoco se ven el resultado ni sus unidades. El
usuario tiene que abrir el diálogo de edición para recordar qué anotó.

**Hallazgo 12.** `dialogo_preview_exportacion.py` configura el visor con
`setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)`. Con escala de fuente 1,5
o en pantallas angostas, las tablas obligan a desplazarse en horizontal para
leer una fila completa.

## Contraste

**Hallazgo 3.** `widget_herramienta.py` fija el fondo del encabezado:

```python
encabezado.setStyleSheet("""
    background-color: #EAEAEA;
    padding: 10px;
    border-radius: 5px;
""")
```

El color de fondo es fijo y claro, pero **el color del texto no se fija**: lo
heredan `label_nombre` y `label_descripcion` del tema activo. En un sistema con
tema oscuro, Qt pinta el texto en un tono claro sobre ese gris claro, y el
contraste cae muy por debajo del 4,5:1 que pide WCAG para texto normal. El
encabezado es, además, el único lugar de la herramienta donde se indica qué se
está calculando.

`dialogo_comparar_historial.py` usa `setStyleSheet("font-weight: bold;")`, que
no toca colores y por lo tanto no presenta este riesgo.

## Claridad de los mensajes de error

Esta es la parte más sólida de la interfaz. `mensajes.py` concentra los
diálogos y `mostrar_error_contextualizado()` elige el título y el texto según el
tipo de excepción, recorriendo toda la jerarquía de clases y no solo la clase
concreta:

- `ErrorParametros` se muestra como advertencia con el título "Parámetros inválidos".
- `ErrorCalculo` agrega "Revise los valores ingresados e intente nuevamente".
- `ErrorValidacion` agrega "Verifique que los valores estén dentro del rango permitido".
- Cualquier otra excepción cae en "Error inesperado" con su texto original.

Como los validadores de `error_validacion.py` producen mensajes que nombran el
parámetro y el valor recibido, el usuario termina viendo algo accionable, por
ejemplo "El valor de 'area' debe ser mayor que cero (valor recibido: 0.0)".

Las vistas enganchan esa función en los puntos correctos: `panel_historial.py`
la usa al refrescar y al editar notas, `widget_herramienta.py` al copiar,
`ventana_principal.py` al ejecutar un atajo y `dialogo_acerca_de.py` al abrir
un enlace. Ninguna excepción escapa al bucle de eventos de Qt.

Quedan dos huecos:

**Hallazgo 9.** En `widget_herramienta.copiar_al_portapapeles()`, si
`obtener_resultado_formateado()` devuelve una cadena vacía no se copia nada y
tampoco se avisa. El usuario pulsa el botón y no ocurre nada visible, sin saber
si falló o si no había resultado.

El diálogo de `dialogo_preview_exportacion.py` informa los errores con
`QMessageBox.warning` propio en lugar de reutilizar `mensajes.py`, lo que
desaprovecha la contextualización por tipo de excepción.

## Lista priorizada de mejoras

### Prioridad alta

1. **Derivar las fuentes de la fuente de la aplicación** en
   `widget_herramienta.py`: partir de `QApplication.font()` y ajustar el tamaño
   en forma relativa, por ejemplo multiplicando `pointSizeF()`, en lugar de
   `QFont()` con `setPointSize(14)`. Así el encabezado acompaña las escalas
   1,25 y 1,5.
2. **Fijar el color de texto junto al de fondo** en el encabezado de
   `widget_herramienta.py`, o mejor, usar los roles de paleta de Qt en vez de un
   color fijo, para que el encabezado siga el tema del sistema.
3. **Exponer la escala de fuente en la interfaz**: una entrada de menú o un
   diálogo de preferencias en `ventana_principal.py` que llame a
   `save_font_scale()` de `config/loader.py`, que hoy no tiene ningún llamador.
4. **Declarar nombres accesibles** con `setAccessibleName` en los controles sin
   texto visible: el visor de `dialogo_preview_exportacion.py`, la tabla de
   `panel_estadisticas_uso.py` y la lista de `panel_historial.py`.

### Prioridad media

5. **Agregar mnemónicos** a los cuatro menús de `ventana_principal.py`:
   `"&Archivo"`, `"&Carrera"`, `"&Herramientas"`, `"A&yuda"`.
6. **Dar a `Salir` su atajo estándar** con
   `accion_salir.setShortcut(QKeySequence.StandardKey.Quit)` en
   `ventana_principal.py`.
7. **Hacer visibles los atajos `Ctrl+1`–`Ctrl+9`** mostrándolos como acciones en
   el menú Herramientas de `ventana_principal.py`, para que Qt dibuje la
   combinación junto al nombre.
8. **Marcar el botón predeterminado** en `dialogo_preview_exportacion.py`
   (`self._btn_confirmar.setDefault(True)`) y en el diálogo de confirmación de
   `mensajes.py` (`caja.setDefaultButton(boton_si)`).
9. **Definir el orden de tabulación** con `setTabOrder` en
   `widget_herramienta.py` y en `dialogo_preview_exportacion.py`.
10. **Avisar cuando no hay resultado que copiar** en
    `widget_herramienta.copiar_al_portapapeles()`, con un mensaje en la barra de
    estado o una advertencia.
11. **Agregar tooltips** a los botones de `dialogo_preview_exportacion.py` y al
    botón "Copiar resultado" de `widget_herramienta.py`.

### Prioridad baja

12. **Declarar un tamaño mínimo** de ventana con `setMinimumSize` en
    `ventana_principal.py`, que hoy solo llama a `resize(1000, 700)`.
13. **Mostrar la nota y el resultado con sus unidades** en los ítems de
    `panel_historial.py`.
14. **Permitir el ajuste de línea** en el visor de
    `dialogo_preview_exportacion.py`, o al menos ofrecerlo como opción.
15. **Reutilizar `mensajes.py`** en `dialogo_preview_exportacion.py` en lugar de
    llamar a `QMessageBox.warning` directamente.

## Lo que ya está bien resuelto

- El manejo de errores está centralizado en `mensajes.py` y contextualizado por
  tipo de excepción, con sugerencias de acción.
- Ninguna excepción escapa al bucle de eventos: las vistas capturan y muestran.
- Los mensajes de validación identifican el parámetro y el valor recibido.
- El mecanismo de escala de fuente de `config/loader.py` valida el factor y cae
  a un valor seguro ante cualquier error de lectura.
- `dialogo_acerca_de.py` valida el esquema de los enlaces antes de abrirlos y
  avisa si el navegador no responde.
- Los diálogos heredan de `QDialog`, así que `Esc` los cierra.

## Cómo verificar los hallazgos

Para reproducir los problemas de escalado y contraste:

1. Crear o editar el `config.yaml` del directorio de configuración del usuario
   con `font_scale: 1.5`.
2. Iniciar la aplicación con `python -m chuspacalc` y abrir cualquier
   herramienta.
3. Comparar el tamaño del título del encabezado con el del resto de los
   controles: el encabezado no crece.
4. Repetir con el tema oscuro del sistema activado y observar el contraste del
   encabezado.

Para los problemas de teclado, navegar la aplicación sin ratón: `Alt` no abre
los menús, `Ctrl+Q` no cierra y en el diálogo de vista previa `Enter` no tiene
una acción definida.
