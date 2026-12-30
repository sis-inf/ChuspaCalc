# Plan de pruebas manuales: historial, comparación y estadísticas

## 1. Objetivo y alcance

**Objetivo:** verificar a mano el historial de cálculos, la comparación de resultados y las estadísticas de uso de ChuspaCalc, con datos concretos y resultados exactos tomados de la rama `dev`.

**Cubierto:**

- Historial en memoria: clase `Historial` en `src/chuspacalc/core/historial.py`.
- Comparación numérica: `comparar_resultados` y `comparar_diccionarios_resultados` en `src/chuspacalc/core/comparar.py`.
- Diálogo de comparación: `DialogoCompararHistorial` en `src/chuspacalc/ui/dialogo_comparar_historial.py`.
- Estadísticas de uso: `PanelEstadisticasUso` en `src/chuspacalc/ui/panel_estadisticas_uso.py`.
- Comprobación de que los cálculos no se registran solos y de que el historial no se guarda entre reinicios.

**Fuera de esta suite:**

- `PanelHistorial` (`src/chuspacalc/ui/panel_historial.py`): el archivo no incluye su constructor ni sus botones, y no está conectado a la ventana. No se ejecutó en la preparación de este plan.
- Exportación a JSON y Markdown.
- Pruebas de las demás herramientas de cálculo.

**Limitaciones conocidas de `dev` (al preparar este plan):**

- `PanelHistorial`, `PanelEstadisticasUso` y `DialogoCompararHistorial` solo aparecen en los archivos donde se definen. Ningún otro archivo los usa, así que no se abren desde los menús de la ventana.
- Ninguna herramienta llama a `agregar_calculo`: los cálculos no se registran solos en el historial.
- El historial vive solo en memoria. No hay persistencia en disco entre reinicios.
- No existe una acción de "recargar entradas" hacia las herramientas. Solo se consultan con `obtener_historial` y `obtener_ultimo`.
- El diálogo de comparación solo muestra dos entradas lado a lado. No calcula diferencias. Las diferencias las calcula `comparar.py`.
- Por esto, los casos se ejecutan con Python en la terminal.

## 2. Entorno y precondiciones

- Python 3.10 o superior.
- PySide6 instalado.
- Rama `dev` actualizada y paquete `chuspacalc` instalado en el entorno que se use.
- Terminal ubicada dentro de la carpeta del clon del repositorio.
- Arranque de la GUI: `python -m chuspacalc.app`
- Arranque del CLI: `python -m chuspacalc`
- Los comandos de los casos se ejecutan con el mismo intérprete que tiene `chuspacalc` instalado.
- Los casos del diálogo y de las estadísticas usan el modo sin ventana: en PowerShell, `$env:QT_QPA_PLATFORM='offscreen'` antes del comando. Puede salir un aviso de fuentes de Qt (`QFontDatabase: Cannot find font directory`). Es ruido del modo sin ventana y no es un fallo.
- Los resultados se escriben tal cual salen, con todos los decimales.
- Los timestamps cambian en cada ejecución. Por eso los casos no los comparan.

## 3. Casos de prueba

### CALC-HIST-01
- **Tipo:** Válido
- **Escenario:** el historial nuevo está vacío.
- **Datos de entrada concretos:** `Historial()` sin cálculos.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.core.historial import Historial as H; h=H(); print(h.obtener_historial(), h.obtener_ultimo())"`
- **Resultado esperado verificable:** `[] None`

### CALC-HIST-02
- **Tipo:** Válido
- **Escenario:** registrar dos cálculos y consultar el historial (la entrada más reciente va primero).
- **Datos de entrada concretos:** `agregar_calculo('Ley de Ohm', {'voltaje':12,'resistencia':4}, {'corriente':3.0})` y `agregar_calculo('Divisor de tension', {'vin':12,'r1':1000,'r2':2000}, {'vout':8.0})`
- **Pasos de ejecución:**
  1. Ejecutar:
     `python -c "from chuspacalc.core.historial import Historial as H`
     `h=H()`
     `h.agregar_calculo('Ley de Ohm',{'voltaje':12,'resistencia':4},{'corriente':3.0})`
     `h.agregar_calculo('Divisor de tension',{'vin':12,'r1':1000,'r2':2000},{'vout':8.0})`
     `x=h.obtener_historial(); print(len(x), x[0]['herramienta'], x[1]['herramienta'], sorted(x[0].keys()))"`
- **Resultado esperado verificable:** `2 Divisor de tension Ley de Ohm ['herramienta', 'parametros', 'resultado', 'timestamp']`

### CALC-HIST-03
- **Tipo:** Válido
- **Escenario:** agregar una nota a una entrada existente.
- **Datos de entrada concretos:** nota `prueba` sobre la entrada más reciente.
- **Pasos de ejecución:**
  1. Ejecutar:
     `python -c "from chuspacalc.core.historial import Historial as H`
     `h=H()`
     `h.agregar_calculo('Ley de Ohm',{'voltaje':12,'resistencia':4},{'corriente':3.0})`
     `x=h.obtener_historial()`
     `print(h.editar_nota(x[0]['timestamp'],'prueba'), h.obtener_ultimo()['nota'])"`
- **Resultado esperado verificable:** `True prueba`

### CALC-HIST-04
- **Tipo:** Inválido
- **Escenario:** editar la nota de una entrada que no existe.
- **Datos de entrada concretos:** timestamp `no-existe`.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.core.historial import Historial as H; h=H(); print(h.editar_nota('no-existe','x'))"`
- **Resultado esperado verificable:** `False` (no hay error).

### CALC-HIST-05
- **Tipo:** Válido
- **Escenario:** limpiar el historial.
- **Datos de entrada concretos:** un cálculo registrado y luego `limpiar()`.
- **Pasos de ejecución:**
  1. Ejecutar:
     `python -c "from chuspacalc.core.historial import Historial as H`
     `h=H()`
     `h.agregar_calculo('Ley de Ohm',{'voltaje':12,'resistencia':4},{'corriente':3.0})`
     `h.limpiar(); print(h.obtener_historial(), h.obtener_ultimo())"`
- **Resultado esperado verificable:** `[] None`

### CALC-HIST-06
- **Tipo:** Borde
- **Escenario:** superar el límite de 20 entradas.
- **Datos de entrada concretos:** 25 cálculos con herramientas `T0` a `T24`.
- **Pasos de ejecución:**
  1. Ejecutar:
     `python -c "from chuspacalc.core.historial import Historial as H`
     `h=H()`
     `for i in range(25): h.agregar_calculo('T'+str(i),{},{})`
     `print(len(h.obtener_historial()), h.obtener_historial()[0]['herramienta'], h.obtener_historial()[-1]['herramienta'])"`
- **Resultado esperado verificable:** `20 T24 T5` (se descartan `T0` a `T4`).

### CALC-HIST-07
- **Tipo:** Borde
- **Escenario:** comprobar que ningún archivo del programa registra cálculos solo (no hay registro automático).
- **Datos de entrada concretos:** búsqueda de llamadas a `.agregar_calculo` en `src/chuspacalc`.
- **Pasos de ejecución:**
  1. Ejecutar: `Get-ChildItem src\chuspacalc -Recurse -Filter *.py | Select-String -Pattern '\.agregar_calculo' | Select-Object Filename, LineNumber | Format-Table -AutoSize`
- **Resultado esperado verificable:** no sale ninguna línea. El ejecutor lo anota como observación: el registro automático descrito en el Issue no existe en `dev`.

### CALC-HIST-08
- **Tipo:** Borde
- **Escenario:** persistencia entre reinicios: un historial nuevo en otro arranque está vacío.
- **Datos de entrada concretos:** primer arranque con un cálculo registrado, segundo arranque con un `Historial()` nuevo.
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.core.historial import Historial as H; h=H(); h.agregar_calculo('Ley de Ohm',{'voltaje':12,'resistencia':4},{'corriente':3.0}); print(len(h.obtener_historial()))"`
  2. Ejecutar de nuevo, en un arranque nuevo: `python -c "from chuspacalc.core.historial import Historial as H; h=H(); print(h.obtener_historial(), h.obtener_ultimo())"`
- **Resultado esperado verificable:** paso 1: `1`. Paso 2: `[] None`. El historial no se conserva entre reinicios.

### CALC-HIST-09
- **Tipo:** Válido
- **Escenario:** comparar dos resultados distintos.
- **Datos de entrada concretos:** `comparar_resultados(3.0, 3.5)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.core.comparar import comparar_resultados as c; print(c(3.0,3.5))"`
- **Resultado esperado verificable:** `{'equivalente': False, 'resultado1': 3.0, 'resultado2': 3.5, 'diferencia': 0.5, 'tolerancia': 1e-06}`

### CALC-HIST-10
- **Tipo:** Válido
- **Escenario:** comparar dos resultados iguales.
- **Datos de entrada concretos:** `comparar_resultados(3.0, 3.0)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.core.comparar import comparar_resultados as c; print(c(3.0,3.0))"`
- **Resultado esperado verificable:** `{'equivalente': True, 'resultado1': 3.0, 'resultado2': 3.0, 'diferencia': 0.0, 'tolerancia': 1e-06}`

### CALC-HIST-11
- **Tipo:** Borde
- **Escenario:** diferencia dentro de la tolerancia por defecto.
- **Datos de entrada concretos:** `comparar_resultados(1.0, 1.0000005)`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.core.comparar import comparar_resultados as c; print(c(1.0,1.0000005))"`
- **Resultado esperado verificable:** `{'equivalente': True, 'resultado1': 1.0, 'resultado2': 1.0000005, 'diferencia': 5.00000000069889e-07, 'tolerancia': 1e-06}`

### CALC-HIST-12
- **Tipo:** Válido
- **Escenario:** comparar dos diccionarios de resultados con claves distintas.
- **Datos de entrada concretos:** `{'corriente':3.0,'u':'A','solo':1}` y `{'corriente':3.5,'u':'A','otro':2}`
- **Pasos de ejecución:**
  1. Ejecutar: `python -c "from chuspacalc.core.comparar import comparar_diccionarios_resultados as d; print(d({'corriente':3.0,'u':'A','solo':1},{'corriente':3.5,'u':'A','otro':2}))"`
- **Resultado esperado verificable:** `{'diferencias_numericas': {'corriente': {'valor_a': 3.0, 'valor_b': 3.5, 'diferencia_absoluta': 0.5, 'diferencia_porcentual': 16.666666666666664}}, 'coincidentes': ['u'], 'claves_disjuntas': {'solo_a': ['solo'], 'solo_b': ['otro']}}`

### CALC-HIST-13
- **Tipo:** Inválido
- **Escenario:** comparar con tolerancia negativa y con datos que no son diccionarios.
- **Datos de entrada concretos:** `comparar_resultados(1, 2, -1)`, `comparar_diccionarios_resultados([], {})` y `comparar_diccionarios_resultados({}, {}, -1)`
- **Pasos de ejecución:**
  1. Ejecutar:
     `python -c "from chuspacalc.core.comparar import comparar_resultados as c, comparar_diccionarios_resultados as d`
     `try: c(1,2,-1)`
     `except Exception as e: print(repr(e))`
     `for a in (([],{}),({}, {}, -1)):`
     `    try: print(d(*a))`
     `    except Exception as e: print(repr(e))"`
- **Resultado esperado verificable:**
  - `ValueError('La tolerancia no puede ser negativa.')`
  - `TypeError('Los resultados deben ser diccionarios.')`
  - `ValueError('La tolerancia debe ser un numero finito no negativo.')`

### CALC-HIST-14
- **Tipo:** Válido
- **Escenario:** diálogo de comparación con dos entradas (no muestra la clave `id`).
- **Datos de entrada concretos:** entradas `{'herramienta':'A','id':1}` y `{'herramienta':'B'}`.
- **Pasos de ejecución:**
  1. Ejecutar:
     `$env:QT_QPA_PLATFORM='offscreen'; python -c "from PySide6.QtWidgets import QApplication`
     `a=QApplication([])`
     `from chuspacalc.ui.dialogo_comparar_historial import DialogoCompararHistorial as D`
     `d=D({'herramienta':'A','id':1},{'herramienta':'B'}); print(d.windowTitle(), d._formatear_entrada({'herramienta':'A','id':1}))"`
- **Resultado esperado verificable:** `Comparación de historial <b>herramienta</b>: A`

### CALC-HIST-15
- **Tipo:** Borde
- **Escenario:** diálogo de comparación con una entrada vacía.
- **Datos de entrada concretos:** entrada `{}`.
- **Pasos de ejecución:**
  1. Ejecutar:
     `$env:QT_QPA_PLATFORM='offscreen'; python -c "from PySide6.QtWidgets import QApplication`
     `a=QApplication([])`
     `from chuspacalc.ui.dialogo_comparar_historial import DialogoCompararHistorial as D`
     `print(D._formatear_entrada({}))"`
- **Resultado esperado verificable:** `No hay datos disponibles.`

### CALC-HIST-16
- **Tipo:** Borde
- **Escenario:** estadísticas de uso con el historial vacío.
- **Datos de entrada concretos:** `PanelEstadisticasUso([])`
- **Pasos de ejecución:**
  1. Ejecutar:
     `$env:QT_QPA_PLATFORM='offscreen'; python -c "from PySide6.QtWidgets import QApplication`
     `a=QApplication([])`
     `from chuspacalc.ui.panel_estadisticas_uso import PanelEstadisticasUso as P`
     `p=P([]); print(p.generar_resumen(), p.generar_grafico_barras(), p._tabla.rowCount())"`
- **Resultado esperado verificable:** `{'herramientas': {}, 'carreras': {}} [] 0`

### CALC-HIST-17
- **Tipo:** Válido
- **Escenario:** estadísticas de uso al registrar ejecuciones exitosas y con error.
- **Datos de entrada concretos:** `actualizar_estadisticas('Ley de Ohm', True)`, `('Ley de Ohm', False)` y `('Divisor', True)`.
- **Pasos de ejecución:**
  1. Ejecutar:
     `$env:QT_QPA_PLATFORM='offscreen'; python -c "from PySide6.QtWidgets import QApplication`
     `a=QApplication([])`
     `from chuspacalc.ui.panel_estadisticas_uso import PanelEstadisticasUso as P`
     `p=P([])`
     `p.actualizar_estadisticas('Ley de Ohm',True); p.actualizar_estadisticas('Ley de Ohm',False); p.actualizar_estadisticas('Divisor',True)`
     `print(p.metricas, p._tabla.rowCount(), p._tabla.item(0,1).text(), p._tabla.item(0,4).text())"`
- **Resultado esperado verificable:** `{'Ley de Ohm': {'exitosas': 1, 'fallidas': 1, 'especialidad': 'Sin especialidad'}, 'Divisor': {'exitosas': 1, 'fallidas': 0, 'especialidad': 'Sin especialidad'}} 2 Sin especialidad 2`

### CALC-HIST-18
- **Tipo:** Válido
- **Escenario:** estadísticas de uso con el historial poblado.
- **Datos de entrada concretos:** historial con `Ley de Ohm` (carrera `Electrica`) dos veces y `Tabla ASCII` una vez sin carrera.
- **Pasos de ejecución:**
  1. Ejecutar:
     `$env:QT_QPA_PLATFORM='offscreen'; python -c "from PySide6.QtWidgets import QApplication`
     `a=QApplication([])`
     `from chuspacalc.ui.panel_estadisticas_uso import PanelEstadisticasUso as P`
     `q=P([{'herramienta':'Ley de Ohm','carrera':'Electrica'},{'herramienta':'Ley de Ohm','carrera':'Electrica'},{'herramienta':'Tabla ASCII'}])`
     `print(q.generar_resumen(), q.generar_grafico_barras())"`
- **Resultado esperado verificable:** `{'herramientas': {'Ley de Ohm': 2, 'Tabla ASCII': 1}, 'carreras': {'Electrica': 2}} [('Ley de Ohm', 2), ('Tabla ASCII', 1)]`

## 4. Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|----|----------------|-------------------------------|-----------|---------|
|    |                |                               |           |         |