# Capítulo 06 — Vista previa, exportación e importación CSV

## Propósito y qué aprenderás

Este capítulo explica cómo revisar un resultado antes de exportarlo, cómo elegir entre los formatos JSON, LaTeX y Markdown, cómo guardar el archivo y cómo leer datos desde un archivo CSV.

Al terminar sabrás:

- Usar la ventana **Vista previa de exportación**.
- Elegir el formato adecuado para cada uso.
- Guardar resultados en un archivo.
- Preparar un CSV de entrada y resolver problemas de codificación (UTF-8).

**Requisitos previos:** tener ChuspaCalc instalado (capítulo 01) y saber hacer un cálculo (por ejemplo, la Ley de Ohm).

> **Nota sobre el estado actual.** En la versión actual de `dev`, la ventana de vista previa y los exportadores todavía **no están integrados en la interfaz principal**. Se usan como componentes independientes desde Python, y las capturas de este capítulo se obtuvieron ejecutándolos por separado. Los ejemplos incluyen el código necesario.

## Explicación paso a paso

### 1. La ventana de vista previa

La ventana se titula **Vista previa de exportación [FORMATO]** (por ejemplo, `[CSV]`, `[LATEX]` o `[MARKDOWN]`). Muestra el contenido en un cuadro de solo lectura con letra de ancho fijo. Los botones son:

| Botón | Qué hace |
|---|---|
| **Ver crudo** / **Ver preliminar** | Cambia entre el texto original y la vista preliminar. El nombre del botón cambia según la vista activa. |
| **Copiar** | Copia al portapapeles el texto que se ve en ese momento. |
| **Cancelar** | Cierra la ventana sin exportar. |
| **Confirmar exportación** | Cierra la ventana confirmando la exportación. |

**Qué es la vista preliminar.** Si el contenido es una tabla (Markdown o datos separados por coma, punto y coma o tabulador), la ventana la muestra con las columnas alineadas. Cualquier otro contenido (por ejemplo, un texto LaTeX o un Markdown con títulos) se muestra tal cual, sin cambios.

### 2. Cuándo elegir cada formato

| Formato | Úsalo cuando… | Qué obtienes |
|---|---|---|
| **JSON** | Quieres guardar los datos para otro programa o reutilizarlos. | Un archivo `.json` con los valores. |
| **LaTeX** | Preparas un informe o tesis. | Una tabla `tabular` y, si lo indicas, una fórmula. |
| **Markdown** | Quieres documentación legible en GitHub o en notas. | Texto con títulos y tablas. |

JSON se guarda directamente en un archivo. Markdown y LaTeX **devuelven texto**; para guardarlos hay que escribirlos en un archivo (ver el siguiente apartado).

### 3. Cómo guardar los archivos

- **JSON:** `exportar_resultado(datos, ruta)` guarda un resultado y `exportar_lista(lista, ruta)` guarda una lista. Si el archivo ya existe, da el error `FileExistsError`. Para reemplazarlo, agrega `sobreescribir=True`.
- **Markdown y LaTeX:** usa `exportar_a_archivo(contenido, ruta)` (en `chuspacalc.utils.helpers`). Crea las carpetas que falten y guarda en UTF-8. **Ojo:** si el archivo existe, lo reemplaza sin avisar. El Ejemplo 3 muestra el recorrido completo: abrir la vista previa, confirmar y guardar.

### 4. Estructura de un CSV de entrada

- La **primera fila** son los encabezados (nombres de columna).
- Cada encabezado debe tener nombre y **no repetirse**.
- Todas las filas deben tener **el mismo número de campos** que los encabezados.
- Por defecto el separador es la **coma**. Si tu archivo usa punto y coma, indícalo con `delimiter=";"`.

Ejemplo válido:

```
medicion,voltaje,corriente
M1,12,2
M2,24,3
M3,5,0.5
```

La lectura entrega cada fila como un diccionario, y **todos los valores llegan como texto** (por ejemplo, `'12'`). Para calcular hay que convertirlos con `float()`.

### 5. Codificación UTF-8 y archivos de Excel

El lector prueba primero UTF-8 y, si falla, reintenta con Latin-1. Por eso un archivo con `ñ` o tildes guardado en Latin-1 se lee bien.

Los CSV guardados desde Excel como "CSV UTF-8" pueden traer una marca invisible (BOM) al inicio. En ese caso el primer encabezado se lee como `'\ufeffmedicion'` y no coincide con `medicion`. Solución: leer con `encoding="utf-8-sig"`:

```python
filas = parse_csv(ruta, encoding="utf-8-sig")
```

## Ejemplos completos

### Ejemplo 1 — Exportar un resultado de la Ley de Ohm

**Datos de entrada:** voltaje = 12 V, corriente = 2 A.

**Pasos:**

1. Calcula la resistencia.
2. Genera el texto Markdown y el LaTeX.
3. Guarda el JSON.
4. Revisa el texto en la ventana de vista previa.

```python
from chuspacalc.io.exportador_json import exportar_resultado
from chuspacalc.io.exportador_latex import exportar_tabla as latex_tabla
from chuspacalc.io.exportador_markdown import exportar_markdown
from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm

parametros = {"voltaje": 12, "corriente": 2}
ohm = calcular_ohm(**parametros)

md = exportar_markdown(
    "Ley de Ohm", parametros, ohm["resistencia"],
    descripcion="Resistencia calculada", unidad="Ω",
)
latex = latex_tabla(parametros, ohm["resistencia"], formula=r"R = \frac{V}{I}")
exportar_resultado(ohm, "ley_ohm.json")
```

**Resultado Markdown:**

````text
# Ley de Ohm

## 📥 Parámetros de entrada

| Parámetro | Valor |
|-----------|-------|
| voltaje | 12 |
| corriente | 2 |

## 📤 Resultado

**Resistencia calculada**

```
6.0 Ω
```
````

**Resultado LaTeX:**

```
\begin{tabular}{|l|l|}
\hline
Parámetro & Valor \\
\hline
voltaje & 12 \\
corriente & 2 \\
\hline
Resultado & 6.0 \\
\hline
\end{tabular}

\[
R = \frac{V}{I}
\]
```

**Resultado JSON (`ley_ohm.json`):**

```json
{
  "voltaje": 12,
  "unidad_v": "V",
  "corriente": 2,
  "unidad_i": "A",
  "resistencia": 6.0,
  "unidad_r": "Ω"
}
```

**Capturas:**

![Ventana "Vista previa de exportación [MARKDOWN]" con el texto Markdown de la Ley de Ohm en el cuadro de texto y los botones Ver crudo, Copiar, Cancelar y Confirmar exportación](./captura-01-vista-previa-markdown.png)

*Captura 01.* La ventana muestra en el título el formato `[MARKDOWN]`. El cuadro central muestra el texto Markdown de la Ley de Ohm: el título `# Ley de Ohm`, la sección de parámetros con su tabla (voltaje 12, corriente 2) y la sección de resultado con `**Resistencia calculada**` y el valor `6.0 Ω` dentro de un bloque de código. Como ese texto incluye títulos y no es solo una tabla, la vista preliminar lo muestra sin cambios. Abajo, a la izquierda, están **Ver crudo** y **Copiar**; a la derecha, **Cancelar** y **Confirmar exportación**.

![Ventana "Vista previa de exportación [LATEX]" con la tabla tabular y la fórmula de la Ley de Ohm](./captura-02-salida-latex.png)

*Captura 02.* Muestra el texto LaTeX generado: la tabla con los parámetros y el resultado, seguida de la fórmula `R = \frac{V}{I}`. Es el texto que se pega en un documento LaTeX.

### Ejemplo 2 — Leer un CSV, calcular y exportar

**Datos de entrada** (`mediciones.csv`):

```
medicion,voltaje,corriente
M1,12,2
M2,24,3
M3,5,0.5
```

**Pasos:**

1. Lee el archivo con `parse_csv`.
2. Convierte voltaje y corriente a número y calcula la resistencia de cada fila.
3. Guarda la lista de resultados en JSON.
4. Arma una tabla Markdown con los resultados.

```python
from chuspacalc.io.csv_parser import parse_csv
from chuspacalc.io.exportador_json import exportar_lista
from chuspacalc.io.exportador_markdown import exportar_tabla
from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm

filas = parse_csv("mediciones.csv")

resultados = []
for fila in filas:
    r = calcular_ohm(voltaje=float(fila["voltaje"]), corriente=float(fila["corriente"]))
    resultados.append({"medicion": fila["medicion"], "resistencia": r["resistencia"], "unidad": r["unidad_r"]})

exportar_lista(resultados, "resistencias.json")
tabla = exportar_tabla(
    "Resistencias calculadas",
    ["Medición", "Resistencia (Ω)"],
    [[r["medicion"], r["resistencia"]] for r in resultados],
)
```

**Resultado:**

| Medición | Voltaje | Corriente | Resistencia |
|---|---|---|---|
| M1 | 12 V | 2 A | 6.0 Ω |
| M2 | 24 V | 3 A | 8.0 Ω |
| M3 | 5 V | 0.5 A | 10.0 Ω |

El archivo `resistencias.json` contiene una lista con un objeto por medición (`medicion`, `resistencia`, `unidad`).

![Ventana "Vista previa de exportación [CSV]" con las mediciones M1, M2 y M3 en columnas alineadas](./captura-03-csv-procesado.png)

*Captura 03.* El título indica `[CSV]`. El cuadro muestra el CSV como tabla con las columnas `medicion`, `voltaje` y `corriente` alineadas y separadas por `|`, con las tres filas M1, M2 y M3. Esto es la vista preliminar; con **Ver crudo** se ve el texto original con comas.

### Ejemplo 3 — Abrir la vista previa y guardar en Markdown y LaTeX (de principio a fin)

Este ejemplo abre la ventana de vista previa para el resultado de la Ley de Ohm, deja que decidas si exportar y, solo si confirmas, guarda los archivos `ley_ohm.md` y `ley_ohm.tex`.

**Datos de entrada:** voltaje = 12 V, corriente = 2 A.

**Requisitos:** ChuspaCalc instalado (capítulo 01) y una terminal PowerShell.

**Pasos:**

1. Abre PowerShell.
2. Crea el archivo `ejemplo_exportacion.py` con este comando (copia y pega el bloque completo):

```powershell
@'
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

from PySide6.QtWidgets import QApplication

from chuspacalc.io.exportador_latex import exportar_tabla as latex_tabla
from chuspacalc.io.exportador_markdown import exportar_markdown
from chuspacalc.modulos.electrica.ley_ohm import calcular_ohm
from chuspacalc.ui.dialogo_preview_exportacion import DialogoPreviewExportacion
from chuspacalc.utils.helpers import exportar_a_archivo

carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else "exportacion_ejemplo")
app = QApplication([])

parametros = {"voltaje": 12, "corriente": 2}
ohm = calcular_ohm(**parametros)

md = exportar_markdown(
    "Ley de Ohm", parametros, ohm["resistencia"],
    descripcion="Resistencia calculada", unidad="Ω",
)
latex = latex_tabla(parametros, ohm["resistencia"], formula=r"R = \frac{V}{I}")

for formato, contenido, nombre in (
    ("markdown", md, "ley_ohm.md"),
    ("latex", latex, "ley_ohm.tex"),
):
    dialogo = DialogoPreviewExportacion(formato, contenido)
    if dialogo.mostrar():
        ruta = carpeta / nombre
        exportar_a_archivo(contenido, ruta)
        print(f"[GUARDADO] {formato}: {ruta}")
    else:
        print(f"[CANCELADO] {formato}: no se guardó nada")
'@ | Set-Content -Encoding utf8 ejemplo_exportacion.py
```

3. Ejecútalo indicando la carpeta donde quieres guardar los archivos (se crea si no existe):

```powershell
python ejemplo_exportacion.py mi_exportacion
```

4. Se abre la ventana **Vista previa de exportación [MARKDOWN]**. El programa espera hasta que pulses un botón:
   - Revisa el texto del cuadro.
   - Pulsa **Ver crudo** o **Ver preliminar** para cambiar de vista. En Markdown y LaTeX el texto es el mismo en ambas, porque no son tablas simples.
   - Pulsa **Copiar** si quieres copiar el texto al portapapeles.
   - Pulsa **Confirmar exportación** para guardar, o **Cancelar** para no guardar.
5. Al cerrarse, se abre la ventana **Vista previa de exportación [LATEX]**. Repite el paso anterior.
6. En la terminal verás una línea por formato. Si confirmaste los dos:

```
[GUARDADO] markdown: mi_exportacion\ley_ohm.md
[GUARDADO] latex: mi_exportacion\ley_ohm.tex
```

Si pulsaste **Cancelar** en alguno, verás `[CANCELADO] ...: no se guardó nada` y ese archivo no se crea.

7. Comprueba los archivos:

```powershell
Get-ChildItem mi_exportacion
Get-Content mi_exportacion\ley_ohm.md -Encoding UTF8
Get-Content mi_exportacion\ley_ohm.tex -Encoding UTF8
```

**Resultado:** `ley_ohm.md` contiene el texto Markdown y `ley_ohm.tex` el texto LaTeX del Ejemplo 1, sin cambios.

**Importante:** si ya existe un archivo con ese nombre en la carpeta, se reemplaza sin avisar. Cambia el nombre de la carpeta para conservar versiones anteriores.

## Errores frecuentes y consejos

| Problema | Qué ves | Cómo resolverlo |
|---|---|---|
| CSV con punto y coma (típico de Excel en español) | Una sola columna, por ejemplo `{'medicion;voltaje': 'M1;12'}`, sin ningún aviso | Leer con `parse_csv(ruta, delimiter=";")` |
| Primer encabezado con carácter invisible (BOM) | Encabezado `'\ufeffmedicion'` | Leer con `encoding="utf-8-sig"` |
| Fila con menos campos que los encabezados | `ValueError: Fila 2: se esperaban 3 campos y se encontraron 2` | Completar o corregir esa fila en el CSV |
| Encabezado repetido | `ValueError: Fila 1: el encabezado 'a' está duplicado` | Renombrar una de las columnas |
| Archivo que no existe | `FileNotFoundError` | Revisar la ruta y el nombre del archivo |
| Exportar JSON a un archivo existente | `FileExistsError` | Cambiar el nombre o agregar `sobreescribir=True` |
| Guardar Markdown o LaTeX sobre un archivo existente | No hay aviso: se reemplaza | Revisar el nombre antes de guardar |
| Valores del CSV usados como número | Los valores llegan como texto | Convertir con `float()` antes de calcular |

**Consejos:**

- Revisa siempre la vista previa antes de confirmar.
- En LaTeX, nombres como `v_entrada` se escriben como `v\_entrada` automáticamente, pero la **fórmula** se copia tal cual: debes escribirla ya en sintaxis LaTeX.
- Si el contenido de la vista previa no se ve como tabla, es porque no cumple el formato: en Markdown, todas las líneas deben empezar con `|`; en datos separados, debe haber al menos dos líneas con el mismo número de columnas.

## Limitaciones conocidas

- La ventana de vista previa y los exportadores todavía no están conectados a la interfaz principal; se usan de forma independiente.
- Los separadores que se detectan en la vista previa son tabulador, punto y coma y coma.

## Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 05 — Historial, comparación y estadísticas](../05-historial-comparacion-y-estadisticas/README.md)
- [Capítulo siguiente: 07 — Servidor HTTP local](../07-servidor-http-local/README.md)
