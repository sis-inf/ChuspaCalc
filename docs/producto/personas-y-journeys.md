# User Personas y User Journeys de ChuspaCalc

> **Issue:** #2408 · **Alcance:** gestión de producto
>
> Las personas son **arquetipos ficticios** basados en el público objetivo del proyecto (estudiantes, docentes y profesionales).
> Los puntos de fricción y las oportunidades son **hipótesis de producto** a validar con usuarios reales.
> Las rutas de módulos se refieren a `src/chuspacalc/`.

## 1. Resumen del producto

ChuspaCalc es una aplicación de escritorio en Python con interfaz PySide6 que reúne herramientas de cálculo de ingeniería. También ofrece CLI y modo interactivo, historial de cálculos y exportación de resultados.

| Componente | Módulos principales |
|---|---|
| Arranque | `__main__.py`, `app.py` |
| Interfaz gráfica (GUI) | `ui/ventana_principal.py`, `ui/constructor_menu.py`, `ui/cargador_herramienta.py`, `ui/widget_herramienta.py`, `ui/mensajes.py` |
| CLI y modo interactivo | `cli.py`, `cli_interactivo.py` |
| Núcleo | `core/registry.py`, `core/dispatcher.py`, `core/herramienta.py`, `core/carrera.py` |
| Historial | `core/historial.py`, `ui/panel_historial.py`, `ui/dialogo_comparar_historial.py`, `ui/panel_estadisticas_uso.py` |
| Exportación | `io/exportador_json.py`, `io/exportador_latex.py`, `io/exportador_markdown.py`, `io/plantilla_exportacion.py`, `ui/dialogo_preview_exportacion.py` |
| Herramientas por carrera | `modulos/sistemas/`, `modulos/electrica/`, `modulos/matematicas/`, `modulos/civil/`, `modulos/geometria/`, entre otras |

---

## 2. User Personas

### Persona 1 — Camila, estudiante de ingeniería

| Campo | Detalle |
|---|---|
| **Perfil** | 20 años, 4.º semestre de Ingeniería en Sistemas. Laptop personal con Windows. |
| **Contexto técnico** | Python básico; instala programas con asistente, pero evita la terminal. |
| **Objetivos** | Verificar tareas de conversión de bases y complemento a 2; entender cómo se llega al resultado; revisar cálculos previos al estudiar. |
| **Frustraciones** | Calculadoras web con anuncios; herramientas que solo dan el resultado; usar varias apps para una tarea. |
| **Por qué ChuspaCalc** | Una sola ventana, sin conexión, con herramientas de su carrera. |
| **Cita representativa** | "Si solo me da el número, no aprendo nada para el examen." |

### Persona 2 — Dr. Ernesto, docente universitario

| Campo | Detalle |
|---|---|
| **Perfil** | 45 años, docente de Circuitos Eléctricos. Dicta clases con proyector. |
| **Contexto técnico** | Usuario avanzado de hojas de cálculo; poco Python; usa equipos del aula. |
| **Objetivos** | Ejemplificar Ley de Ohm y divisor de tensión en vivo; llevar resultados a guías y presentaciones; reproducir ejemplos entre clases. |
| **Frustraciones** | Software pesado; interfaces poco legibles en proyector; transcribir resultados a mano. |
| **Por qué ChuspaCalc** | Herramienta ligera con resultados exportables y reutilizables. |
| **Cita representativa** | "Necesito mostrar el cálculo en vivo y luego dejarlo en la guía sin reescribirlo." |

### Persona 3 — Andrés, ingeniero junior

| Campo | Detalle |
|---|---|
| **Perfil** | 25 años, ingeniero eléctrico con 1 año de experiencia en una consultora. |
| **Contexto técnico** | Cómodo con terminal, Git y Python; Linux/macOS. |
| **Objetivos** | Cálculos rápidos sin abrir la GUI; encadenar potencia trifásica y corrección del factor de potencia; llevar resultados a informes. |
| **Frustraciones** | Abrir una GUI para un cálculo de segundos; no poder repetir ni automatizar cálculos; formatos de salida poco reutilizables. |
| **Por qué ChuspaCalc** | Modo CLI/interactivo ágil con herramientas eléctricas. |
| **Cita representativa** | "Si puedo hacerlo desde la terminal y copiar el resultado, lo uso a diario." |

---

## 3. User Journeys

### Journey 1 — Camila resuelve un complemento a 2 en la GUI (PySide6)

**Escenario:** convertir `-45` a binario en complemento a 2 y verificar su tarea.
**Módulos:** `app.py`, `ui/ventana_principal.py`, `ui/constructor_menu.py`, `ui/cargador_herramienta.py`, `ui/widget_herramienta.py`, `modulos/sistemas/herramienta_complemento_a_2.py`, `modulos/sistemas/complemento_a_2.py`, `modulos/sistemas/herramienta_conversion_bases.py`, `core/historial.py`.

| Etapa | Acción del usuario | Punto de fricción | Oportunidad de mejora |
|---|---|---|---|
| 1. Instalación | Clona el repositorio, crea el entorno virtual e instala con `pip install -e ".[dev]"`. | Exige Git, terminal y Python 3.10+. | Distribuir un ejecutable (el repo incluye `build_app.py`) y una guía de instalación para Windows. |
| 2. Apertura | Ejecuta `python -m chuspacalc` y aparece la ventana principal. | Debe recordar el comando y activar el entorno cada vez. | Acceso directo o ejecutable de doble clic. |
| 3. Descubrimiento | Navega el menú por carrera hasta Sistemas → Complemento a 2. | Con muchas carreras y herramientas, el menú crece y cuesta encontrar una herramienta. | Búsqueda rápida y herramientas favoritas en `constructor_menu`. |
| 4. Ingreso de datos | Escribe `-45` y elige el número de bits. | No siempre es evidente qué entradas son válidas. | Validación en línea y mensajes claros (`ui/mensajes.py`) con ejemplos. |
| 5. Resultado | Lee el binario resultante y el procedimiento. | El nivel de detalle puede variar entre herramientas. | Estandarizar una sección "Procedimiento" en todas las herramientas. |
| 6. Verificación | Abre Conversión de bases para validar el resultado. | Debe volver a escribir el valor en la otra herramienta. | Compartir el último resultado entre herramientas relacionadas. |
| 7. Repaso | Consulta el historial para revisar cálculos anteriores. | Un historial largo es difícil de recorrer al estudiar. | Filtros por herramienta y fecha en `ui/panel_historial.py`. |

---

### Journey 2 — Andrés calcula desde la terminal (CLI / modo interactivo)

**Escenario:** calcular la potencia trifásica de una carga y luego la corrección del factor de potencia, sin abrir la GUI.
**Módulos:** `__main__.py`, `cli.py`, `cli_interactivo.py`, `core/registry.py`, `core/dispatcher.py`, `modulos/electrica/herramienta_potencia_trifasica.py`, `modulos/electrica/herramienta_correccion_fp.py`.

| Etapa | Acción del usuario | Punto de fricción | Oportunidad de mejora |
|---|---|---|---|
| 1. Inicio | Activa el entorno e inicia el modo interactivo (`cli_interactivo.py`). | Debe recordar el comando exacto. | Entry point corto en `pyproject.toml` y `--help` claro. |
| 2. Exploración | Lista las herramientas disponibles (`core/registry.py`). | Un listado plano de muchas herramientas es difícil de recorrer. | Listado agrupado por carrera con descripción de una línea. |
| 3. Cálculo | Invoca la potencia trifásica con tensión, corriente y factor de potencia. | Argumentos poco evidentes; errores de tipeo. | Ejemplos en la ayuda de cada herramienta y errores accionables. |
| 4. Encadenado | Usa el resultado en la corrección del factor de potencia. | Copia y pega el valor a mano. | Variable de resultado previo o uso del historial dentro del modo interactivo. |
| 5. Salida | Lleva el resultado a su informe o script. | Salida pensada para lectura humana, difícil de procesar. | Opción de salida estructurada (JSON) reutilizando `io/exportador_json.py`. |
| 6. Cierre | Sale del modo interactivo. | Puede perder el contexto del cálculo. | Historial persistente compartido con la GUI (`core/historial.py`). |

---

### Journey 3 — Dr. Ernesto exporta resultados para una guía de clase

**Escenario:** calcular un divisor de tensión y aplicar la Ley de Ohm en clase, y llevar los resultados a una guía para sus estudiantes.
**Módulos:** `ui/ventana_principal.py`, `modulos/electrica/herramienta_ley_ohm.py`, `modulos/electrica/herramienta_divisor_tension.py`, `core/historial.py`, `ui/panel_historial.py`, `ui/dialogo_preview_exportacion.py`, `io/plantilla_exportacion.py`, `io/exportador_markdown.py`, `io/exportador_latex.py`, `io/exportador_json.py`.

| Etapa | Acción del usuario | Punto de fricción | Oportunidad de mejora |
|---|---|---|---|
| 1. Preparación | Abre ChuspaCalc en el equipo del aula. | Dependencias de Python ausentes en equipos compartidos. | Ejecutable portable para docentes. |
| 2. Cálculo en vivo | Resuelve Ley de Ohm y divisor de tensión y lo proyecta. | Texto pequeño o de bajo contraste en proyector. | Tamaño de fuente ajustable y modo de alto contraste. |
| 3. Selección | Elige en el historial los cálculos que quiere llevar a la guía. | Puede no ser claro cómo seleccionar varios cálculos a la vez. | Selección múltiple y agrupación de cálculos por sesión. |
| 4. Vista previa | Abre la vista previa de exportación (`dialogo_preview_exportacion`). | Debe decidir formato sin saber cuál conviene a su documento. | Descripción breve de cada formato (Markdown, LaTeX, JSON) y recomendación según uso. |
| 5. Exportación | Exporta con la plantilla y el formato elegidos. | El resultado puede no encajar con su documento (Word, LMS, hoja de cálculo). | Plantillas personalizables y formatos adicionales (CSV, a partir de `io/csv_parser.py`). |
| 6. Distribución | Comparte la guía con los estudiantes. | Los estudiantes no saben cómo reproducir el cálculo. | Incluir en la exportación la herramienta y los datos de entrada para reproducirlo. |

---

## 4. Resumen de oportunidades

| Prioridad | Oportunidad | Journeys |
|---|---|---|
| Alta | Ejecutable/instalador y guía de instalación simplificada | 1, 3 |
| Alta | Orientación sobre formatos de exportación y plantillas personalizables | 3 |
| Media | Procedimiento paso a paso estandarizado en todas las herramientas | 1 |
| Media | Encadenar resultados y salida estructurada en CLI/modo interactivo | 2 |
| Media | Búsqueda y favoritos en el menú; filtros en el historial | 1, 3 |
| Baja | Modo de alto contraste y fuente ajustable | 3 |