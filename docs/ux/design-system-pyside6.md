# Design System y tokens QSS de la interfaz PySide6

> **Issue:** #2411 · **Alcance:** diseño de experiencia de usuario (UX)
>
> Este documento define los tokens visuales (color, tipografía y espaciado), las reglas de los componentes principales y un bloque QSS de referencia para la interfaz de ChuspaCalc.
> Es una **guía de referencia**: no modifica el código. Su adopción en `src/chuspacalc/ui/` corresponde a issues posteriores.
> Se apoya en [`../auditoria-accesibilidad-gui.md`](../auditoria-accesibilidad-gui.md).
> **Fecha de revisión:** 3 de diciembre de 2026.

## 1. Punto de partida: estado actual de la interfaz

Hallazgos verificados en el código al redactar este documento:

| Observación | Dónde | Consecuencia para el diseño |
|---|---|---|
| No existe ningún archivo `.qss` ni `.css` en el repositorio | Todo el repositorio | El QSS de este documento es una propuesta nueva y no contradice un tema existente |
| La escala de fuente global admite solo `1.0`, `1.25` y `1.5` (por defecto `1.0`) | `config/loader.py` (`FONT_SCALE_OPTIONS`) | La escala tipográfica debe expresarse como **múltiplos de la fuente base** |
| `app.py` multiplica el tamaño de la fuente base por `load_font_scale()` y la aplica con `app.setFont` | `app.py` | Todo texto que herede la fuente de la aplicación crece con la escala |
| El título del encabezado fija `setPointSize(14)` en valores absolutos | `ui/widget_herramienta.py` | Ese texto **no** crece con la escala (hallazgo 1 de la auditoría) |
| El encabezado usa el fondo fijo `#EAEAEA` sin definir color de texto | `ui/widget_herramienta.py` | Con un tema oscuro del sistema, el texto heredado podría tener contraste insuficiente (hallazgo 3 de la auditoría) |
| Al menos 14 herramientas pintan sus errores con `setStyleSheet("color: red;")` | `modulos/*/herramienta_*.py` | Falta un estilo de error único. El rojo puro `#FF0000` no cumple WCAG AA (ver sección 3.4) |
| Los errores se muestran por dos canales: etiqueta en línea y `QMessageBox` | `ui/mensajes.py` y herramientas | Las reglas de la sección 7.3 ordenan cuándo usar cada canal |
| Las herramientas usan `QLineEdit` para casi todas las entradas numéricas y `QDoubleSpinBox` en la combinación de cargas | `modulos/**/herramienta_*.py` | Las reglas de campos numéricos cubren ambos controles |

## 2. Principios

1. **Un solo origen de verdad.** Cada color, tamaño y espacio se define como un token con nombre, no como un valor suelto en cada archivo.
2. **Contraste suficiente siempre.** Todo texto cumple WCAG 2.1 nivel AA y todo borde o indicador de foco cumple 3:1.
3. **El color nunca es el único mensaje.** Un error se identifica por texto y color a la vez.
4. **La tipografía escala con la preferencia del usuario.** Ningún tamaño de texto se fija en valores absolutos.
5. **Fondo y texto se definen juntos.** Si un estilo fija un color de fondo, fija también el color del texto, para evitar combinaciones ilegibles con temas del sistema.

## 3. Tokens de color

### 3.1 Criterios WCAG AA aplicados

| Elemento | Relación mínima |
|---|---|
| Texto normal (menos de 18 pt, o menos de 14 pt en negrita) | 4.5:1 |
| Texto grande (18 pt o más, o 14 pt o más en negrita) | 3:1 |
| Bordes de campos, iconos e indicador de foco (componentes de interfaz) | 3:1 |

Los controles deshabilitados están exentos de estos mínimos, pero conviene mantenerlos legibles.

### 3.2 Tema claro (referencia)

Las relaciones de contraste se calcularon con la fórmula de luminancia relativa de WCAG 2.1 (ver sección 9).

| Token | Hex | Uso | Sobre | Contraste |
|---|---|---|---|---|
| `color-fondo` | `#FFFFFF` | Fondo de ventana y campos | — | — |
| `color-superficie` | `#F3F4F6` | Campos de solo lectura, paneles | — | — |
| `color-encabezado` | `#EAEAEA` | Encabezado de herramienta (valor actual) | — | — |
| `color-texto` | `#1F2933` | Texto principal | `color-fondo` | 14.76:1 |
| `color-texto` | `#1F2933` | Texto principal | `color-superficie` | 13.41:1 |
| `color-texto` | `#1F2933` | Texto principal | `color-encabezado` | 12.26:1 |
| `color-texto-secundario` | `#4B5563` | Ayudas y descripciones | `color-fondo` | 7.56:1 |
| `color-texto-secundario` | `#4B5563` | Ayudas y descripciones | `color-encabezado` | 6.28:1 |
| `color-primario` | `#1D4ED8` | Acción principal, foco | `color-fondo` | 6.70:1 |
| `color-texto-sobre-primario` | `#FFFFFF` | Texto en botón primario | `color-primario` | 6.70:1 |
| `color-exito` | `#166534` | Confirmaciones | `color-fondo` | 7.13:1 |
| `color-advertencia` | `#92400E` | Avisos | `color-fondo` | 7.09:1 |
| `color-error` | `#B91C1C` | Errores | `color-fondo` | 6.47:1 |
| `color-error` | `#B91C1C` | Errores | `color-superficie` | 5.88:1 |
| `color-error` | `#B91C1C` | Errores | `color-encabezado` | 5.38:1 |
| `color-borde` | `#6B7280` | Borde de campos y botones | `color-fondo` | 4.83:1 |
| `color-foco` | `#1F2933` | Indicador de foco en botones primarios | `color-fondo` | 14.76:1 |

Todos los pares de texto superan 4.5:1 y todos los bordes superan 3:1.

### 3.3 Tema oscuro (referencia)

Mismos nombres de token con valores alternativos, para aplicaciones o sistemas con tema oscuro.

| Token | Hex | Sobre | Contraste |
|---|---|---|---|
| `color-fondo` | `#111827` | — | — |
| `color-superficie` | `#1F2937` | — | — |
| `color-texto` | `#F3F4F6` | `color-fondo` | 16.12:1 |
| `color-texto` | `#F3F4F6` | `color-superficie` | 13.34:1 |
| `color-texto-secundario` | `#9CA3AF` | `color-fondo` | 6.99:1 |
| `color-primario` | `#93C5FD` | `color-fondo` | 9.84:1 |
| `color-texto-sobre-primario` | `#111827` | `color-primario` | 9.84:1 |
| `color-exito` | `#86EFAC` | `color-fondo` | 12.63:1 |
| `color-advertencia` | `#FCD34D` | `color-fondo` | 12.30:1 |
| `color-error` | `#FCA5A5` | `color-fondo` | 9.35:1 |
| `color-error` | `#FCA5A5` | `color-superficie` | 7.73:1 |
| `color-borde` | `#9CA3AF` | `color-fondo` | 6.99:1 |

### 3.4 Valor que se reemplaza

Los errores actuales usan `color: red`, es decir `#FF0000`:

| Combinación | Contraste | Resultado WCAG AA (texto normal) |
|---|---|---|
| `#FF0000` sobre `#FFFFFF` | 4.00:1 | No cumple |
| `#FF0000` sobre `#EAEAEA` | 3.32:1 | No cumple |
| `#B91C1C` (`color-error`) sobre `#FFFFFF` | 6.47:1 | Cumple |

### 3.5 Reglas de uso del color

- Usar siempre el token por su función, no por su apariencia. Los colores de éxito, advertencia y error no se usan como decoración.
- Un estado se comunica con color **y** texto (por ejemplo el prefijo "Error:"), nunca solo con color.
- No combinar tokens que no figuren en las tablas de contraste. Si se necesita un par nuevo, calcular su relación primero.

## 4. Tipografía

### 4.1 Escala relativa

La fuente base es la fuente de la aplicación **después** de aplicar `load_font_scale()`. Cada nivel es un múltiplo de esa base, de modo que toda la jerarquía crece junto con la preferencia del usuario.

| Token | Múltiplo | Uso | Peso |
|---|---|---|---|
| `texto-caption` | 0.85 | Notas al pie, textos secundarios cortos | Normal |
| `texto-cuerpo` | 1.00 | Etiquetas, campos, ayudas, botones | Normal |
| `texto-subtitulo` | 1.15 | Títulos de sección dentro de una herramienta | Negrita |
| `texto-titulo` | 1.40 | Nombre de la herramienta en el encabezado | Negrita |

El múltiplo `1.40` reproduce el título actual de 14 pt cuando la fuente base mide 10 pt.

### 4.2 Resultado con cada escala de `load_font_scale`

Ejemplo con una fuente base de 10 pt (el valor real depende del sistema operativo):

| Token | Escala 1.0 | Escala 1.25 | Escala 1.5 |
|---|---|---|---|
| `texto-caption` | 8.5 pt | 10.6 pt | 12.8 pt |
| `texto-cuerpo` | 10.0 pt | 12.5 pt | 15.0 pt |
| `texto-subtitulo` | 11.5 pt | 14.4 pt | 17.3 pt |
| `texto-titulo` | 14.0 pt | 17.5 pt | 21.0 pt |

### 4.3 Cómo aplicarla en código

QSS no calcula tamaños relativos a la fuente de la aplicación de forma fiable, por lo que los tamaños se aplican en Python partiendo de la fuente de la aplicación:

```python
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication

MULTIPLOS_TEXTO = {
    "caption": 0.85,
    "cuerpo": 1.00,
    "subtitulo": 1.15,
    "titulo": 1.40,
}


def fuente_token(nombre: str, negrita: bool = False) -> QFont:
    """Devuelve la fuente de un token partiendo de la fuente de la aplicación."""
    fuente = QFont(QApplication.font())
    fuente.setPointSizeF(fuente.pointSizeF() * MULTIPLOS_TEXTO[nombre])
    fuente.setBold(negrita)
    return fuente
```

Con este patrón el título de `WidgetHerramienta` usaría `fuente_token("titulo", negrita=True)` en lugar de `setPointSize(14)`.

### 4.4 Reglas

- No fijar tamaños en puntos ni píxeles absolutos. Partir siempre de la fuente de la aplicación.
- La negrita y la cursiva se reservan para jerarquía y énfasis, no para comunicar estados.
- Ningún texto de interfaz baja de `texto-caption`.

## 5. Espaciado

### 5.1 Escala

Rejilla base de 4 px.

| Token | Valor | Uso |
|---|---|---|
| `espacio-1` | 4 px | Separación mínima entre elementos relacionados |
| `espacio-2` | 8 px | Separación entre etiqueta y campo, relleno interno de campos |
| `espacio-3` | 12 px | Separación entre filas de formulario, relleno de encabezado |
| `espacio-4` | 16 px | Separación entre grupos, márgenes de ventana |
| `espacio-5` | 24 px | Separación entre secciones |
| `espacio-6` | 32 px | Separación entre bloques principales |

### 5.2 Valores actuales de referencia

| Valor actual | Dónde | Propuesta |
|---|---|---|
| `setSpacing(10)` | `herramienta_ley_ohm.py` | `espacio-3` (12 px) |
| Relleno de 10 px en el encabezado | `widget_herramienta.py` | `espacio-3` (12 px) |
| Radio de borde de 5 px en el encabezado | `widget_herramienta.py` | 6 px (reutilizado como `radio-borde`) |
| Etiquetas con `setFixedWidth(120)` | `herramienta_ley_ohm.py` | Ver sección 5.3 |

### 5.3 Anchos que deben acompañar la fuente

Los espacios en píxeles no crecen con la escala de fuente. Un ancho fijo de 120 px para etiquetas como "Resistencia (Ω)" puede quedar corto con la escala 1.5. Verificación pendiente: probar cada formulario con las tres escalas. Regla propuesta: calcular el ancho de etiqueta con `fontMetrics().horizontalAdvance(texto)` o usar un `QFormLayout`, que ajusta el ancho a la etiqueta más larga.

### 5.4 Otros valores

| Token | Valor | Uso |
|---|---|---|
| `radio-borde` | 4 px (controles) y 6 px (paneles) | Esquinas redondeadas |
| `alto-minimo-control` | 24 px de contenido | Campos y botones, para facilitar el clic y el toque |
| `grosor-borde` | 1 px normal, 2 px en foco o error | Bordes de campos |

## 6. Anatomía de un formulario de herramienta

Todas las herramientas parten de `WidgetHerramienta`, que aporta el encabezado, el separador, el área de contenido y el botón de copiar. Dentro del área de contenido, el patrón de la Ley de Ohm es la referencia.

```text
┌────────────────────────────────────────────┐
│ Ley de Ohm                       (título)  │  Encabezado: nombre + descripción
│ Calcula voltaje, corriente o resistencia…  │
├────────────────────────────────────────────┤  Separador
│ Ingresa dos valores y deja vacío el        │  1. Ayuda (texto-cuerpo, secundario)
│ tercero para calcularlo.                   │
│ Voltaje (V)      [ Dejar vacío para calc ] │  2. Filas: etiqueta + campo
│ Corriente (A)    [ Dejar vacío para calc ] │
│ Resistencia (Ω)  [ Dejar vacío para calc ] │
│ [ Calcular ]  [ Limpiar ]                  │  3. Acciones
│ Potencia (W):    [ —                     ] │  4. Resultado (solo lectura)
│ Error: «abc» no es un número válido.       │  5. Mensaje de error en línea
├────────────────────────────────────────────┤
│ [ Copiar resultado ]                       │  Acción base de la clase
└────────────────────────────────────────────┘
```

| Zona | Contenido | Regla |
|---|---|---|
| Encabezado | Nombre de la herramienta y descripción de una frase | Nombre con `texto-titulo`; descripción con `color-texto-secundario` |
| Ayuda | Una o dos frases que explican cómo completar el formulario | Siempre visible, con ajuste de línea |
| Filas de entrada | Etiqueta con unidad entre paréntesis y un campo | La unidad va en la etiqueta, no dentro del campo |
| Acciones | Acción principal y acción secundaria | Ver sección 7.1 |
| Resultado | Campos de solo lectura con marcador "—" mientras no hay cálculo | Ver sección 7.4 |
| Error en línea | Etiqueta con el estilo de error | Ver sección 7.3 |
| Copiar resultado | Botón secundario al final | Reservado para `WidgetHerramienta` |

## 7. Reglas de componentes

### 7.1 Botones

| Variante | Cuándo usarla | Estilo |
|---|---|---|
| Primario | Una sola acción principal por formulario (por ejemplo "Calcular") | Fondo `color-primario`, texto `color-texto-sobre-primario` |
| Secundario | Acciones de apoyo ("Limpiar", "Copiar resultado", "Cancelar") | Fondo `color-fondo`, texto `color-texto`, borde `color-borde` |

Reglas:

- Máximo **un botón primario** visible por formulario o diálogo.
- Orden de izquierda a derecha: primario primero y luego secundarios, salvo en diálogos de confirmación donde la acción de cierre va a la derecha.
- Etiqueta con verbo en infinitivo y de una a tres palabras ("Calcular", "Limpiar", "Exportar").
- Alto mínimo de 24 px de contenido más el relleno.
- El botón primario se marca como predeterminado con `setDefault(True)` para que `Enter` ejecute la acción principal (hallazgo 7 de la auditoría).
- Cada botón con icono o etiqueta ambigua lleva `setToolTip(...)` y un nombre accesible (`setAccessibleName(...)`).
- Estados obligatorios: normal, hover, presionado, foco visible y deshabilitado. El foco se distingue por un borde de 2 px, no solo por color de fondo.

### 7.2 Campos numéricos

- La etiqueta indica magnitud y unidad: `Voltaje (V)`, `Resistencia (Ω)`.
- Cada campo tiene un nombre accesible igual a su etiqueta y un `setBuddy` desde la etiqueta, para que el lector de pantalla y el mnemónico funcionen (hallazgo 4 de la auditoría).
- Marcador de posición breve y orientado a la acción ("Dejar vacío para calcular", "Ingrese el valor numérico"). El marcador **no sustituye** a la etiqueta.
- Los campos de resultado son de solo lectura con fondo `color-superficie` y marcador "—".
- Un campo con valor inválido se marca con borde de 2 px en `color-error` **y** muestra el mensaje en línea (regla 7.3). El borde solo no basta.
- Se acepta el separador decimal con punto. La validación rechaza texto no numérico, valores no finitos y fuera de rango, con el mensaje de la sección 7.3.
- Al limpiar el formulario se borran valores, resultado y mensaje de error.
- Para entradas con rango acotado y pocos decimales puede usarse `QDoubleSpinBox`; sigue el mismo estilo que `QLineEdit`.

### 7.3 Mensajes de error

**Elegir el canal**

| Situación | Canal |
|---|---|
| Un campo tiene un valor inválido o falta un dato | Mensaje **en línea** bajo el formulario |
| Falla el cálculo o ocurre un error inesperado | Cuadro de diálogo mediante `mensajes.py` |
| Hay que confirmar una acción destructiva | `confirmar(...)` con botones "Sí" y "No" |

`mostrar_error_contextualizado` ya aplica este criterio por tipo de excepción: `ErrorParametros` se muestra como advertencia ("Parámetros inválidos"), `ErrorCalculo` y `ErrorValidacion` como error con una sugerencia para corregir, y cualquier otra excepción como "Error inesperado".

**Redactar el mensaje**

- Estructura: `Error: <qué ocurrió>. <cómo corregirlo>` cuando la corrección no es evidente.
- Citar el valor problemático cuando ayude: `Error: «abc» no es un número válido.`
- Lenguaje claro, sin códigos internos ni nombres de excepciones.
- Siempre el prefijo "Error:" en los mensajes en línea, para que el estado no dependa del color.

**Mostrarlo**

- Etiqueta con `role="error"`, `color-error` y `setWordWrap(True)`, ubicada bajo las acciones y los resultados.
- Se borra al iniciar un nuevo cálculo y al limpiar.
- Máximo un mensaje de error visible a la vez por formulario.
- Reemplaza todos los usos de `setStyleSheet("color: red;")`.

### 7.4 Estados vacíos

Un estado vacío explica qué falta y cuál es el siguiente paso, en una o dos frases.

| Situación | Qué mostrar | Ejemplo |
|---|---|---|
| Resultado aún no calculado | Marcador "—" en el campo de solo lectura | Potencia (W): `—` |
| Formulario sin datos | Texto de ayuda visible sobre cómo empezar | "Ingresa dos valores y deja vacío el tercero para calcularlo." |
| Historial sin cálculos | Mensaje breve y la acción que lo llena | "Aún no hay cálculos. Usa una herramienta y aparecerá aquí." |
| Estadísticas sin datos | Mensaje que explica cuándo habrá información | "Todavía no hay datos de uso." |
| Vista previa sin contenido | Mensaje que explica qué falta | "No hay resultado para exportar. Realiza un cálculo primero." |

Reglas:

- Texto en `color-texto-secundario`, nunca en `color-error`: un estado vacío no es un error.
- No dejar áreas en blanco sin explicación.
- Los textos de ejemplo de esta tabla son propuestas de redacción para el equipo.

## 8. QSS de referencia

El siguiente bloque implementa el tema claro de la sección 3.2. QSS no admite variables, por lo que cada valor lleva un comentario con el nombre de su token. Para el tema oscuro basta sustituir los valores según la sección 3.3.

```css
/* ChuspaCalc - tema claro de referencia */

QWidget {
    background-color: #FFFFFF;      /* color-fondo */
    color: #1F2933;                 /* color-texto */
}

QLabel {
    background-color: transparent;
}

QLabel[role="descripcion"],
QLabel[role="ayuda"] {
    color: #4B5563;                 /* color-texto-secundario */
}

QLabel[role="descripcion"] {
    font-style: italic;
}

QLabel[role="titulo"],
QLabel[role="subtitulo"] {
    font-weight: bold;
}

QLabel[role="error"] {
    color: #B91C1C;                 /* color-error */
    font-weight: bold;
}

QLabel[role="exito"] {
    color: #166534;                 /* color-exito */
}

QLabel[role="advertencia"] {
    color: #92400E;                 /* color-advertencia */
}

QFrame#encabezadoHerramienta {
    background-color: #EAEAEA;      /* color-encabezado */
    border-radius: 6px;             /* radio-borde (panel) */
    padding: 12px;                  /* espacio-3 */
}

QLineEdit,
QDoubleSpinBox {
    background-color: #FFFFFF;      /* color-fondo */
    color: #1F2933;                 /* color-texto */
    border: 1px solid #6B7280;      /* color-borde */
    border-radius: 4px;             /* radio-borde (control) */
    padding: 4px 8px;               /* espacio-1 / espacio-2 */
    min-height: 24px;               /* alto-minimo-control */
}

QLineEdit:focus,
QDoubleSpinBox:focus {
    border: 2px solid #1D4ED8;      /* color-primario como foco */
}

QLineEdit[invalid="true"],
QDoubleSpinBox[invalid="true"] {
    border: 2px solid #B91C1C;      /* color-error */
}

QLineEdit:read-only {
    background-color: #F3F4F6;      /* color-superficie */
}

QPushButton {
    background-color: #FFFFFF;      /* color-fondo */
    color: #1F2933;                 /* color-texto */
    border: 1px solid #6B7280;      /* color-borde */
    border-radius: 4px;
    padding: 6px 16px;
    min-height: 24px;
}

QPushButton:hover {
    background-color: #F3F4F6;
}

QPushButton:pressed {
    background-color: #E5E7EB;
}

QPushButton:focus {
    border: 2px solid #1D4ED8;      /* foco visible */
}

QPushButton[variant="primary"] {
    background-color: #1D4ED8;      /* color-primario */
    color: #FFFFFF;                 /* color-texto-sobre-primario */
    border: 1px solid #1D4ED8;
}

QPushButton[variant="primary"]:hover {
    background-color: #1E40AF;
}

QPushButton[variant="primary"]:pressed {
    background-color: #1E3A8A;
}

QPushButton[variant="primary"]:focus {
    border: 2px solid #1F2933;      /* color-foco */
}

QPushButton:disabled {
    background-color: #F3F4F6;
    color: #6B7280;
    border: 1px solid #D1D5DB;
}
```

### 8.1 Cómo usar las propiedades

Los selectores `[role="..."]`, `[variant="..."]` y `[invalid="true"]` dependen de propiedades dinámicas que se asignan en código:

```python
etiqueta_error.setProperty("role", "error")
boton_calcular.setProperty("variant", "primary")
campo.setProperty("invalid", True)

# Al cambiar una propiedad con la ventana ya visible, repintar el widget:
campo.style().unpolish(campo)
campo.style().polish(campo)
```

La hoja de estilo se aplica una sola vez, al arrancar, con `app.setStyleSheet(...)`, de modo que ninguna herramienta necesite su propio `setStyleSheet`.

### 8.2 Pares de contraste de los estados del botón

| Estado | Texto | Fondo | Contraste |
|---|---|---|---|
| Secundario en reposo | `#1F2933` | `#FFFFFF` | 14.76:1 |
| Secundario con hover | `#1F2933` | `#F3F4F6` | 13.41:1 |
| Secundario presionado | `#1F2933` | `#E5E7EB` | 11.92:1 |
| Primario en reposo | `#FFFFFF` | `#1D4ED8` | 6.70:1 |
| Primario con hover | `#FFFFFF` | `#1E40AF` | 8.72:1 |
| Primario presionado | `#FFFFFF` | `#1E3A8A` | 10.36:1 |

## 9. Verificación

- **Contraste:** las relaciones se calcularon con la fórmula de luminancia relativa de WCAG 2.1: `(L1 + 0.05) / (L2 + 0.05)`, con `L1` la luminancia mayor. Pueden recalcularse con cualquier verificador de contraste WCAG.
- **QSS:** el bloque de la sección 8 se redactó siguiendo la sintaxis de las hojas de estilo de Qt. Antes de adoptarlo debe cargarse en la aplicación y comprobarse que no aparecen advertencias de análisis (`Could not parse stylesheet`) en la consola.
- **Escalas de fuente:** probar cada herramienta con `font_scale` en `1.0`, `1.25` y `1.5`.

### Lista de revisión para nuevas pantallas

- [ ] Todos los colores provienen de los tokens y los pares figuran en las tablas de contraste.
- [ ] Ningún tamaño de fuente está fijado en valores absolutos.
- [ ] Hay un único botón primario, con `setDefault(True)`.
- [ ] Cada campo tiene etiqueta con unidad, nombre accesible y `setBuddy`.
- [ ] Los errores usan `role="error"`, prefijo "Error:" y no dependen solo del color.
- [ ] Los estados vacíos explican el siguiente paso.
- [ ] La pantalla se ve completa con las tres escalas de fuente.

## 10. Adopción gradual (fuera del alcance de este documento)

Este documento no modifica código. Se sugiere abordar en issues separados:

1. Crear un archivo de tema con el QSS y aplicarlo en `app.py`.
2. Reemplazar `setStyleSheet("color: red;")` por la propiedad `role="error"` en las herramientas.
3. Usar `fuente_token` en `WidgetHerramienta` y `setProperty("variant", "primary")` en los botones principales.
4. Añadir un selector de escala de fuente en la interfaz (hallazgo 2 de la auditoría).
