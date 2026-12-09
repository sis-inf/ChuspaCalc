# Informe de ejecución: suite manual de prueba de humo

**Fecha:** 2026-12-09
**Plan ejecutado:** `tests/casos/regresion/smoke-suite.md`
**Rama probada:** `test/ejecucion-smoke-suite`, actualizada con `dev`
**Commit SHA probado:** `7f30f0b3f60f14da64e58bb461ba240e8cca8365` (punta de `dev` sobre la que se apoya la rama)
**Issue:** #2444

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 10 (MINGW64_NT-10.0-19045, Git Bash) |
| Python | 3.11.2 |
| PySide6 | 6.12.1 |
| pip | 22.3.1 |

Detalle completo en `tests/manuales/evidencias/smoke-suite/00-entorno.txt`. El script registró también `fd0593c83b911372320c392b1c6bb2725d274739`, que es el commit de la rama con las evidencias de la ejecución anterior; el código probado es el de `7f30f0b`, y la diferencia entre ambos se limita a archivos de `tests/`.

## Resumen ejecutivo

Se ejecutaron los 12 casos `CALC-SMK-01` a `CALC-SMK-12` en un entorno virtual nuevo: 11 pasan, ninguno falla y 1 queda bloqueado. No se activó el criterio de bloqueo inmediato.

- Una primera ejecución sobre `e7287cbef5c11807b1b545a1b49e8bce549cae2a` falló en los casos 09 y 10 por el bug #2480. Tras actualizar la rama con `dev`, donde #2480 ya está corregido, se repitió la suite completa y ambos casos pasan.
- Caso 11: la GUI no ofrece una opción de exportar, ni en los menús ni en la herramienta Carga Crítica de Euler, por lo que el flujo no se pudo verificar.

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-SMK-01 | Instalación editable en un entorno virtual nuevo sin errores. `python --version` y la importación de PySide6 terminan con código 0 | Pasa | `CALC-SMK-01.txt`, `CALC-SMK-01-instalacion.txt` | |
| CALC-SMK-02 | La ventana principal abre y muestra los menús Archivo, Carrera, Herramientas y Ayuda | Pasa | `CALC-SMK-02-gui.png` | |
| CALC-SMK-03 | Carga crítica = `1.8270e+06` N, sin mensaje de error | Pasa | `CALC-SMK-03-gui.png` | |
| CALC-SMK-04 | Ley de Ohm abre con sus campos de voltaje, corriente y resistencia | Pasa | `CALC-SMK-04-gui.png` | |
| CALC-SMK-05 | Cálculo de áreas abre con su formulario (figura, base, altura) | Pasa | `CALC-SMK-05-gui.png` | |
| CALC-SMK-06 | Longitud, `1000` m a km: resultado `1.0` | Pasa | `CALC-SMK-06-gui.png` | |
| CALC-SMK-07 | Complemento a 2 abre con sus controles de conversión | Pasa | `CALC-SMK-07-gui.png` | |
| CALC-SMK-08 | `listar` agrupa las herramientas en 5 carreras; `listar --carrera civil` muestra solo Ingeniería Civil, con Carga Crítica de Euler | Pasa | `CALC-SMK-08.txt` | |
| CALC-SMK-09 | Ya no aparece el aviso de "en construcción". Imprime la descripción de Ley de Ohm y la indicación de usar `--help` (código 0) | Pasa | `CALC-SMK-09.txt`, `CALC-SMK-09-10-complementaria.txt` | |
| CALC-SMK-10 | JSON válido con las claves `herramienta`, `parametros` y `resultado` (código 0) | Pasa | `CALC-SMK-10.txt`, `CALC-SMK-09-10-complementaria.txt` | |
| CALC-SMK-11 | Con Carga Crítica de Euler abierta y calculada, ningún menú ofrece exportar: Archivo solo tiene Salir, Ayuda solo tiene Acerca de, Carrera agrupa las 5 carreras y Herramientas lista las 21 herramientas. La herramienta solo tiene los botones Calcular y Limpiar | Bloqueado | `CALC-SMK-11-euler.png`, `CALC-SMK-11-archivo.png`, `CALC-SMK-11-carrera.png`, `CALC-SMK-11-herramientas.png`, `CALC-SMK-11-ayuda.png` | |
| CALC-SMK-12 | Informa que no hay herramientas para `quimica` y lista los 5 códigos válidos | Pasa | `CALC-SMK-12.txt` | |

Todos los archivos de evidencia están en `tests/manuales/evidencias/smoke-suite/`.

## Notas

- **CALC-SMK-03:** el plan indica un valor cercano a `1.8277e6` N. La fórmula de Euler con los datos del caso, π²·E·I / (K·L)², da `1.82697e6` N, que la GUI muestra redondeado como `1.8270e+06`. La diferencia con el plan es de 0,04 %.
- **CALC-SMK-09 y 10:** el comando del plan no pasa valores, por eso la CLI responde con la descripción y el JSON trae `parametros` vacío y `resultado` en `null`. Como evidencia complementaria, `python -m chuspacalc "Ley de Ohm" --voltaje 10 --corriente 2` devuelve `resistencia: 5.0` Ω, en texto y con `--json`, ambos con código 0 (`CALC-SMK-09-10-complementaria.txt`).
- **Prueba complementaria y codificación:** al redirigir la salida a un archivo en Windows sin `PYTHONUTF8=1`, el comando de texto con `--voltaje` y `--corriente` terminó con `UnicodeEncodeError` al imprimir `Ω`. No afecta a los comandos del plan, que no imprimen ese carácter, y la evidencia complementaria se generó con `PYTHONUTF8=1`.
- **CALC-SMK-11:** además de las capturas, se revisó el código de `ui/ventana_principal.py` y `ui/constructor_menu.py` de la ejecución anterior, que coincide con los menús observados.
- **Diferencias con las precondiciones del plan:** se usó Git Bash en lugar de PowerShell en la terminal de VS Code, y no se ejecutó `python -m pip install --upgrade pip`.
