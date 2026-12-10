# Backlog, priorización y KPIs de ChuspaCalc

> **Issue:** #2410 · **Alcance:** gestión de producto
>
> Este documento prioriza las mejoras de la siguiente versión, define historias de usuario verificables y propone indicadores de éxito.
> Los valores de RICE son **estimaciones del equipo** a validar con usuarios reales; no son mediciones.
> Las personas (Camila, Dr. Ernesto y Andrés) provienen de [`personas-y-journeys.md`](personas-y-journeys.md). El análisis de brechas proviene de [`benchmarking-competitivo.md`](benchmarking-competitivo.md).
> **Fecha de revisión:** 3 de diciembre de 2026.

## 1. Cómo se construyó el backlog

Las iniciativas salen de tres fuentes:

1. Las oportunidades de la tabla final de `personas-y-journeys.md`.
2. Las brechas y oportunidades de `benchmarking-competitivo.md`.
3. Los ítems del `docs/roadmap.md` que aún no tienen código en `src/chuspacalc/`.

Las funciones del roadmap que ya cuentan con archivos de implementación en `src/chuspacalc/modulos/` (por ejemplo terreno, transformadores o Karnaugh) no se incluyen como iniciativas futuras. Actualizar el estado del roadmap corresponde a otro issue.

Dato verificado para este documento: en `src/chuspacalc/ui/` no hay referencias a JSON, por lo que la exportación JSON desde la interfaz gráfica sigue pendiente aunque exista `io/exportador_json.py`.

## 2. Priorización RICE y MoSCoW

### 2.1 Escalas utilizadas

**RICE = (Alcance × Impacto × Confianza) ÷ Esfuerzo**

| Factor | Escala |
|---|---|
| **R**each (alcance) | 1 a 10: proporción estimada de usuarios objetivo que se beneficia en un trimestre (10 = casi todos) |
| **I**mpact (impacto) | 0.25 mínimo · 0.5 bajo · 1 medio · 2 alto · 3 masivo |
| **C**onfidence (confianza) | 0.3 a 1.0: qué tan sólida es la evidencia detrás de la estimación |
| **E**ffort (esfuerzo) | Persona-semanas estimadas |

**Regla MoSCoW** (aplicada de forma consistente sobre el puntaje RICE y el esfuerzo):

| Clase | Criterio |
|---|---|
| **Must** | RICE ≥ 3 y esfuerzo ≤ 4 persona-semanas |
| **Should** | RICE entre 1.5 y 3 |
| **Could** | RICE entre 0.3 y 1.5 |
| **Won't** (en esta versión) | RICE < 0.3 o descartado de forma expresa en la documentación. No significa "nunca" |

### 2.2 Matriz priorizada

| # | Iniciativa | Persona | R | I | C | E | RICE | MoSCoW |
|---|---|---|---|---|---|---|---|---|
| 1 | Conectar la exportación JSON al diálogo de exportación de la GUI | Dr. Ernesto, Andrés | 6 | 1 | 0.9 | 1 | **5.40** | Must |
| 2 | Guía de interoperabilidad: usar `--json` y la API local desde Excel, Octave o scripts | Andrés | 4 | 1 | 0.9 | 1 | **3.60** | Must |
| 3 | Ejecutable/instalador para Windows con guía de instalación simplificada | Camila, Dr. Ernesto | 9 | 2 | 0.7 | 4 | **3.15** | Must |
| 4 | Procedimiento paso a paso estandarizado en todas las herramientas | Camila | 8 | 2 | 0.7 | 6 | **1.87** | Should |
| 5 | Búsqueda rápida y favoritos en el menú de herramientas | Camila | 7 | 1 | 0.8 | 3 | **1.87** | Should |
| 6 | Modo de alto contraste y tamaño de fuente ajustable | Dr. Ernesto | 4 | 1 | 0.8 | 2 | **1.60** | Should |
| 7 | Filtros por herramienta y fecha en el historial | Camila | 5 | 0.5 | 0.8 | 2 | **1.00** | Could |
| 8 | Encadenar el resultado previo en el modo interactivo del CLI | Andrés | 3 | 1 | 0.6 | 3 | **0.60** | Could |
| 9 | Plantillas de exportación personalizables y formato CSV | Dr. Ernesto | 4 | 1 | 0.6 | 4 | **0.60** | Could |
| 10 | Análisis fasorial básico en el módulo Eléctrica (impedancias) | Andrés | 3 | 2 | 0.5 | 5 | **0.60** | Could |
| 11 | Opción de mayor precisión numérica en el módulo Matemáticas | Camila | 3 | 0.5 | 0.7 | 3 | **0.35** | Could |
| 12 | Herramienta de cálculo de materiales (módulo Civil, ítem del roadmap) | Andrés | 3 | 1 | 0.5 | 5 | **0.30** | Could |
| 13 | Cálculo simbólico completo | Camila | 6 | 2 | 0.3 | 16 | **0.23** | Won't |
| 14 | Integración con Google Sheets (ítem del roadmap) | Dr. Ernesto | 3 | 1 | 0.4 | 6 | **0.20** | Won't |
| 15 | Versión móvil o web | Camila | 5 | 2 | 0.3 | 20 | **0.15** | Won't |

### 2.3 Justificación de las decisiones principales

- **#1 y #2 encabezan la lista** porque cuestan una persona-semana cada una y cierran brechas ya documentadas: el módulo de exportación JSON existe pero no está expuesto en la GUI, y el CLI ya ofrece `--json` sin una guía de uso.
- **#3 es Must** a pesar de su esfuerzo moderado, porque instalar desde código fuente es la mayor barrera para Camila y para el Dr. Ernesto (journeys 1 y 3). El repositorio ya incluye `build_app.py` y `chuspacalc.spec`, lo que reduce el esfuerzo.
- **#4 queda como Should** y no Must porque su esfuerzo es alto (afecta a todos los módulos), aunque es la mayor ventaja competitiva frente a calculadoras que solo entregan el número.
- **#13 y #15 son Won't** porque compiten donde ChuspaCalc no tiene ventaja (WolframAlpha y MATLAB para cálculo simbólico) y `docs/limitaciones.md` descarta el soporte móvil a corto y mediano plazo.
- **#14 es Won't** porque la propia documentación del roadmap lo marca como funcionalidad propuesta sin implementación, y su confianza es baja.

## 3. Historias de usuario con criterios Gherkin

Cada historia referencia la iniciativa de la matriz y puede verificarse con una prueba manual o automatizada.

### HU-01 — Abrir ChuspaCalc sin usar la terminal (iniciativa #3)

**Como** Camila, estudiante, **quiero** abrir ChuspaCalc con doble clic **para** usarla sin instalar Python ni escribir comandos.

```gherkin
# language: es
Característica: Ejecución sin terminal en Windows

  Escenario: Abrir la aplicación desde el ejecutable
    Dado que Camila descargó el ejecutable de ChuspaCalc para Windows
    Y que no tiene Python instalado en su equipo
    Cuando hace doble clic sobre el ejecutable
    Entonces se muestra la ventana principal en menos de 10 segundos
    Y el menú de carreras está disponible

  Escenario: Usar la aplicación sin conexión
    Dado que el equipo no tiene conexión a Internet
    Cuando Camila abre una herramienta y calcula un resultado
    Entonces el resultado se muestra sin errores de red
```

### HU-02 — Exportar un resultado a JSON desde la GUI (iniciativa #1)

**Como** el Dr. Ernesto, docente, **quiero** elegir JSON en el diálogo de exportación **para** reutilizar los resultados en otras herramientas.

```gherkin
# language: es
Característica: Exportación JSON desde la interfaz gráfica

  Escenario: Exportar el resultado de la Ley de Ohm a JSON
    Dado que el Dr. Ernesto calculó la Ley de Ohm con V = 12 y R = 4
    Cuando abre la opción Exportar y elige el formato JSON
    Y confirma la ubicación del archivo
    Entonces se crea un archivo con extensión .json
    Y el archivo contiene el nombre de la herramienta, los parámetros de entrada y el resultado I = 3
    Y el archivo es un JSON válido

  Escenario: El formato JSON aparece junto a los demás formatos
    Dado que se abrió el diálogo de exportación
    Cuando el Dr. Ernesto despliega la lista de formatos
    Entonces ve las opciones LaTeX, Markdown y JSON
```

### HU-03 — Ver el procedimiento paso a paso (iniciativa #4)

**Como** Camila, **quiero** ver el procedimiento junto al resultado **para** entender cómo se llega a la respuesta y estudiar para el examen.

```gherkin
# language: es
Característica: Procedimiento paso a paso

  Escenario: Complemento a 2 con procedimiento
    Dado que Camila abrió la herramienta Complemento a 2
    Cuando ingresa el valor -45 con 8 bits y calcula
    Entonces el resultado mostrado es 11010011
    Y se muestra una sección "Procedimiento" con los pasos de conversión

  Escenario: Misma sección en todas las herramientas
    Dado que existen varias herramientas de distintas carreras
    Cuando Camila calcula un resultado en cualquiera de ellas
    Entonces la pantalla incluye una sección "Procedimiento" con el mismo formato
```

### HU-04 — Usar la salida JSON del CLI en un script (iniciativa #2)

**Como** Andrés, ingeniero junior, **quiero** una guía para consumir la salida `--json` **para** automatizar cálculos desde mis propios scripts.

```gherkin
# language: es
Característica: Interoperabilidad por línea de comandos

  Escenario: Obtener un resultado en formato JSON
    Dado que Andrés tiene ChuspaCalc instalada
    Cuando ejecuta una herramienta del CLI con el indicador --json
    Entonces la salida estándar es un JSON válido
    Y puede leerse con una herramienta externa sin transformaciones manuales

  Escenario: Encontrar la guía de interoperabilidad
    Dado que Andrés busca cómo usar los resultados desde otra herramienta
    Cuando abre el índice de documentación
    Entonces encuentra una guía con al menos un ejemplo ejecutable de uso de --json
```

### HU-05 — Encontrar una herramienta rápidamente (iniciativa #5)

**Como** Camila, **quiero** buscar herramientas por nombre y marcar favoritas **para** no recorrer el menú de carreras en cada uso.

```gherkin
# language: es
Característica: Búsqueda y favoritos en el menú

  Escenario: Buscar una herramienta por nombre
    Dado que la ventana principal está abierta
    Cuando Camila escribe "complemento" en el cuadro de búsqueda
    Entonces la lista muestra la herramienta Complemento a 2
    Y puede abrirla con un solo clic

  Escenario: Marcar una herramienta como favorita
    Dado que Camila marcó la herramienta Conversión de bases como favorita
    Cuando cierra y vuelve a abrir la aplicación
    Entonces Conversión de bases aparece en la sección de favoritos
```

### HU-06 — Proyectar la aplicación con buena legibilidad (iniciativa #6)

**Como** el Dr. Ernesto, **quiero** aumentar el tamaño de la fuente y activar alto contraste **para** que los estudiantes lean los resultados proyectados.

```gherkin
# language: es
Característica: Legibilidad en proyector

  Escenario: Aumentar el tamaño de la fuente
    Dado que la ventana principal está abierta
    Cuando el Dr. Ernesto selecciona un tamaño de fuente mayor en la configuración
    Entonces el texto de menús, formularios y resultados aumenta de tamaño
    Y ningún campo queda cortado ni superpuesto

  Escenario: Activar el modo de alto contraste
    Dado que el Dr. Ernesto abrió la configuración
    Cuando activa el modo de alto contraste
    Entonces los colores de texto y fondo cumplen una relación de contraste de al menos 7:1
    Y la preferencia se mantiene al reiniciar la aplicación
```

### HU-07 — Reutilizar el resultado anterior en el modo interactivo (iniciativa #8)

**Como** Andrés, **quiero** referirme al último resultado dentro del modo interactivo **para** encadenar cálculos sin copiar valores a mano.

```gherkin
# language: es
Característica: Encadenado de resultados en el CLI

  Escenario: Usar la potencia trifásica como entrada de la corrección del factor de potencia
    Dado que Andrés calculó una potencia trifásica en el modo interactivo
    Cuando invoca la corrección del factor de potencia usando el resultado anterior como entrada
    Entonces el cálculo se ejecuta con el valor de la potencia previa
    Y no necesita escribir ese valor manualmente

  Escenario: Intentar reutilizar un resultado inexistente
    Dado que Andrés abrió el modo interactivo y aún no calculó nada
    Cuando intenta usar el resultado anterior
    Entonces el sistema muestra un mensaje que explica que no hay un resultado previo
```

## 4. KPIs de adopción, calidad y satisfacción

### 4.1 Principios de medición sin telemetría invasiva

- **No se envía información de uso desde el equipo del usuario** a ningún servidor, ni se instalan identificadores.
- **Fuentes públicas y agregadas primero:** métricas del propio repositorio y del CI, que no identifican a personas.
- **Todo dato de usuario es voluntario (opt-in):** encuestas breves, anónimas y con aviso claro de qué se recoge y para qué.
- **Estadísticas locales:** cualquier conteo de uso que exista en la aplicación (por ejemplo el panel de estadísticas de uso descrito en `docs/estadisticas-uso.md`) permanece en el equipo del usuario. Antes de usarlo como fuente de KPI debe verificarse que no sale del equipo.
- **Las metas son de referencia** y se calibran después de la primera medición.

### 4.2 Adopción

| KPI | Definición | Fuente | Frecuencia | Meta inicial |
|---|---|---|---|---|
| Descargas del ejecutable | Descargas acumuladas de los instaladores en GitHub Releases | Contadores públicos de Releases | Por versión | Crecimiento de al menos 20 % entre versiones |
| Alcance del repositorio | Estrellas, forks y clones únicos | GitHub Insights | Mensual | Tendencia creciente trimestre a trimestre |
| Contribuidores activos | Personas con al menos un PR integrado en el trimestre | Historial de Git y PR | Trimestral | Al menos 5 |
| Crecimiento del catálogo | Herramientas nuevas integradas por versión | `CHANGELOG.md` | Por versión | Al menos 3 por versión |
| Adopción en el aula | Cursos o docentes que declaran usarla | Pregunta opcional en la encuesta | Semestral | Al menos 3 cursos |

### 4.3 Calidad

| KPI | Definición | Fuente | Frecuencia | Meta inicial |
|---|---|---|---|---|
| Tasa de éxito del CI | Porcentaje de ejecuciones del CI en verde sobre `dev` | GitHub Actions | Semanal | ≥ 90 % |
| Cobertura de pruebas | Porcentaje de líneas cubiertas | Informe de cobertura (`docs/cobertura-tests.md`) | Por versión | No bajar respecto a la versión anterior |
| Defectos por versión | Issues de tipo `bug` abiertos tras publicar una versión | Issues de GitHub | Por versión | Tendencia decreciente |
| Tiempo de resolución de bugs | Días entre la apertura y el cierre de un `bug` | Issues de GitHub | Mensual | Mediana ≤ 14 días |
| Coherencia CLI/GUI | Resultado del script `scripts/verificar-coherencia-cli-gui.py` | Ejecución en CI o manual | Por versión | Sin discrepancias |
| Cobertura de procedimiento paso a paso | Porcentaje de herramientas con sección "Procedimiento" | Revisión del catálogo | Por versión | 100 % al final de la versión objetivo |

### 4.4 Satisfacción

| KPI | Definición | Fuente | Frecuencia | Meta inicial |
|---|---|---|---|---|
| Satisfacción general | Valoración de 1 a 5 en la encuesta voluntaria | Formulario anónimo enlazado en el README | Semestral | Promedio ≥ 4 |
| Facilidad de uso percibida | Valoración de 1 a 5 sobre cuán fácil fue completar una tarea | Mismo formulario | Semestral | Promedio ≥ 4 |
| Probabilidad de recomendación | Pregunta de 0 a 10 | Mismo formulario | Semestral | Promedio ≥ 8 |
| Comentarios cualitativos | Temas recurrentes en texto libre e issues de sugerencia | Formulario e issues | Semestral | Cada tema recurrente se evalúa para el backlog |

### 4.5 Cómo se conecta con las iniciativas

| Iniciativa | KPI que debería mover |
|---|---|
| #3 Ejecutable para Windows | Descargas del ejecutable, adopción en el aula |
| #4 Paso a paso estandarizado | Cobertura de procedimiento paso a paso, satisfacción general |
| #1 y #2 Exportación JSON e interoperabilidad | Facilidad de uso percibida, coherencia CLI/GUI |
| #5 y #6 Búsqueda y legibilidad | Facilidad de uso percibida |
| Todas | Tasa de éxito del CI, defectos por versión |

## 5. Revisión y mantenimiento

- Los valores RICE se recalculan al inicio de cada versión con los KPIs medidos y los comentarios recibidos.
- Las iniciativas completadas se retiran de la matriz y se registran en `CHANGELOG.md`.
- Las historias Gherkin pasan a ser el criterio de aceptación del issue que implemente cada iniciativa.
