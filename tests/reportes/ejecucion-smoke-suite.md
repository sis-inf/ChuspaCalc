# Informe de ejecución: suite manual de prueba de humo

**Fecha:** 2026-12-08
**Plan ejecutado:** `tests/casos/regresion/smoke-suite.md`
**Rama probada:** `test/ejecucion-smoke-suite` (creada desde `dev`)
**Commit SHA probado:** `e7287cbef5c11807b1b545a1b49e8bce549cae2a`
**Issue:** #2444

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 10 (MINGW64_NT-10.0-19045, Git Bash) |
| Python | 3.11.2 |
| PySide6 | 6.12.1 |
| pip | 22.3.1 |

Detalle completo en `tests/manuales/evidencias/smoke-suite/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron o evaluaron los 12 casos `CALC-SMK-01` a `CALC-SMK-12`: 9 pasaron, 2 fallaron y 1 quedó bloqueado. No se activó el criterio de bloqueo inmediato.

- Casos 09 y 10: la CLI responde que la herramienta está en construcción, tanto en texto como con `--json`. Bug existente: #2480.
- Caso 11: la GUI no ofrece una opción para exportar, por lo que el flujo no se pudo verificar.

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-SMK-01 | Instalación editable en un entorno virtual nuevo sin errores. `python --version` y la importación de PySide6 terminan con código 0 | Pasa | `CALC-SMK-01.txt`, `CALC-SMK-01-instalacion.txt` | |
| CALC-SMK-02 | La ventana principal abre y muestra los menús Archivo, Carrera, Herramientas y Ayuda | Pasa | `CALC-SMK-02-gui.png` | |
| CALC-SMK-03 | Carga crítica = `1.8270e+06` N, sin mensaje de error | Pasa | `CALC-SMK-03-gui.png` | |
| CALC-SMK-04 | Ley de Ohm abre con sus campos y botones | Pasa | `CALC-SMK-04-gui.png` | |
| CALC-SMK-05 | Cálculo de áreas abre con su formulario | Pasa | `CALC-SMK-05-gui.png` | |
| CALC-SMK-06 | Longitud, `1000` m a km: resultado `1.0` | Pasa | `CALC-SMK-06-gui.png` | |
| CALC-SMK-07 | Complemento a 2 abre con sus controles de conversión | Pasa | `CALC-SMK-07-gui.png` | |
| CALC-SMK-08 | `listar` agrupa las herramientas en 5 carreras; `listar --carrera civil` muestra solo Ingeniería Civil, con Carga Crítica de Euler | Pasa | `CALC-SMK-08.txt` | |
| CALC-SMK-09 | `La herramienta 'Ley de Ohm' aún está en construcción y no está disponible.` (código 0) | Falla | `CALC-SMK-09.txt` | #2480 |
| CALC-SMK-10 | El mismo aviso en lugar de JSON; al parsearlo se obtiene `JSONDecodeError` | Falla | `CALC-SMK-10.txt` | #2480 |
| CALC-SMK-11 | No se encontró una opción de exportar en la GUI | Bloqueado | `CALC-SMK-11-gui.png` | |
| CALC-SMK-12 | Informa que no hay herramientas para `quimica` y lista los 5 códigos válidos | Pasa | `CALC-SMK-12.txt` | |

Todos los archivos de evidencia están en `tests/manuales/evidencias/smoke-suite/`.

## Notas

- **CALC-SMK-03:** el plan indica un valor cercano a `1.8277e6` N. La fórmula de Euler con los datos del caso, π²·E·I / (K·L)², da `1.82697e6` N, que coincide con lo mostrado. La diferencia con el plan es de 0,04 %.
- **CALC-SMK-11:** la captura muestra el menú Herramientas desplegado, sin opción de exportar. Además, se revisó el código del commit probado (`ui/ventana_principal.py` y `ui/constructor_menu.py`): Archivo solo contiene Salir, Ayuda solo contiene Acerca de, y Carrera solo agrupa herramientas.
- **Diferencias con las precondiciones del plan:** se usó Git Bash en lugar de PowerShell en la terminal de VS Code, y no se ejecutó `python -m pip install --upgrade pip`.
