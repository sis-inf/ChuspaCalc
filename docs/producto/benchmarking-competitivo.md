# Benchmarking competitivo de ChuspaCalc

## Introducción

Este documento compara **ChuspaCalc** con alternativas que estudiantes y profesionales de ingeniería usan habitualmente para resolver cálculos. Su objetivo es identificar dónde ChuspaCalc ya aporta valor diferencial y qué brechas conviene priorizar en el roadmap.

Complementa a [`comparacion-herramientas.md`](../comparacion-herramientas.md), que compara ChuspaCalc únicamente con WolframAlpha y con calculadoras web. Este análisis amplía la comparación a siete alternativas y la ordena en una matriz de criterios objetivos.

- **Fecha de revisión:** 3 de diciembre de 2026.
- **Alcance:** herramientas de cálculo para ingeniería usadas en cursos de grado y en tareas profesionales básicas.

## Metodología

- Los datos de ChuspaCalc provienen del código y de la documentación del repositorio (`README.md`, `LICENSE`, `docs/limitaciones.md`, `docs/cli-referencia.md`, `docs/exportar-latex.md`, `docs/exportar-markdown.md`, `docs/api.md` y el módulo `src/chuspacalc/io/`).
- Los datos de las alternativas provienen de las páginas oficiales de cada producto y de información pública a la fecha de revisión.
- Los costos y las condiciones comerciales cambian con frecuencia. Antes de tomar una decisión basada en ellos, deben verificarse en la página oficial de cada proveedor.
- Las celdas con **"No nativa"** indican que la función no forma parte del producto base, aunque pueda lograrse con código, complementos o herramientas externas.

## Alternativas evaluadas

| Categoría | Alternativa |
|---|---|
| Calculadora científica de escritorio | SpeedCrunch |
| Hoja de cálculo | Microsoft Excel y LibreOffice Calc |
| Entorno numérico | MATLAB y GNU Octave |
| Motor de conocimiento en línea | WolframAlpha |
| Calculadoras web | Calculadoras de sitios como Calculator.net o Symbolab |

## Matriz comparativa

### Tabla 1. Licencia, costo, plataforma, uso offline e interfaz

| Herramienta | Licencia | Costo | Plataforma | Uso offline | GUI / CLI |
|---|---|---|---|---|---|
| **ChuspaCalc** | Código abierto (MIT) | Gratuito | Windows, Linux y macOS (escritorio). Sin soporte móvil | Sí, una vez instalada | GUI (PySide6) y CLI (subcomandos, modo interactivo, modo batch). API local HTTP |
| SpeedCrunch | Software libre (GPL) | Gratuito | Windows, Linux y macOS | Sí | Solo GUI, orientada al teclado |
| Microsoft Excel | Propietaria | De pago (suscripción Microsoft 365 o licencia de escritorio) | Windows, macOS, web y móvil | Sí en escritorio. La versión web requiere conexión | GUI. Automatización mediante scripts |
| LibreOffice Calc | Software libre (MPL 2.0) | Gratuito | Windows, Linux y macOS | Sí | GUI. Conversión por línea de comandos en modo sin interfaz |
| MATLAB | Propietaria | De pago (licencias estándar, académica y estudiantil). Existe MATLAB Online básico gratuito con 20 horas al mes | Windows, Linux y macOS. Versión en línea y móvil | Sí en escritorio. MATLAB Online requiere conexión | GUI (entorno de escritorio) y línea de comandos |
| GNU Octave | Software libre (GPLv3) | Gratuito | Windows, Linux, macOS y BSD | Sí | GUI y CLI (intérprete interactivo y scripts) |
| WolframAlpha | Propietaria | Uso básico gratuito. Los pasos detallados requieren el plan Pro (de pago) | Web y aplicaciones móviles | No, requiere conexión | GUI web con lenguaje natural. API de pago |
| Calculadoras web | Propietarias en general | Gratuitas, con publicidad o con funciones de pago | Navegador | No, requieren conexión | Solo GUI web |

### Tabla 2. Exportación, extensibilidad y capacidades de cálculo

| Herramienta | Exportación (LaTeX / JSON / otros) | Extensibilidad | Paso a paso | Cálculo simbólico |
|---|---|---|---|---|
| **ChuspaCalc** | LaTeX y Markdown desde la GUI. JSON como salida del CLI (`--json`) y de la API local | Alta: arquitectura modular, nuevos módulos sin tocar el núcleo, código auditable | Depende de cada herramienta | No, orientada a cálculo numérico |
| SpeedCrunch | Sin exportación estructurada documentada. Guarda y restaura sesiones | Baja: variables y funciones definidas por el usuario, sin API de complementos documentada | No | Limitado |
| Microsoft Excel | CSV, PDF y formatos propios. LaTeX: no nativa. JSON: importación con Power Query y exportación mediante scripts | Alta: macros (VBA), Office Scripts, complementos y funciones personalizadas | No | No |
| LibreOffice Calc | CSV, PDF y HTML. LaTeX y JSON: no nativas | Alta: macros (Basic, Python), extensiones y API UNO | No | No |
| MATLAB | Live Editor exporta a PDF, Word, HTML y LaTeX. JSON mediante `jsonencode` y `jsondecode` | Muy alta: lenguaje propio, toolboxes y apps | No de forma general | Sí, con Symbolic Math Toolbox (de pago) |
| GNU Octave | LaTeX: no nativa. JSON mediante funciones del lenguaje | Muy alta: lenguaje compatible con gran parte de MATLAB y paquetes | No | Limitado, mediante paquetes |
| WolframAlpha | Pro permite descargar datos y resultados (por ejemplo PDF). LaTeX: no nativa | Nula sobre su funcionamiento interno. Ofrece API de pago | Sí, en el plan Pro | Sí, amplio |
| Calculadoras web | Generalmente ninguna | Nula | Según el sitio. A menudo en plan de pago | Según el sitio |

## Análisis por alternativa

**SpeedCrunch** es la comparación más directa como calculadora de escritorio libre y gratuita. Es rápida y de alta precisión, pero es una calculadora de expresiones y no organiza herramientas por carrera ni exporta resultados estructurados.

**Excel y LibreOffice Calc** dominan el trabajo con tablas y datos. Son muy extensibles, pero cada cálculo de ingeniería debe construirse con fórmulas, el procedimiento no queda documentado y no ofrecen exportación LaTeX nativa.

**MATLAB y GNU Octave** son los entornos más potentes para cálculo numérico y simbólico. Exigen programar, tienen una curva de aprendizaje alta y, en el caso de MATLAB, un costo de licencia. Para un cálculo puntual como la ley de Ohm o una conversión de bases resultan desproporcionados.

**WolframAlpha** destaca por el cálculo simbólico, el lenguaje natural y los pasos detallados. Requiere conexión, enviar las consultas a servidores externos y un plan de pago para ver los procedimientos completos.

**Calculadoras web** resuelven un problema puntual sin instalar nada, pero están dispersas, cambian de interfaz entre sitios, dependen de la conexión y suelen incluir publicidad.

## Fortalezas diferenciales de ChuspaCalc

1. **Combinación única de licencia libre, gratuidad y uso offline.** Entre las alternativas, solo SpeedCrunch y GNU Octave también son libres y gratuitas, pero ninguna reúne herramientas de ingeniería organizadas por carrera.
2. **Herramientas dedicadas por carrera con una interfaz consistente.** El usuario no construye fórmulas ni escribe código, a diferencia de las hojas de cálculo y de MATLAB u Octave.
3. **Tres vías de uso sobre el mismo núcleo:** GUI, CLI (con modo interactivo y batch) y API local HTTP. Esto facilita la automatización y la integración con otros programas.
4. **Exportación orientada a informes académicos.** LaTeX y Markdown desde la GUI, y JSON desde el CLI y la API, algo que las calculadoras de escritorio y web no ofrecen.
5. **Privacidad y auditabilidad.** Los cálculos se ejecutan localmente y el código puede revisarse, a diferencia de WolframAlpha y de las calculadoras web.
6. **Extensibilidad pensada para estudiantes.** Existe una guía para agregar módulos (`docs/como-agregar-modulo.md`) y un contrato de resultado uniforme.

## Brechas frente a la competencia

| Brecha | Frente a quién | Evidencia en ChuspaCalc |
|---|---|---|
| Sin cálculo simbólico | WolframAlpha, MATLAB | Orientada a cálculo numérico |
| Precisión numérica estándar de punto flotante | SpeedCrunch (alta precisión), MATLAB | `docs/limitaciones.md`, módulo Matemáticas |
| Sin análisis fasorial ni números complejos | MATLAB, Octave | `docs/limitaciones.md`, módulo Eléctrica |
| Módulo Civil limitado a vigas simplemente apoyadas | MATLAB y software especializado | `docs/limitaciones.md`, módulo Civil |
| El procedimiento paso a paso depende de cada herramienta | WolframAlpha Pro | Sin estándar común |
| Exportación JSON no verificada en la GUI. Existe `exportador_json.py`, pero no se encontró referencia a él en el resto de `src/` | MATLAB, Excel | Búsqueda en `src/chuspacalc` |
| Sin soporte móvil ni web | WolframAlpha, calculadoras web, Excel | `docs/limitaciones.md` (sin plan a corto o mediano plazo) |
| Catálogo y comunidad reducidos | Todas las alternativas consolidadas | `docs/comparacion-herramientas.md` |
| Sin colaboración ni sincronización en la nube | Excel, MATLAB Online | `docs/limitaciones.md` |

## Oportunidades accionables

| # | Oportunidad | Esfuerzo estimado | Brecha que cierra |
|---|---|---|---|
| 1 | Verificar y conectar `exportador_json.py` al diálogo de exportación de la GUI, junto a LaTeX y Markdown | Bajo | Exportación JSON en GUI |
| 2 | Definir un formato común de "procedimiento paso a paso" dentro del contrato de resultado uniforme y adoptarlo módulo por módulo | Medio | Paso a paso |
| 3 | Publicar una guía de interoperabilidad: usar `--json` y la API local desde Excel, Octave o scripts propios | Bajo | Interoperabilidad con herramientas dominantes |
| 4 | Ampliar el módulo Eléctrica con números complejos e impedancias (análisis fasorial básico) | Medio | Análisis fasorial |
| 5 | Ofrecer una opción de mayor precisión numérica en el módulo Matemáticas | Medio | Precisión numérica |
| 6 | Ampliar el módulo Civil (por ejemplo, vigas continuas) | Alto | Cobertura estructural |
| 7 | Mantener visible en la documentación la guía de contribución y los issues `good first issue` para crecer el catálogo | Bajo | Catálogo y comunidad |

**No se recomienda priorizar ahora:** el soporte móvil o web y el cálculo simbólico completo. El primero está descartado a corto y mediano plazo en `docs/limitaciones.md`, y el segundo compite directamente con WolframAlpha y MATLAB, donde ChuspaCalc no tiene ventaja.

## Conclusión

ChuspaCalc no busca reemplazar a MATLAB, a WolframAlpha ni a las hojas de cálculo. Su ventaja está en ser una herramienta **libre, gratuita, offline y modular**, con herramientas de ingeniería ya preparadas, usable por GUI, CLI y API, y con exportación pensada para informes. Las prioridades de menor esfuerzo y mayor impacto son conectar la exportación JSON a la GUI, estandarizar el paso a paso y documentar la interoperabilidad con las herramientas que los usuarios ya tienen.

## Nota de vigencia

La información de las alternativas puede cambiar. Este documento debe revisarse en cada versión mayor de ChuspaCalc o al menos una vez al año.
