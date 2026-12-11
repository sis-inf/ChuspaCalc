# Informe de ejecución: pruebas manuales del módulo civil (pandeo, diseño vial y terreno)

**Fecha:** 2026-12-11
**Plan ejecutado:** `tests/casos/funcionales/modulo-civil-pandeo-vial-terreno.md`
**Rama probada:** `dev`
**Commit SHA probado:** `9fc407c3c569a9059312777d17680d80df0aaca6`
**Issue:** #2529

## Entorno

| Elemento | Valor |
|---|---|
| Sistema operativo | Windows 10 (MINGW64_NT-10.0-19045, Git Bash) |
| Python | 3.11.2 |
| PySide6 | 6.12.1 |
| Git | 2.55.0.windows.5 |
| pip | 22.3.1 |

Detalle completo en `tests/manuales/evidencias/modulo-civil-pandeo-vial-terreno/00-entorno.txt`.

## Resumen ejecutivo

Se ejecutaron los 34 casos `CALC-CIV2-01` a `CALC-CIV2-34`. Pasaron 31, fallaron 2 y 1 quedó bloqueado.

- Casos 31 y 32: `combinar_cargas_lrfd` no valida el signo de los factores de carga y devuelve `-40.0` y `40.0` en lugar de rechazarlos con `ErrorValidacion`. Bug: #2570.
- Caso 34: bloqueado, porque la combinación sísmica no está implementada.
- Los 28 casos de consola y los 6 de GUI restantes coinciden con los resultados del plan.

## Resultados por caso

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-CIV2-01 | `12337005.501361698` | Pasa | `CALC-CIV2-01.txt` | |
| CALC-CIV2-02 | `3084251.3753404245` | Pasa | `CALC-CIV2-02.txt` | |
| CALC-CIV2-03 | `49348022.00544679` | Pasa | `CALC-CIV2-03.txt` | |
| CALC-CIV2-04 | `25177562.24767694` | Pasa | `CALC-CIV2-04.txt` | |
| CALC-CIV2-05 | `200.0` | Pasa | `CALC-CIV2-05.txt` | |
| CALC-CIV2-06 | `150.0` | Pasa | `CALC-CIV2-06.txt` | |
| CALC-CIV2-07 | `{'basica': 150.0, 'viento_presion': 170.0, 'viento_succion': 130.0, 'critica': 170.0}` | Pasa | `CALC-CIV2-07.txt` | |
| CALC-CIV2-08 | `2.5` | Pasa | `CALC-CIV2-08.txt` | |
| CALC-CIV2-09 | `0.08596481292709635` | Pasa | `CALC-CIV2-09.txt` | |
| CALC-CIV2-10 | `0.011` | Pasa | `CALC-CIV2-10.txt` | |
| CALC-CIV2-11 | `0.00022756666666666668` | Pasa | `CALC-CIV2-11.txt` | |
| CALC-CIV2-12 | `300.0` | Pasa | `CALC-CIV2-12.txt` | |
| CALC-CIV2-13 | `100.0` | Pasa | `CALC-CIV2-13.txt` | |
| CALC-CIV2-14 | GUI: Biarticulada `1.2337e+07`; Empotrada-Libre `3.0843e+06`; Limpiar vacía los campos y vuelve a Biarticulada, sin mensaje de error | Pasa | `CALC-CIV2-14-biarticulada.png`, `CALC-CIV2-14-empotrada-libre.png`, `CALC-CIV2-14-limpiar.png` | |
| CALC-CIV2-15 | GUI: `Carga última de diseño: 200.00 kN` | Pasa | `CALC-CIV2-15-gui.png` | |
| CALC-CIV2-16 | GUI: `PENDIENTE: 2.50% \| PERALTE: 0.0860`; tras Limpiar los campos quedan vacíos y la fricción conserva `0.15` | Pasa | `CALC-CIV2-16-calcular.png`, `CALC-CIV2-16-limpiar.png` | |
| CALC-CIV2-17 | `-2.5` | Pasa | `CALC-CIV2-17.txt` | |
| CALC-CIV2-18 | `-0.0910087967682259`, un peralte negativo sin error | Pasa | `CALC-CIV2-18.txt` | |
| CALC-CIV2-19 | `25.0` | Pasa | `CALC-CIV2-19.txt` | |
| CALC-CIV2-20 | `0.0` | Pasa | `CALC-CIV2-20.txt` | |
| CALC-CIV2-21 | `python -m chuspacalc "Diseño Vial"` imprime `Diseño Vial: Calcula pendiente y peralte de curva para diseño vial.` (código 0), ya no el aviso de "en construcción"; `listar --carrera civil` muestra la sección Ingeniería Civil (código 0) | Pasa | `CALC-CIV2-21.txt` | |
| CALC-CIV2-22 | `ErrorValidacion: momento_inercia debe ser mayor que 0` (código 1) | Pasa | `CALC-CIV2-22.txt` | |
| CALC-CIV2-23 | `ErrorValidacion: condicion_apoyo debe ser una de: ['biarticulada', 'empotrada-libre', 'empotrada-empotrada', 'empotrada-articulada']. Valor recibido: libre-libre` (código 1) | Pasa | `CALC-CIV2-23.txt` | |
| CALC-CIV2-24 | `ErrorValidacion: El valor de 'carga_muerta' no puede ser negativo (valor recibido: -1.0).` (código 1) | Pasa | `CALC-CIV2-24.txt` | |
| CALC-CIV2-25 | `ErrorDisenoVial: La distancia horizontal debe ser mayor a 0` (código 1) | Pasa | `CALC-CIV2-25.txt` | |
| CALC-CIV2-26 | GUI: resultado vacío y, en rojo, `Error: El valor de 'radio_curva' debe ser mayor que cero.`; la aplicación sigue abierta | Pasa | `CALC-CIV2-26-gui.png` | |
| CALC-CIV2-27 | GUI: resultado vacío y, en rojo, `Error: El valor de 'friccion_lateral' no puede ser menor que 0.0 (valor recibido: -0.1).` | Pasa | `CALC-CIV2-27-gui.png` | |
| CALC-CIV2-28 | `ErrorValidacion: El valor de 'radio' debe ser mayor que 0` (código 1) | Pasa | `CALC-CIV2-28.txt` | |
| CALC-CIV2-29 | GUI, módulo vacío: `Error: el campo modulo_elasticidad es obligatorio.`; inercia `-5`: `Error: el valor de momento_inercia debe ser positivo.`; módulo `abc`: `Error: «abc» no es un número válido.` En los tres, Carga crítica queda en `—` | Pasa | `CALC-CIV2-29a-gui.png`, `CALC-CIV2-29b-gui.png`, `CALC-CIV2-29c-gui.png` | |
| CALC-CIV2-30 | `ErrorValidacion: El valor de 'profundidad' debe ser mayor que cero (valor recibido: 0.0).` (código 1) | Pasa | `CALC-CIV2-30.txt` | |
| CALC-CIV2-31 | `-40.0` (código 0): no rechaza el factor de carga muerta negativo | Falla | `CALC-CIV2-31.txt` | #2570 |
| CALC-CIV2-32 | `40.0` (código 0): no rechaza el factor de carga viva negativo | Falla | `CALC-CIV2-32.txt` | #2570 |
| CALC-CIV2-33 | `{'basica': 150.0, 'viento_presion': 170.0, 'viento_succion': 130.0, 'critica': 170.0}` | Pasa | `CALC-CIV2-33.txt` | |
| CALC-CIV2-34 | `['combinacion_servicio', 'combinar_cargas_asd', 'combinar_cargas_lrfd']`: no existe una combinación sísmica | Bloqueado | `CALC-CIV2-34.txt` | |

Todos los archivos de evidencia están en `tests/manuales/evidencias/modulo-civil-pandeo-vial-terreno/`.

## Notas

- **CALC-CIV2-21:** el plan espera que el CLI responda que la herramienta está en construcción. Tras la corrección de #2480, el CLI muestra la descripción de la herramienta. El caso registra el comportamiento actual del CLI y no verifica los cálculos, por lo que se marca Pasa; el texto esperado del plan quedó desactualizado.
- **CALC-CIV2-18:** el peralte negativo sin error es el comportamiento descrito en el plan y se registra como observación.
- **CALC-CIV2-31 y 32:** el plan prevé este comportamiento y pide registrar Falla y abrir un bug. Un solo bug, #2570, cubre ambos casos porque tienen la misma causa: la función no valida el signo de `factor_muerta` ni de `factor_viva`.
- **Capturas de GUI:** en algunas capturas el campo Longitud muestra `4.`, equivalente a `4`. En el caso 15, los campos de carga muestran la coma decimal del sistema (`100,00 kN`) y el resultado usa punto (`200.00 kN`); no se considera un fallo del plan.
- **Forma de ejecución:** los 28 casos de consola se ejecutaron con un script en Git Bash que corre los comandos del plan tal como aparecen y guarda la salida de cada uno con su código de salida. Se usó `PYTHONUTF8=1`. El script no forma parte del repositorio.
- **Diferencias con las precondiciones del plan:** se usó Git Bash en lugar de PowerShell y un entorno virtual `.venv` con el paquete instalado en modo editable.
