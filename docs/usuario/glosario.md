# Glosario eléctrico

Este glosario reúne los términos eléctricos utilizados en el manual de usuario de **ChuspaCalc**, explicados en lenguaje claro para estudiantes y docentes. Cada entrada incluye su símbolo, unidad de medida y el capítulo del manual donde se emplea.

---

## Términos

### Caída de tensión ($\Delta V$)
- **Unidad:** voltios ($\text{V}$) y porcentaje ($\%$).
- **Definición:** Pérdida de voltaje que ocurre a lo largo de un conductor eléctrico debido a su resistencia interna cuando circula corriente por él. En instalaciones convencionales suele verificarse que no supere el $3\%$ respecto a la tensión de referencia.
- **Dónde aparece en el manual:** [Capítulo 10 — Módulo eléctrica: básica](10-modulo-electrica-basica/README.md) (sección *2.7 Caída de tensión en un conductor*).

### Corriente de fase ($I_f$)
- **Unidad:** amperios ($\text{A}$).
- **Definición:** Corriente eléctrica que atraviesa cada rama, bobinado o carga individual de un sistema trifásico. En una conexión en estrella ($Y$) coincide con la corriente de línea ($I_f = I_L$), mientras que en triángulo ($\Delta$) es menor ($I_f = I_L / \sqrt{3}$).
- **Dónde aparece en el manual:** [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Corriente de línea ($I_L$)
- **Unidad:** amperios ($\text{A}$).
- **Definición:** Corriente eléctrica que circula por cada uno de los conductores principales que alimentan una carga o red trifásica desde la fuente.
- **Dónde aparece en el manual:** [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Corriente eléctrica ($I$)
- **Unidad:** amperios ($\text{A}$).
- **Definición:** Cantidad de carga eléctrica que circula por un punto de un circuito en cada segundo.
- **Dónde aparece en el manual:** [Capítulo 01 — Instalación y primer inicio](01-instalacion-y-primer-inicio/README.md), [Capítulo 02 — Interfaz gráfica principal](02-interfaz-grafica-principal/README.md), [Capítulo 03 — Modo CLI y comandos](03-modo-cli-y-comandos/README.md) y [Capítulo 10 — Módulo eléctrica: básica](10-modulo-electrica-basica/README.md).

### Divisor de tensión
- **Unidad:** voltios ($\text{V}$) para la salida y ohmios ($\Omega$) para las resistencias.
- **Definición:** Circuito formado por dos resistencias conectadas en serie ($R_1$ y $R_2$) que permite obtener una tensión de salida ($V_{\text{out}}$) menor y proporcional a la tensión de entrada ($V_{\text{in}}$).
- **Dónde aparece en el manual:** [Capítulo 10 — Módulo eléctrica: básica](10-modulo-electrica-basica/README.md) (sección *2.5 Divisor de tensión*).

### Factor de potencia ($\text{FP}$ o $\cos \varphi$)
- **Unidad:** adimensional (valor entre $0$ y $1$).
- **Definición:** Relación entre la potencia activa ($P$) y la potencia aparente ($S$). Indica qué fracción de la potencia suministrada por la red se transforma efectivamente en trabajo útil; un valor cercano a $1$ significa mayor eficiencia eléctrica.
- **Dónde aparece en el manual:** [Capítulo 10 — Módulo eléctrica: básica](10-modulo-electrica-basica/README.md) (sección *2.7 Caída de tensión en un conductor*) y [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Impedancia ($Z$)
- **Unidad:** ohmios ($\Omega$).
- **Definición:** Oposición total que presenta un circuito al paso de la corriente alterna (AC), combinando la resistencia ($R$) y la reactancia ($X$).
- **Dónde aparece en el manual:** [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Potencia activa ($P$)
- **Unidad:** vatios ($\text{W}$) o kilovatios ($\text{kW}$).
- **Definición:** Potencia eléctrica que realmente se consume y se convierte en trabajo útil (movimiento, calor, iluminación) en un circuito.
- **Dónde aparece en el manual:** [Capítulo 01 — Instalación y primer inicio](01-instalacion-y-primer-inicio/README.md), [Capítulo 10 — Módulo eléctrica: básica](10-modulo-electrica-basica/README.md) y [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Potencia aparente ($S$)
- **Unidad:** voltiamperios ($\text{VA}$) o kilovoltiamperios ($\text{kVA}$).
- **Definición:** Potencia total suministrada por la fuente en un circuito de corriente alterna, resultante de combinar vectorialmente la potencia activa y la potencia reactiva ($S = \sqrt{P^2 + Q^2}$). Define la capacidad nominal que deben soportar transformadores, generadores y cables.
- **Dónde aparece en el manual:** [Capítulo 01 — Instalación y primer inicio](01-instalacion-y-primer-inicio/README.md) y [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Potencia reactiva ($Q$)
- **Unidad:** voltiamperios reactivos ($\text{VAr}$) o kilovoltiamperios reactivos ($\text{kVAr}$).
- **Definición:** Potencia intercambiada continuamente entre la fuente y los elementos inductivos o capacitivos (motores, bobinas, condensadores) para crear campos magnéticos o eléctricos, sin transformarse en trabajo útil.
- **Dónde aparece en el manual:** [Capítulo 01 — Instalación y primer inicio](01-instalacion-y-primer-inicio/README.md) y [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Resistencia eléctrica ($R$)
- **Unidad:** ohmios ($\Omega$).
- **Definición:** Oposición que ofrece un material o componente al paso de la corriente eléctrica continua o alterna.
- **Dónde aparece en el manual:** [Capítulo 01 — Instalación y primer inicio](01-instalacion-y-primer-inicio/README.md), [Capítulo 03 — Modo CLI y comandos](03-modo-cli-y-comandos/README.md) y [Capítulo 10 — Módulo eléctrica: básica](10-modulo-electrica-basica/README.md).

### Tensión de fase ($V_f$)
- **Unidad:** voltios ($\text{V}$).
- **Definición:** Diferencia de potencial medida entre cualquiera de las fases y el punto neutro en un sistema trifásico (o sobre cada rama de carga). En una conexión en estrella equilibrada cumple $V_f = V_L / \sqrt{3}$.
- **Dónde aparece en el manual:** [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Tensión de línea ($V_L$)
- **Unidad:** voltios ($\text{V}$).
- **Definición:** Diferencia de potencial medida directamente entre dos conductores de fase distintos de una red o alimentación trifásica.
- **Dónde aparece en el manual:** [Capítulo 11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md).

### Voltaje o tensión eléctrica ($V$)
- **Unidad:** voltios ($\text{V}$).
- **Definición:** Diferencia de potencial eléctrico entre dos puntos de un circuito que impulsa el movimiento de la corriente eléctrica.
- **Dónde aparece en el manual:** [Capítulo 01 — Instalación y primer inicio](01-instalacion-y-primer-inicio/README.md), [Capítulo 02 — Interfaz gráfica principal](02-interfaz-grafica-principal/README.md), [Capítulo 03 — Modo CLI y comandos](03-modo-cli-y-comandos/README.md) y [Capítulo 10 — Módulo eléctrica: básica](10-modulo-electrica-basica/README.md).

---

## Navegación del manual

- Índice principal del manual: [README.md](README.md)
- Módulo eléctrica básica: [10 — Módulo eléctrica: básica](10-modulo-electrica-basica/README.md)
- Módulo eléctrica potencia AC: [11 — Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md)
