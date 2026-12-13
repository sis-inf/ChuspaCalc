# Informe de ejecución: pruebas manuales del módulo de geometría

**Fecha:** 2026-12-09
**Plan ejecutado:** `tests/casos/funcionales/modulo-geometria.md`
**Rama probada:** `dev`
**Commit SHA probado:** `79a3eba33a5b0564d85e9bd8bc1ad724461724aa`
**Issue:** #2540

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 10 (MINGW64_NT-10.0-19045, Git Bash) |
| Python | 3.11.2 |
| PySide6 | 6.12.1 |
| Git | 2.55.0.windows.5 |
| pip | 22.3.1 |

Detalle completo en `tests/manuales/evidencias/modulo-geometria/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron los 26 casos `CALC-GEO-01` a `CALC-GEO-26`.

- Casos de la capa de cálculo y de la CLI (06 a 10 y 20 a 26): los 12 resultados coinciden con el plan.
- Casos de la interfaz gráfica (01 a 05 y 11 a 19): 12 de 14 coinciden con el plan.
- **Total: 24 Pasa, 2 Falla, 0 Bloqueado.**
- **Falla:** CALC-GEO-12 (el ejemplo del texto de ayuda de «Figuras Compuestas» no se acepta) y CALC-GEO-19 (b) (la rotación de 360° muestra `Y = -0.0000`).
- Bugs abiertos: #2571 (CALC-GEO-12) y #2572 (CALC-GEO-19 b).

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-GEO-01 | `Resultado: 50.000000` (m²); sin mensaje de error | Pasa | `CALC-GEO-01.png` |  |
| CALC-GEO-02 | `12.566400` (m²); la herramienta usa π ≈ 3.1416, el valor exacto sería `12.566371` | Pasa | `CALC-GEO-02.png` |  |
| CALC-GEO-03 | (a) `12.000000`; (b) `30.000000` (m²) | Pasa | `CALC-GEO-03-a.png`, `CALC-GEO-03-b.png` |  |
| CALC-GEO-04 | (a) `El radio debe ser mayor que cero`; (b) `La base y la altura deben ser mayores que cero`; en ambos el campo Resultado muestra `—` y la aplicación sigue abierta | Pasa | `CALC-GEO-04-a.png`, `CALC-GEO-04-b.png` |  |
| CALC-GEO-05 | (a) `Error: el campo «Base» está vacío.`; (b) `Error: «abc» no es un número válido.`; el campo Resultado muestra `—` y la aplicación sigue abierta | Pasa | `CALC-GEO-05-a.png`, `CALC-GEO-05-b.png` |  |
| CALC-GEO-06 | `ErrorValidacion: El area excede el rango numerico` (código 1); no se imprime `inf` | Pasa | `CALC-GEO-06.txt` | |
| CALC-GEO-07 | `16 12 6.283185307179586 10` | Pasa | `CALC-GEO-07.txt` | |
| CALC-GEO-08 | (a) `ValueError: El triángulo no cumple la desigualdad triangular`; (b) `ValueError: El polígono debe tener al menos 3 lados`; (c) `ValueError: El lado debe ser mayor que cero` (código 1 en los tres) | Pasa | `CALC-GEO-08.txt` | |
| CALC-GEO-09 | `27.0`, `62.83185307179586`, `4.1887902047863905`, `37.69911184307752`, `24.0` | Pasa | `CALC-GEO-09.txt` | |
| CALC-GEO-10 | (a) `ErrorValidacion: La dimensión debe ser mayor que 0`; (b) `ErrorValidacion: El volumen excede el rango numérico` (código 1 en ambos) | Pasa | `CALC-GEO-10.txt` | |
| CALC-GEO-11 | (área) `ÁREA: 46.8584`; (volumen) `VOLUMEN: 61.83185307179586`; sin mensaje de error | Pasa | `CALC-GEO-11-area.png`, `CALC-GEO-11-volumen.png` |  |
| CALC-GEO-12 | `Error: Figura 0: falta la clave 'parametros'`. El ejemplo que muestra la propia herramienta como texto de ayuda (`[{"tipo": "rectangulo", "base": 5, "altura": 3}]`) no se acepta; el resultado esperado era `ÁREA: 15` | Falla | `CALC-GEO-12.png` | #2571 |
| CALC-GEO-13 | (a) `Error: Figura de área no soportada: hexagono`; (b) `Error: Operación no válida: multiplicar`; (c) mensaje de error en rojo `Error: Expecting value: line 1 column 10 (char 9)`, sin resultado y sin cierre de la aplicación (ver nota) | Pasa | `CALC-GEO-13-a.png`, `CALC-GEO-13-b.png`, `CALC-GEO-13-c.png` |  |
| CALC-GEO-14 | `Ángulo A: 36.87°`, `Ángulo B: 53.13°`, `Ángulo C: 90.0°` | Pasa | `CALC-GEO-14.png` |  |
| CALC-GEO-15 | `Ángulo A: 60.0°`, `Ángulo B: 60.0°`, `Ángulo C: 60.0°` | Pasa | `CALC-GEO-15.png` |  |
| CALC-GEO-16 | `Lado B: 17.32`, `Lado C: 20.0`, `Ángulo C: 90.0°` | Pasa | `CALC-GEO-16.png` |  |
| CALC-GEO-17 | (a) `Los lados no forman un triángulo válido`; (b) `Los tres lados deben ser mayores que cero.`; (c) `La suma de los dos ángulos debe ser menor que 180°.`; (d) `Cada ángulo debe ser mayor que 0° y menor que 180°.`; sin resultado numérico y sin cierre de la aplicación | Pasa | `CALC-GEO-17-a.png` a `CALC-GEO-17-d.png` |  |
| CALC-GEO-18 | (a) `Resultado: X = 0.0000, Y = 1.0000`; (b) `Resultado: X = 3.0000, Y = 4.0000`; (c) `Resultado: X = 4.0000, Y = 6.0000` | Pasa | `CALC-GEO-18-a.png`, `CALC-GEO-18-b.png`, `CALC-GEO-18-c.png` |  |
| CALC-GEO-19 | (a) `Resultado: X = 1.0000, Y = 0.0000`; (b) `Resultado: X = 1.0000, Y = -0.0000`; el resultado esperado era `Y = 0.0000` (el signo negativo aparece por un error de redondeo de la rotación) | Falla | `CALC-GEO-19-a.png`, `CALC-GEO-19-b.png` | #2572 |
| CALC-GEO-20 | `(2.0, -3.0)`, `(-2.0, 3.0)`, `(-2.0, -3.0)` | Pasa | `CALC-GEO-20.txt` | |
| CALC-GEO-21 | (a) `ErrorValidacion: Eje 'z' no valido. Solo se admiten 'x', 'y' y 'origen'.`; (b) `ErrorValidacion: 'punto[0]' debe ser un numero finito (sin NaN ni infinitos).` (código 1 en ambos) | Pasa | `CALC-GEO-21.txt` | |
| CALC-GEO-22 | `3.141592653589793`, `0.0`, `12.566370614359172` | Pasa | `CALC-GEO-22.txt` | |
| CALC-GEO-23 | (a) `ValueError: El ángulo debe estar entre 0 y 360 grados.`; (b) `ValueError: El radio debe ser positivo.`; (c) `TypeError: El radio y el ángulo deben ser numéricos.` (código 1 en los tres) | Pasa | `CALC-GEO-23.txt` | |
| CALC-GEO-24 | `(2.0, 2.0)`; `{'r': 1.4142135623730951, 'theta_grados': 45.0, 'theta_radianes': 0.7853981633974483}`; `{'x': 0.0, 'y': 2.0}` | Pasa | `CALC-GEO-24.txt` | |
| CALC-GEO-25 | (a) `ErrorValidacion: Cada vértice debe contener dos coordenadas.`; (b) `ErrorValidacion: r debe ser mayor o igual a cero` (código 1 en ambos) | Pasa | `CALC-GEO-25.txt` | |
| CALC-GEO-26 | Encabezado `Geometría` con las cuatro herramientas `Cálculo de áreas`, `Figuras Compuestas`, `Resolución de triángulos` y `Transformaciones Geométricas`; sin traceback; código 0 | Pasa | `CALC-GEO-26.txt` | |

Todos los archivos de evidencia están en `tests/manuales/evidencias/modulo-geometria/`.

## Notas

- **Forma de ejecución (capa de cálculo y CLI):** un script en Git Bash ejecutó los comandos del plan tal como aparecen y guardó la salida de cada uno, con su código de salida, en un archivo con el ID del caso. Se usó `PYTHONUTF8=1` para guardar bien los caracteres con tilde. El script no forma parte del repositorio.
- **Forma de ejecución (interfaz gráfica):** los casos 01 a 05 y 11 a 19 se ejecutaron a mano en la ventana abierta con `python -m chuspacalc.app`, y cada resultado se documentó con una captura de pantalla (formato PNG) con el ID del caso en el nombre.
- **CALC-GEO-10 (b):** el traceback muestra primero el `OverflowError` original y después `ErrorValidacion: El volumen excede el rango numérico`, porque la excepción está encadenada. La última línea coincide con el plan.
- **Casos inválidos de la capa de cálculo:** la última línea del traceback muestra la ruta completa de la clase (`chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: <mensaje>`), como indica la convención del plan.
- **Diferencias con las precondiciones del plan:** se usó Git Bash en lugar de otro terminal; los comandos se ejecutaron sin cambios.
- **Versión del plan:** el plan indica que se verificó sobre el commit `8701a39`; esta ejecución se hizo sobre `79a3eba`, más reciente.
- **CALC-GEO-12 (Falla):** `dev` responde `Error: Figura 0: falta la clave 'parametros'`, porque la función exige los datos dentro de `"parametros"`, pero el texto de ayuda del cuadro de entrada muestra un ejemplo con `base` y `altura` fuera de `parametros`. Coincide con la línea base del plan.
- **CALC-GEO-13 (c):** el mensaje cumple lo que pide el plan (error en rojo, sin resultado y sin cierre de la aplicación), pero muestra el texto técnico de Python `Expecting value: line 1 column 10 (char 9)`, poco claro para una persona usuaria. Coincide con la línea base del plan.
- **Campo Resultado en errores (04 y 05):** el plan habla de campo «vacío»; la herramienta muestra el carácter `—`.
- **CALC-GEO-19 (b) (Falla):** al rotar el punto (1, 0) 360° alrededor del origen, `dev` muestra `Resultado: X = 1.0000, Y = -0.0000`. El valor esperado es `Y = 0.0000`; el signo negativo viene de un error de redondeo del orden de 1e-16 que el formato conserva. Coincide con la línea base del plan. El caso 19 (a) (0°) sí da `Y = 0.0000`.
- **Campos numéricos de «Transformaciones Geométricas»:** son cuadros numéricos con flechas que muestran los valores con coma decimal según la configuración regional (por ejemplo `1,0000`), mientras que el resultado se muestra con punto (`X = 0.0000`). No es un fallo según el plan; queda como observación.
