# Capítulo 05 — Historial, comparación y estadísticas de uso

> **Estado de este capítulo:** el historial, el diálogo de comparación y el panel de estadísticas ya existen en el código de ChuspaCalc, pero **todavía no están integrados en la ventana principal**: ningún menú ni botón los abre. Para escribir este capítulo se ejecutó cada componente por separado, con un script de prueba externo, y las capturas son reales. Los detalles están en la sección [Limitaciones actuales](#5-limitaciones-actuales).

## 1. Propósito y qué aprenderás en este capítulo

ChuspaCalc incluye tres componentes pensados para revisar tu trabajo:

- **Historial:** guarda tus últimos cálculos con fecha y hora.
- **Comparación:** muestra dos cálculos lado a lado.
- **Estadísticas de uso:** cuenta cuántas veces usaste cada herramienta y cuántas veces terminó con error.

En este capítulo aprenderás a:

1. Entender qué guarda el historial y cuántos cálculos conserva.
2. Leer la lista del historial y agregar una nota a una entrada.
3. Comparar dos cálculos y ver cuánto difieren.
4. Interpretar la tabla de estadísticas de uso.
5. Saber cómo se vacía el historial.

**Requisitos previos**

- Tener ChuspaCalc instalado y funcionando (capítulo 01).
- Conocer la ventana principal (capítulo 02).
- Haber usado alguna herramienta, como Ley de Ohm o Divisor de tensión.

## 2. Explicación detallada paso a paso

### 2.1 Cómo se guarda cada cálculo

Cada cálculo del historial guarda estos datos:

| Dato | Qué es |
|---|---|
| `timestamp` | Fecha y hora exactas del cálculo, por ejemplo `2026-12-06T01:23:02.330689`. |
| `herramienta` | Nombre de la herramienta usada, por ejemplo `Ley de Ohm`. |
| `parametros` | Los datos que ingresaste. |
| `resultado` | Lo que devolvió la herramienta. |
| `nota` | Un comentario tuyo. Solo existe si agregaste una. |

Reglas del historial:

- **Conserva los últimos 20 cálculos.** Al llegar al cálculo 21, se descarta el más antiguo.
- **Vive solo mientras la aplicación está abierta.** Se guarda en la memoria del programa, por lo que al cerrar la aplicación se pierde.
- **Muestra primero el cálculo más reciente.**

### 2.2 Leer la lista del historial y agregar una nota

El panel de historial muestra una lista con una línea por cálculo, con el formato `Herramienta - fecha y hora`.

![Panel de historial con cinco cálculos: tres de Ley de Ohm y dos de Divisor de tensión, ordenados del más reciente al más antiguo](./captura-01-panel-historial.png)

**Qué ves en la captura:**

- Una lista de cinco líneas dentro de un recuadro blanco.
- La primera línea (arriba) es el cálculo más reciente: `Divisor de tensión - 2026-12-06T01:23:02.331037`.
- La última línea (abajo) es el más antiguo: `Ley de Ohm - 2026-12-06T01:23:02.330689`.
- La fecha y la hora aparecen en formato técnico: año-mes-día, la letra `T`, y luego hora:minuto:segundo con fracciones.
- La lista no muestra los datos del cálculo ni las notas. Para ver el detalle hay que abrir la comparación (sección 2.3).

**Para agregar una nota a una entrada (según el código):**

1. La acción de anotar necesita que haya **una sola** entrada seleccionada en la lista.
2. Entonces se abre un cuadro llamado **Anotar entrada**, con el campo **Comentario:**.
3. Escribes tu nota y aceptas.

Si hay dos entradas seleccionadas, o ninguna, no ocurre nada y no aparece ningún aviso. En el panel actual no hay ningún botón ni menú que ejecute esta acción (el panel está incompleto, ver sección 5), por lo que no se pudo probar el cuadro en pantalla: la nota de este capítulo se guardó con la función de edición del historial. La nota no se ve en la lista: aparece en el diálogo de comparación.

### 2.3 Comparar dos cálculos

El diálogo **Comparación de historial** muestra dos entradas una junto a la otra.

![Diálogo de comparación con la Entrada 1 (Ley de Ohm, 12 V y 2 A) a la izquierda y la Entrada 2 (Ley de Ohm, 24 V y 8 Ω, con una nota) a la derecha](./captura-02-comparacion.png)

**Qué ves en la captura:**

- Arriba, el título **Comparación de entradas del historial**.
- Dos columnas con los encabezados en negrita **Entrada 1** (izquierda) y **Entrada 2** (derecha).
- Debajo de cada encabezado, los campos de la entrada: `timestamp`, `herramienta`, `parametros` y `resultado`. Los nombres son los internos del programa, tal cual.
- La Entrada 1 es Ley de Ohm con voltaje 12 y corriente 2, y su resultado incluye `resistencia: 6.0` y `unidad_r: 'Ω'`.
- La Entrada 2 es Ley de Ohm con voltaje 24 y resistencia 8, y su resultado incluye `corriente: 3.0`. Esta entrada tiene además el campo `nota: Verificación de tarea`.
- Las dos columnas no quedan alineadas línea por línea, porque la Entrada 2 tiene una línea más (la nota).
- Abajo, el botón **Cerrar**, que ocupa todo el ancho de la ventana.

**Qué no hace el diálogo:** no calcula diferencias ni resalta los valores distintos. Tienes que compararlos tú. El programa sí incluye una función de cálculo de diferencias, que se muestra en el Ejemplo 1, pero este diálogo no la usa.

### 2.4 Interpretar las estadísticas de uso

El panel de estadísticas muestra una tabla de solo lectura, con una fila por herramienta.

![Tabla de estadísticas de uso con Ley de Ohm (3 exitosas, 1 con error, 4 en total) y Divisor de tensión (2 exitosas, 0 con error, 2 en total)](./captura-03-estadisticas.png)

**Qué ves en la captura:**

| Columna | Qué significa |
|---|---|
| **Módulo** | La herramienta usada. En la captura, el nombre "Divisor de tensión" aparece cortado ("Divisor de ...") porque la columna es angosta. |
| **Especialidad** | La carrera de la herramienta. Hoy siempre dice **Sin especialidad**, porque el historial no guarda ese dato. |
| **Exitosas** | Cuántas veces la herramienta terminó bien. |
| **Con error** | Cuántas veces terminó con un error de validación. |
| **Total** | Exitosas + Con error. |

En la captura, Ley de Ohm tiene 3 exitosas, 1 con error y un total de 4; Divisor de tensión tiene 2 exitosas, 0 con error y un total de 2.

### 2.5 Limpiar el historial

El historial se vacía de dos maneras:

- **Al cerrar la aplicación:** como vive en la memoria, cada vez que abres ChuspaCalc empiezas con el historial vacío.
- **Con la función `limpiar()` del programa:** vacía todo el historial. Hoy no existe un botón ni un menú que la ejecute.

## 3. Ejemplos completos de principio a fin

Los dos ejemplos usan cálculos reales de las herramientas **Ley de Ohm** y **Divisor de tensión**. Los resultados son exactamente los que devolvió el programa. Los cálculos se ejecutaron llamando directamente a las funciones de cálculo (`calcular_ohm` y `calcular_tension_salida`) desde un script externo, porque el historial todavía no se alimenta desde la ventana. Los pasos de ingreso de datos no se probaron en la interfaz.

### Ejemplo 1 — Comparar dos cálculos de Ley de Ohm

**Datos de entrada**

| Cálculo | Datos que ingresas | Resultado |
|---|---|---|
| A | Voltaje = 12 V, Corriente = 2 A | Resistencia = **6.0 Ω** |
| B | Voltaje = 24 V, Resistencia = 8 Ω | Corriente = **3.0 A** |

**Pasos**

1. Calcula **A** en Ley de Ohm: voltaje 12 y corriente 2, dejando la resistencia sin valor. El resultado es una resistencia de 6.0 Ω.
2. Calcula **B** en Ley de Ohm: voltaje 24 y resistencia 8, dejando la corriente sin valor. El resultado es una corriente de 3.0 A.
3. Los dos cálculos quedan en el historial. En el panel (sección 2.2), la lista los muestra como dos líneas `Ley de Ohm - ...`.
4. Abre el diálogo de comparación con esas dos entradas (sección 2.3; hoy solo es posible desde un script externo). Verás la Entrada 1 con el cálculo A y la Entrada 2 con el cálculo B.

**Resultado exacto**

La función de comparación del programa calcula, para cada valor numérico, la diferencia entre A y B:

| Magnitud | Valor en A | Valor en B | Diferencia absoluta | Diferencia porcentual |
|---|---|---|---|---|
| Voltaje | 12 | 24 | 12 | 100.0 % |
| Corriente | 2 | 3.0 | 1.0 | 50.0 % |
| Resistencia | 6.0 | 8 | 2.0 | 33.33333333333333 % |

Las unidades (`unidad_v`, `unidad_i`, `unidad_r`) coinciden en ambos cálculos, y no hay datos presentes en solo uno de ellos. La diferencia porcentual se calcula respecto del valor de A.

### Ejemplo 2 — Una sesión con 5 cálculos y 1 error

**Datos de entrada**

| N.º | Herramienta | Datos | Resultado |
|---|---|---|---|
| 1 | Ley de Ohm | Voltaje = 12, Corriente = 2 | Resistencia = 6.0 Ω |
| 2 | Ley de Ohm | Corriente = 0.5, Resistencia = 100 | Voltaje = 50.0 V |
| 3 | Divisor de tensión | Entrada = 12 V, R1 = 1000, R2 = 2000 | Salida = 8.0 V |
| 4 | Ley de Ohm | Voltaje = 24, Resistencia = 8 | Corriente = 3.0 A |
| 5 | Divisor de tensión | Entrada = 5 V, R1 = 1000, R2 = 1000 | Salida = 2.5 V |
| 6 | Ley de Ohm | Voltaje = 12, Resistencia = 0 | Error: "La resistencia no puede ser cero" |

**Pasos**

1. Realiza los cálculos 1 a 5 en orden.
2. Intenta el cálculo 6. La función de cálculo rechaza la resistencia igual a cero con el error de validación «La resistencia no puede ser cero». No se comprobó cómo muestra ese error la ventana de la herramienta.
3. Abre el panel de historial: tiene **5 entradas**, con el cálculo 5 arriba y el cálculo 1 abajo (captura 1). En este ejemplo solo se registraron los cinco cálculos exitosos; el cálculo con error no se agregó al historial.
4. Agrega la nota `Verificación de tarea` al cálculo 4 (en la captura 2 aparece como Entrada 2).
5. Abre el panel de estadísticas, al que se le informó de cada ejecución (6 en total: 5 exitosas y 1 con error).

**Resultado exacto**

La tabla de estadísticas muestra:

| Módulo | Especialidad | Exitosas | Con error | Total |
|---|---|---|---|---|
| Ley de Ohm | Sin especialidad | 3 | 1 | 4 |
| Divisor de tensión | Sin especialidad | 2 | 0 | 2 |

El resumen de uso por herramienta es: Ley de Ohm 3 y Divisor de tensión 2. El resumen por carrera sale vacío, porque el historial no guarda la carrera.

## 4. Errores frecuentes y consejos prácticos

| Problema | Causa | Qué hacer |
|---|---|---|
| No encuentro dónde abrir el historial, la comparación o las estadísticas. | Todavía no están integrados en la ventana principal: ningún menú ni botón los abre. | Es una limitación actual (sección 5). Revisa los menús **Archivo, Carrera, Herramientas** y **Ayuda**: ninguno tiene una entrada de historial. |
| Cerré ChuspaCalc y el historial desapareció. | El historial se guarda en la memoria, no en un archivo. | Anota a mano los resultados que quieras conservar antes de cerrar. |
| Quiero anotar una entrada y no encuentro cómo. | El panel actual no tiene botón ni menú para anotar (sección 5). La acción existe en el código y solo funciona con **una sola** entrada seleccionada. | Espera a que se integre el panel, o anota a mano lo que necesites. |
| Escribí una nota, pero no la veo en la lista. | La lista solo muestra herramienta y fecha. | Abre el diálogo de comparación: la nota aparece como el campo `nota`. |
| El historial ya no muestra mis primeros cálculos. | El historial conserva solo los últimos 20 cálculos. | Si necesitas un cálculo antiguo, anótalo antes de llegar al límite. |
| La columna **Especialidad** siempre dice "Sin especialidad". | El historial no guarda la carrera de cada cálculo. | Es esperable hoy. No es un error tuyo. |
| La comparación muestra "No hay datos disponibles". | Alguna de las dos entradas no era válida. Se muestra antes el mensaje "La entrada 1 del historial no es válida." (o la 2). | Cierra el diálogo y vuelve a elegir dos entradas del historial. |

## 5. Limitaciones actuales

Esta sección documenta lo que se comprobó en la rama `dev` al escribir el capítulo.

1. **No hay punto de acceso desde la interfaz.** Se ejecutó la aplicación con `python -m chuspacalc.app`. El menú **Archivo** solo tiene "Salir"; **Ayuda** solo tiene "Acerca de"; **Herramientas** solo lista las 21 herramientas; **Carrera** solo lista las cinco carreras. Ningún módulo de `src/chuspacalc/` crea ni abre `PanelHistorial`, `DialogoCompararHistorial` ni `PanelEstadisticasUso`: solo aparecen en sus propios archivos y en las pruebas.
2. **El historial no se alimenta solo.** Ningún módulo de la aplicación (ni `app.py`, ni la ventana principal, ni el CLI) usa la clase `Historial`. Los cálculos de este capítulo se registraron con un script de prueba externo.
3. **El historial no es persistente.** La documentación del panel de estadísticas habla de un "historial persistente", pero `core/historial.py` lo describe como historial en memoria de la sesión.
4. **`PanelHistorial` está incompleto.** No define `__init__`, ni crea la lista, ni los botones. Si se crea sin preparar, falla con este error:

   ```text
   AttributeError: 'PanelHistorial' object has no attribute 'historial'
   ```

   Para la captura 1 se le asignaron desde el script externo el historial (`historial`) y una lista (`lista_historial`). Por eso tampoco hay botones visibles para anotar, buscar ni limpiar.
5. **No existe búsqueda ni reutilización de entradas.** El historial solo ofrece agregar, anotar, listar, obtener el último cálculo y limpiar. No hay una función de búsqueda, ni forma de volver a cargar un cálculo en una herramienta.
6. **La comparación no resalta diferencias.** El diálogo no usa la función de comparación del núcleo (`core/comparar.py`): solo muestra las dos entradas.
7. **El CLI no ejecuta las herramientas.** El comando `python -m chuspacalc "Ley de Ohm"` responde: "La herramienta 'Ley de Ohm' aún está en construcción y no está disponible."
8. **Las capturas.** Se generaron con un script de prueba que abre cada componente por separado y guarda su imagen con `grab()`. El script no se incluye en el repositorio, para no modificar archivos fuera del alcance de este capítulo.

## 6. Navegación del manual

- [Índice del manual](../README.md)
- [Capítulo anterior: 04 — Modo interactivo (REPL)](../04-modo-interactivo-repl/README.md)
- [Capítulo siguiente: 06 — Exportación y vista previa](../06-exportacion-y-vista-previa/README.md)