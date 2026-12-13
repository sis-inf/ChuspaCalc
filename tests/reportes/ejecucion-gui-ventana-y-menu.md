# Informe de ejecución: pruebas manuales de ventana principal, menú y configuración GUI

**Fecha:** 2026-12-11
**Plan ejecutado:** `tests/casos/funcionales/gui-ventana-y-menu.md`
**Rama probada:** `dev`
**Commit SHA probado:** `f367b971a159c13f32eb516b7944cde06d3ae6cf`
**Issue:** #2547

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 11 Home 10.0.26300 (MINGW64_NT-10.0-26300, Git Bash) |
| Python | 3.12.10 |
| PySide6 | 6.12.0 |
| pytest | 9.2.0 |
| Git | 2.55.0.windows.5 |
| pip | 26.3 |
| Escala de pantalla | 125 % |

Detalle completo en `tests/manuales/evidencias/gui-ventana-y-menu/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron los 16 casos `CALC-GUI-01` a `CALC-GUI-16`.

- **Total: 14 Pasa, 2 Falla, 0 Bloqueado.**
- **Falla:** CALC-GUI-04 (las herramientas «Calculadora científica» y «Números complejos» muestran el área central vacía) y CALC-GUI-16 (el CLI no muestra el mensaje «en construcción» que espera el plan para «Ley de Ohm»).
- Bugs abiertos: #2599 (CALC-GUI-04) y #2598 (CALC-GUI-16).

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-GUI-01 | Ventana con título `ChuspaCalc`; menús Archivo, Carrera, Herramientas y Ayuda; área central vacía; barra de estado `Lista para usar`; sin diálogos de error. Tamaño medido: 1250x875 px físicos a 125 % de escala = 1000x700 lógicos, ventana no maximizada | Pasa | `CALC-GUI-01.png`, `CALC-GUI-01.txt` | |
| CALC-GUI-02 | Los cinco submenús muestran las carreras en el orden del plan, con 3, 4, 4, 5 y 5 herramientas y los nombres esperados | Pasa | `CALC-GUI-02-civil.png`, `CALC-GUI-02-electrica.png`, `CALC-GUI-02-geometria.png`, `CALC-GUI-02-matematicas.png`, `CALC-GUI-02-sistemas.png` | |
| CALC-GUI-03 | El menú Herramientas lista 21 opciones en el orden de las carreras, sin repetidas ni «Sin herramientas disponibles» | Pasa | `CALC-GUI-03.png` | |
| CALC-GUI-04 | 19 de 21 herramientas muestran su pantalla y la barra `Herramienta activa: <Clase>`. «Calculadora científica» (`HerramientaCalculadoraCientifica`) y «Números complejos» (`HerramientaNumerosComplejos`) dejan el área central vacía, sin error en la terminal | Falla | `CALC-GUI-04-01-carga-critica-euler.png` a `CALC-GUI-04-21-tablas-verdad.png` (21 capturas; ver 04-12 y 04-15) | #2599 |
| CALC-GUI-05 | Pantalla de Tabla ASCII con sus secciones y el botón Limpiar todo; barra `Herramienta activa: HerramientaTablaAscii` | Pasa | `CALC-GUI-05.png` | |
| CALC-GUI-06 | Al cambiar a Tablas de verdad no queda rastro de Conversión de bases; al volver, los cuatro campos están vacíos con ejemplos en gris. Se repitió el cambio 5 veces más sin contenido mezclado | Pasa | `CALC-GUI-06-a.png`, `CALC-GUI-06-b.png`, `CALC-GUI-06-c.png` | |
| CALC-GUI-07 | Al elegir de nuevo Conversión de bases, la herramienta se recarga con los campos vacíos, sin pantallas duplicadas y con la barra de estado actualizada | Pasa | `CALC-GUI-07-a.png`, `CALC-GUI-07-b.png` | |
| CALC-GUI-08 | `config.yaml` no existe; `load_font_scale()` imprime `1.0`; la ventana abre con texto de tamaño normal | Pasa | `CALC-GUI-08.txt`, `CALC-GUI-08-ventana.png` | |
| CALC-GUI-09 | `save_font_scale(1.25)` y `save_font_scale(1.5)` imprimen `1.25` y `1.5`; se crea `config.yaml` con `font_scale: 1.25` y luego `font_scale: 1.5`; el texto se ve más grande con 1.25 y aún más con 1.5 | Pasa | `CALC-GUI-09.txt`, `CALC-GUI-09-escala-125.png`, `CALC-GUI-09-escala-150.png` | |
| CALC-GUI-10 | `save_font_scale(2.0)` falla con `ValueError: Escala inválida: 2.0. Opciones válidas: [1.0, 1.25, 1.5]` (código 1); con `font_scale: 2.0` escrito a mano, `load_font_scale()` imprime `1.0`; la ventana abre con texto normal | Pasa | `CALC-GUI-10.txt`, `CALC-GUI-10-escala-invalida.png` | |
| CALC-GUI-11 | Con `[esto no es un mapa` y con `solo una linea`, `load_font_scale()` imprime `1.0` y la ventana abre con texto normal, sin diálogo de error | Pasa | `CALC-GUI-11.txt`, `CALC-GUI-11-a-yaml-roto.png`, `CALC-GUI-11-b-no-mapa.png` | |
| CALC-GUI-12 | Diálogo `Acerca de ChuspaCalc` con versión, descripción, especialidades, licencia, créditos y enlace de documentación, solo con el botón Cerrar; se cierra con el botón y con Esc, y la ventana principal sigue funcionando | Pasa | `CALC-GUI-12-dialogo.png`, `CALC-GUI-12-tras-esc.png` | |
| CALC-GUI-13 | Con el rango 65 a 70 listado, el contenido se adapta al maximizar, reducir, agrandar y minimizar/reabrir; las filas A a F se conservan, los menús y la barra de estado siguen visibles y no hay errores | Pasa | `CALC-GUI-13-a-listado.png`, `CALC-GUI-13-b-maximizada.png`, `CALC-GUI-13-c-reducida.png`, `CALC-GUI-13-d-agrandada.png`, `CALC-GUI-13-e-tras-minimizar.png` | |
| CALC-GUI-14 | Ctrl+1 y Ctrl+9 no producen ningún efecto: la herramienta sigue igual y no hay diálogos de error | Pasa | `CALC-GUI-14.png` | |
| CALC-GUI-15 | La ventana se cierra sin errores con Archivo → Salir y con la X; código de salida 0 en ambos | Pasa | `CALC-GUI-15.txt` | |
| CALC-GUI-16 | El listado muestra 21 herramientas repartidas 3, 4, 4, 5 y 5, con los nombres del caso 02. `python -m chuspacalc "Ley de Ohm"` imprime `Ley de Ohm: Calcula voltaje, corriente o resistencia a partir de las otras dos magnitudes.` y `Usa --help para consultar las opciones de cálculo.` (código 0); el plan esperaba `La herramienta 'Ley de Ohm' aún está en construcción y no está disponible.` | Falla | `CALC-GUI-16.txt` | #2598 |

Todos los archivos de evidencia están en `tests/manuales/evidencias/gui-ventana-y-menu/`.

## Notas

- **Forma de ejecución:** los casos de consola (08, 09, 10, 11, 15 y 16) se ejecutaron con un ayudante que guarda en `CALC-GUI-XX.txt` el comando, la salida y el código de salida. Los casos de interfaz se ejecutaron a mano en la ventana abierta con `python -m chuspacalc.app`, y cada resultado se documentó con una captura PNG con el ID del caso en el nombre. Los scripts auxiliares no forman parte del repositorio.
- **Diferencias con las precondiciones del plan:** el plan está escrito para PowerShell; se usó Git Bash. `$LASTEXITCODE` se sustituyó por el código de salida que registra el ayudante, y `Test-Path` por `test -f`. Los demás comandos se ejecutaron sin cambios.
- **Configuración del usuario:** antes de empezar no existía `config.yaml`. Al terminar los casos 08 a 11 se eliminó el archivo de prueba y la carpeta `.config/chuspacalc`, de modo que el equipo quedó como estaba.
- **CALC-GUI-01 (tamaño):** el tamaño se midió con un script que lee el área cliente de la ventana y la convierte a píxeles lógicos con la escala de pantalla (125 %). Una primera medición dio 776x700 porque la ventana ya había sido modificada; se repitió con la ventana recién abierta y sin tocarla, y dio 1000x700. El código coincide: `ventana_principal.py` llama a `self.resize(1000, 700)`.
- **CALC-GUI-04 (Falla):** en `herramienta_calculadora_cientifica.py` (líneas 172 a 174) y `herramienta_numeros_complejos.py` (líneas 18 y 19), `crear_widget()` devuelve un `QWidget()` sin layout ni controles. La ventana carga el widget y actualiza la barra de estado, pero no hay nada que mostrar. Las otras 19 herramientas muestran su pantalla.
- **CALC-GUI-16 (Falla):** la frase «en construcción» no existe en `src/chuspacalc/` ni en `tests/`. En `cli.py`, una herramienta sin cálculo registrado imprime `nombre: descripción`, y si tiene cálculo registrado agrega la línea `Usa --help para consultar las opciones de cálculo.`. Queda por decidir si se corrige el CLI o el plan. El mismo desajuste se observó en CALC-EL2-33 (issue #2531).
- **Versión del plan:** el plan se fusionó en `dev` en el commit `ca75fba`; esta ejecución se hizo sobre `f367b97`, más reciente.
