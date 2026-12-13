# Plan de pruebas manuales: exportadores JSON, LaTeX, Markdown y parser CSV

## Objetivo y alcance

Verificar los archivos y textos que genera la capa `src/chuspacalc/io/` y sus casos límite de formato.

Archivos cubiertos:

- `src/chuspacalc/io/exportador_json.py`
- `src/chuspacalc/io/exportador_latex.py`
- `src/chuspacalc/io/exportador_markdown.py`
- `src/chuspacalc/io/plantilla_exportacion.py`
- `src/chuspacalc/io/csv_parser.py`

Estas funciones se prueban llamándolas desde Python: la GUI no ofrece una opción de exportación.

Queda fuera de alcance: exportación desde la GUI o la CLI, compilación de documentos LaTeX, rendimiento, archivos grandes, el escapado LaTeX de `\`, `{`, `}`, `~` y `^` (no implementado) y la exportación de `nan` o `inf` a JSON.

## Entorno y condiciones previas

- Rama `dev` actualizada, con este plan ya fusionado.
- Python 3.10 o superior y PySide6 instalado.
- Terminal Git Bash (o cualquier terminal bash).
- Arranque de la GUI: `python -m chuspacalc.app`. CLI: `python -m chuspacalc`. Ningún caso de esta suite depende de ellos.

Preparación, desde la raíz del repositorio y con un entorno virtual activado:

```bash
python -m pip install -e .
git rev-parse HEAD
python --version
export PYTHONUTF8=1
mkdir -p ~/calc-io && cd ~/calc-io
```

Todos los casos se ejecutan dentro de `~/calc-io`, fuera del repositorio.

## Insumos embebidos listos para copiar

CSV válido:

```bash
cat > valido.csv <<'EOF'
nombre,carrera,nota
José,Eléctrica,85
Ana,"Civil, Vial",90
EOF
```

CSV malformado (a la tercera línea le falta una columna):

```bash
cat > malformado.csv <<'EOF'
nombre,carrera,nota
José,Eléctrica,85
Ana,Civil
EOF
```

## Casos de prueba

### CALC-IO-01 — Exportar un diccionario a JSON con caracteres UTF-8

- **Tipo:** Válido
- **Escenario:** Exportar un diccionario a JSON con caracteres UTF-8.
- **Datos de entrada concretos:** diccionario con tildes, `ñ` y `Ω`; archivo `res.json`.

```bash
python - <<'EOF'
from chuspacalc.io.exportador_json import exportar_resultado
datos = {"herramienta": "Ley de Ohm", "nota": "tensión, año, Ω", "resultado": 12.5}
exportar_resultado(datos, "res.json", sobreescribir=True)
print(open("res.json", encoding="utf-8").read())
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Abrir `res.json` y comprobar la indentación y los caracteres.
3. Guardar el comando y la salida completa como evidencia `CALC-IO-01.txt`.

**Resultado esperado verificable:** se crea `res.json` con indentación de 2 espacios y las tres claves; `tensión, año, Ω` aparece literal, sin secuencias `\u`.

### CALC-IO-02 — Exportar una lista a JSON en una carpeta inexistente

- **Tipo:** Borde
- **Escenario:** Exportar una lista a JSON en una carpeta inexistente.
- **Datos de entrada concretos:** lista de dos resultados; ruta `nueva/sub/lista.json`.

```bash
python - <<'EOF'
import json
from chuspacalc.io.exportador_json import exportar_lista
exportar_lista([{"id": 1}, {"id": 2}], "nueva/sub/lista.json", sobreescribir=True)
print(json.load(open("nueva/sub/lista.json", encoding="utf-8")))
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-02.txt`.

**Resultado esperado verificable:** se crean las carpetas y el archivo; se imprime `[{'id': 1}, {'id': 2}]`.

### CALC-IO-03 — Impedir que se sobrescriba un JSON existente

- **Tipo:** Inválido
- **Escenario:** Impedir que se sobrescriba un JSON existente.
- **Datos de entrada concretos:** exportar dos veces a `existente.json`, la segunda con `sobreescribir=False`.

```bash
python - <<'EOF'
from chuspacalc.io.exportador_json import exportar_resultado
exportar_resultado({"v": 1}, "existente.json", sobreescribir=True)
try:
    exportar_resultado({"v": 2}, "existente.json")
except Exception as e:
    print(type(e).__name__, e)
print(open("existente.json", encoding="utf-8").read())
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-03.txt`.

**Resultado esperado verificable:** se imprime `FileExistsError existente.json` y el archivo conserva `"v": 1`.

### CALC-IO-04 — Rechazar datos no válidos para JSON

- **Tipo:** Inválido
- **Escenario:** Rechazar datos no válidos para JSON.
- **Datos de entrada concretos:** un conjunto como valor, una lista en `exportar_resultado` y una ruta vacía.

```bash
python - <<'EOF'
import os
from chuspacalc.io.exportador_json import exportar_resultado
for datos, ruta in [({"v": {1, 2}}, "malo.json"), ([1, 2], "malo.json"), ({"v": 1}, "  ")]:
    try:
        exportar_resultado(datos, ruta)
    except Exception as e:
        print(type(e).__name__, "-", e)
print("existe malo.json:", os.path.exists("malo.json"))
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-04.txt`.

**Resultado esperado verificable:** se imprimen, en orden, `ErrorValidacion` (no serializable), `ErrorTipoExportacion` (se esperaba un dict) y `ErrorValidacion` (ruta vacía); al final `existe malo.json: False`.

### CALC-IO-05 — Exportar un cálculo a Markdown con caracteres UTF-8

- **Tipo:** Válido
- **Escenario:** Exportar un cálculo a Markdown con caracteres UTF-8.
- **Datos de entrada concretos:** título `Cálculo de tensión`, parámetros de corriente y resistencia, resultado `10.0`, unidad `V`.

```bash
python - <<'EOF'
from chuspacalc.io.exportador_markdown import exportar_markdown
md = exportar_markdown("Cálculo de tensión", {"Corriente (A)": 2, "Resistencia (Ω)": 5},
                       10.0, descripcion="Tensión", unidad="V")
open("res.md", "w", encoding="utf-8").write(md)
print(md)
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Abrir `res.md` en una vista previa de Markdown y comprobar que la tabla se muestra correctamente.
3. Guardar el comando y la salida completa como evidencia `CALC-IO-05.txt`.

**Resultado esperado verificable:** la salida contiene `# Cálculo de tensión`, las secciones de parámetros y resultado, la fila `| Resistencia (Ω) | 5 |`, `**Tensión**` y `10.0 V` dentro de un bloque de código.

### CALC-IO-06 — Escapar barras verticales y saltos de línea en Markdown

- **Tipo:** Borde
- **Escenario:** Escapar barras verticales y saltos de línea en Markdown.
- **Datos de entrada concretos:** celdas `a|b` y `linea1\nlinea2`.

```bash
python - <<'EOF'
from chuspacalc.io.exportador_markdown import exportar_tabla
print(exportar_tabla("Especiales", ["Clave", "Valor"], [["a|b", "linea1\nlinea2"]]))
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-06.txt`.

**Resultado esperado verificable:** la fila de datos es exactamente `| a\|b | linea1 linea2 |` y la tabla conserva dos columnas.

### CALC-IO-07 — Rechazar entradas inválidas en Markdown

- **Tipo:** Inválido
- **Escenario:** Rechazar entradas inválidas en Markdown.
- **Datos de entrada concretos:** fila con menos columnas que encabezados y título vacío.

```bash
python - <<'EOF'
from chuspacalc.io.exportador_markdown import exportar_tabla
for args in [("T", ["a", "b"], [["1"]]), ("", ["a"], [["1"]])]:
    try:
        exportar_tabla(*args)
    except Exception as e:
        print(type(e).__name__, "-", e)
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-07.txt`.

**Resultado esperado verificable:** se imprimen `ErrorValidacion - La fila 1 no coincide con los encabezados` y `ErrorValidacion - titulo debe ser texto válido`.

### CALC-IO-08 — Exportar una tabla LaTeX con fórmula

- **Tipo:** Válido
- **Escenario:** Exportar una tabla LaTeX con fórmula.
- **Datos de entrada concretos:** parámetros `I=2`, `R=5`, resultado `10`, fórmula `V = I \cdot R`.

```bash
python - <<'EOF'
from chuspacalc.io.exportador_latex import exportar_tabla
print(exportar_tabla({"I": 2, "R": 5}, 10, formula=r"V = I \cdot R"))
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-08.txt`.

**Resultado esperado verificable:** la salida abre y cierra `tabular`, contiene `I & 2 \\`, `R & 5 \\` y `Resultado & 10 \\`, y termina con la fórmula sin escapar entre `\[` y `\]`.

### CALC-IO-09 — Escapar caracteres especiales y conservar UTF-8 en LaTeX

- **Tipo:** Borde
- **Escenario:** Escapar caracteres especiales y conservar UTF-8 en LaTeX.
- **Datos de entrada concretos:** texto `Año & 50% $x #1 a_b Ω`.

```bash
python - <<'EOF'
from chuspacalc.io.exportador_latex import escapar_latex
print(escapar_latex("Año & 50% $x #1 a_b Ω"))
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-09.txt`.

**Resultado esperado verificable:** se imprime exactamente `Año \& 50\% \$x \#1 a\_b Ω`.

### CALC-IO-10 — Rechazar valores inválidos en LaTeX

- **Tipo:** Inválido
- **Escenario:** Rechazar valores inválidos en LaTeX.
- **Datos de entrada concretos:** `None`, `True`, `nan` y parámetros que no son un diccionario.

```bash
python - <<'EOF'
from chuspacalc.io.exportador_latex import escapar_latex, exportar_tabla
for f in [lambda: escapar_latex(None), lambda: escapar_latex(True),
          lambda: escapar_latex(float("nan")), lambda: exportar_tabla([1, 2], 3)]:
    try:
        print(f())
    except Exception as e:
        print(type(e).__name__, "-", e)
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-10.txt`.

**Resultado esperado verificable:** se imprimen cuatro líneas que empiezan con `ErrorValidacion`; no se genera ninguna tabla.

### CALC-IO-11 — Guardar, cargar y validar una plantilla de exportación

- **Tipo:** Válido
- **Escenario:** Guardar, cargar y validar una plantilla de exportación.
- **Datos de entrada concretos:** formato `latex`, pasos incluidos, campos `resultado`; después el formato `pdf`.

```bash
python - <<'EOF'
from chuspacalc.io.plantilla_exportacion import PlantillaExportacion
p = PlantillaExportacion("latex", True, ["resultado"])
print(PlantillaExportacion.cargar(p.guardar()).guardar())
try:
    p.actualizar(formato="pdf")
except Exception as e:
    print(type(e).__name__, "-", e)
print(p.formato)
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-11.txt`.

**Resultado esperado verificable:** se imprime `{'formato': 'latex', 'incluir_pasos': True, 'campos': ['resultado']}`, luego `ErrorValidacion - Formato inválido: pdf` y por último `latex`.

### CALC-IO-12 — Leer un CSV válido con encabezados

- **Tipo:** Válido
- **Escenario:** Leer un CSV válido con encabezados.
- **Datos de entrada concretos:** archivo `valido.csv` de la sección **Insumos**.

```bash
python - <<'EOF'
from chuspacalc.io.csv_parser import parse_csv
print(parse_csv("valido.csv"))
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-12.txt`.

**Resultado esperado verificable:** se imprime `[{'nombre': 'José', 'carrera': 'Eléctrica', 'nota': '85'}, {'nombre': 'Ana', 'carrera': 'Civil, Vial', 'nota': '90'}]`.

### CALC-IO-13 — Rechazar un CSV con columnas incompletas

- **Tipo:** Inválido
- **Escenario:** Rechazar un CSV con columnas incompletas.
- **Datos de entrada concretos:** archivo `malformado.csv` de la sección **Insumos**.

```bash
python - <<'EOF'
from chuspacalc.io.csv_parser import parse_csv
try:
    print(parse_csv("malformado.csv"))
except Exception as e:
    print(type(e).__name__, "-", e)
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-13.txt`.

**Resultado esperado verificable:** se imprime `ValueError - Fila 3: se esperaban 3 campos y se encontraron 2`.

### CALC-IO-14 — Procesar un CSV vacío

- **Tipo:** Borde
- **Escenario:** Procesar un CSV vacío.
- **Datos de entrada concretos:** archivo de 0 bytes, leído con y sin encabezados.

```bash
python - <<'EOF'
from chuspacalc.io.csv_parser import parse_csv
open("vacio.csv", "w").close()
try:
    parse_csv("vacio.csv")
except Exception as e:
    print(type(e).__name__, "-", e)
print(parse_csv("vacio.csv", has_header=False))
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-14.txt`.

**Resultado esperado verificable:** se imprimen `ValueError - El archivo CSV está vacío` y `[]`.

### CALC-IO-15 — Leer un CSV con delimitador erróneo

- **Tipo:** Borde
- **Escenario:** Leer un CSV con delimitador erróneo.
- **Datos de entrada concretos:** archivo separado por `;`, leído con `,`, con `;` y con el delimitador inválido `;;`.

```bash
python - <<'EOF'
from chuspacalc.io.csv_parser import parse_csv
open("puntoycoma.csv", "w", encoding="utf-8").write("nombre;nota\nAna;90\n")
print(parse_csv("puntoycoma.csv"))
print(parse_csv("puntoycoma.csv", delimiter=";"))
try:
    parse_csv("puntoycoma.csv", delimiter=";;")
except Exception as e:
    print(type(e).__name__, "-", e)
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-15.txt`.

**Resultado esperado verificable:** 1) `[{'nombre;nota': 'Ana;90'}]` (el parser no detecta el delimitador y no lanza error); 2) `[{'nombre': 'Ana', 'nota': '90'}]`; 3) `ValueError - delimiter debe tener un carácter distinto de un salto de línea o NUL`.

### CALC-IO-16 — Rechazar encabezados duplicados y archivo inexistente

- **Tipo:** Inválido
- **Escenario:** Rechazar encabezados duplicados y archivo inexistente.
- **Datos de entrada concretos:** encabezado `a,a` y la ruta `no-existe.csv`.

```bash
python - <<'EOF'
from chuspacalc.io.csv_parser import parse_csv
open("duplicado.csv", "w", encoding="utf-8").write("a,a\n1,2\n")
for ruta in ["duplicado.csv", "no-existe.csv"]:
    try:
        parse_csv(ruta)
    except Exception as e:
        print(type(e).__name__, "-", e)
EOF
```

**Pasos de ejecución:**

1. En la terminal preparada (ver **Entorno**), copiar y ejecutar el bloque.
2. Guardar el comando y la salida completa como evidencia `CALC-IO-16.txt`.

**Resultado esperado verificable:** se imprimen `ValueError - Fila 1: el encabezado 'a' está duplicado` y un `FileNotFoundError` con el texto `No se encuentra el archivo`.

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-IO-01 |  |  |  |  |
| CALC-IO-02 |  |  |  |  |
| CALC-IO-03 |  |  |  |  |
| CALC-IO-04 |  |  |  |  |
| CALC-IO-05 |  |  |  |  |
| CALC-IO-06 |  |  |  |  |
| CALC-IO-07 |  |  |  |  |
| CALC-IO-08 |  |  |  |  |
| CALC-IO-09 |  |  |  |  |
| CALC-IO-10 |  |  |  |  |
| CALC-IO-11 |  |  |  |  |
| CALC-IO-12 |  |  |  |  |
| CALC-IO-13 |  |  |  |  |
| CALC-IO-14 |  |  |  |  |
| CALC-IO-15 |  |  |  |  |
| CALC-IO-16 |  |  |  |  |
