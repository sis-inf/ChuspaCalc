# Informe de ejecución: pruebas manuales de exportadores JSON, LaTeX, Markdown y parser CSV

**Fecha:** 2026-12-11
**Plan ejecutado:** `tests/casos/funcionales/io-exportadores-y-csv.md`
**Rama probada:** `dev`
**Commit SHA probado:** `f367b971a159c13f32eb516b7944cde06d3ae6cf`
**Issue:** #2543

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 11 Home 10.0.26300 (MINGW64_NT-10.0-26300, Git Bash) |
| Python | 3.12.10 |
| PySide6 | 6.12.0 |
| pytest | 9.2.0 |
| Git | 2.55.0.windows.5 |
| pip | 26.3 |

Detalle completo en `tests/manuales/evidencias/io-exportadores-y-csv/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron los 16 casos `CALC-IO-01` a `CALC-IO-16`. Los 16 pasaron y no se encontraron fallos, por lo que no se abrió ningún bug.

- Casos válidos y de borde (01, 02, 05, 06, 08, 09, 11, 12, 14 y 15): los resultados coinciden con los del plan.
- Casos inválidos (03, 04, 07, 10, 13 y 16): cada entrada se rechaza con la excepción y el mensaje esperados, sin generar archivos ni tablas.
- **Total: 16 Pasa, 0 Falla, 0 Bloqueado.**

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-IO-01 | Se crea `res.json` con indentación de 2 espacios y las claves `herramienta`, `nota` y `resultado`; `tensión, año, Ω` aparece literal, sin `\u` | Pasa | `CALC-IO-01.txt` | |
| CALC-IO-02 | `[{'id': 1}, {'id': 2}]`; se crean las carpetas `nueva/sub` | Pasa | `CALC-IO-02.txt` | |
| CALC-IO-03 | `FileExistsError existente.json`; el archivo conserva `"v": 1` | Pasa | `CALC-IO-03.txt` | |
| CALC-IO-04 | `ErrorValidacion - Los datos no se pueden serializar a JSON: Object of type set is not JSON serializable`; `ErrorTipoExportacion - Se esperaba un dict, se recibió list`; `ErrorValidacion - La ruta del archivo no puede estar vacía`; `existe malo.json: False` | Pasa | `CALC-IO-04.txt` | |
| CALC-IO-05 | Salida con `# Cálculo de tensión`, secciones de parámetros y resultado, fila `\| Resistencia (Ω) \| 5 \|`, `**Tensión**` y `10.0 V` dentro de un bloque de código | Pasa | `CALC-IO-05.txt` | |
| CALC-IO-06 | Fila `\| a\|b \| linea1 linea2 \|`; la tabla conserva dos columnas | Pasa | `CALC-IO-06.txt` | |
| CALC-IO-07 | `ErrorValidacion - La fila 1 no coincide con los encabezados`; `ErrorValidacion - titulo debe ser texto válido` | Pasa | `CALC-IO-07.txt` | |
| CALC-IO-08 | `tabular` con `I & 2 \\`, `R & 5 \\` y `Resultado & 10 \\`; la fórmula `V = I \cdot R` queda sin escapar entre `\[` y `\]` | Pasa | `CALC-IO-08.txt` | |
| CALC-IO-09 | `Año \& 50\% \$x \#1 a\_b Ω` | Pasa | `CALC-IO-09.txt` | |
| CALC-IO-10 | Cuatro líneas `ErrorValidacion` (`None`, booleano, no finito y parámetros que no son diccionario); no se genera ninguna tabla | Pasa | `CALC-IO-10.txt` | |
| CALC-IO-11 | `{'formato': 'latex', 'incluir_pasos': True, 'campos': ['resultado']}`; `ErrorValidacion - Formato inválido: pdf`; `latex` | Pasa | `CALC-IO-11.txt` | |
| CALC-IO-12 | `[{'nombre': 'José', 'carrera': 'Eléctrica', 'nota': '85'}, {'nombre': 'Ana', 'carrera': 'Civil, Vial', 'nota': '90'}]` | Pasa | `CALC-IO-12.txt` | |
| CALC-IO-13 | `ValueError - Fila 3: se esperaban 3 campos y se encontraron 2` | Pasa | `CALC-IO-13.txt` | |
| CALC-IO-14 | `ValueError - El archivo CSV está vacío`; con `has_header=False` devuelve `[]` | Pasa | `CALC-IO-14.txt` | |
| CALC-IO-15 | `[{'nombre;nota': 'Ana;90'}]`; `[{'nombre': 'Ana', 'nota': '90'}]`; `ValueError - delimiter debe tener un carácter distinto de un salto de línea o NUL` | Pasa | `CALC-IO-15.txt` | |
| CALC-IO-16 | `ValueError - Fila 1: el encabezado 'a' está duplicado`; `FileNotFoundError - [Errno 2] No se encuentra el archivo: 'no-existe.csv'` | Pasa | `CALC-IO-16.txt` | |

Todos los archivos de evidencia están en `tests/manuales/evidencias/io-exportadores-y-csv/`.

## Notas

- **Forma de ejecución:** un script ejecutó los 16 bloques del plan tal como aparecen, dentro de `~/calc-io` (fuera del repositorio), y guardó en cada archivo `CALC-IO-XX.txt` el código ejecutado, la salida y el código de salida. Se usó `PYTHONUTF8=1`. El script no forma parte del repositorio.
- **Insumos:** `valido.csv` y `malformado.csv` se crearon en `~/calc-io` con el contenido exacto de la sección «Insumos» del plan. Los demás archivos (`res.json`, `res.md`, `vacio.csv`, etc.) los generan los propios casos y quedan fuera del repositorio.
- **Códigos de salida:** todos los casos terminan con código 0 porque el plan captura las excepciones con `try/except` y las imprime; el resultado esperado se verifica por el texto impreso.
- **Casos 01 y 05:** el contenido de `res.json` y de `res.md` se verificó por la salida impresa del propio caso. No se abrió una vista previa gráfica de Markdown; la tabla tiene el formato correcto en el texto.
- **Diferencias con las precondiciones del plan:** se usó Git Bash como indica el plan. El paquete `chuspacalc` se importó desde el entorno virtual del repositorio.
- **Versión del plan:** el plan se fusionó en `dev` en el commit `8153a78`; esta ejecución se hizo sobre `f367b97`, más reciente, y los resultados coinciden.
