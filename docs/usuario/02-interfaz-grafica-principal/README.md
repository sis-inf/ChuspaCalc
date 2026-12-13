# Capítulo 02 — Recorrido por la interfaz gráfica
 
## 1. Propósito y qué aprenderás
 
En este capítulo recorrerás la ventana principal de ChuspaCalc: dónde está cada menú, cómo elegir una herramienta, cómo ingresar datos y cómo leer el resultado.
 
**Al terminar sabrás:**
 
- Reconocer las partes de la ventana principal.
- Encontrar una herramienta por carrera o en la lista general.
- Ingresar valores, calcular y leer el resultado.
- Cambiar el tamaño del texto de la aplicación.
- Abrir y entender el diálogo «Acerca de».
 
**Requisitos previos:**
 
- Haber completado el [Capítulo 01](../01-instalacion-y-primer-inicio/README.md) (ChuspaCalc instalado y entorno virtual activo).
 
## 2. Explicación paso a paso
 
### 2.1 Abrir la aplicación
 
Con el entorno virtual activo, ejecuta:
 
```bash
python -m chuspacalc.app
```
 
### 2.2 Anatomía de la ventana principal
 
La ventana se llama **ChuspaCalc** y se abre con un tamaño de 1000 × 700 píxeles.
 
![Ventana principal de ChuspaCalc recién abierta, con la barra de menús arriba, el área central vacía y la barra de estado abajo](./captura-01-ventana-principal.png)
 
**Qué ves en la captura:**
 
- **Barra de título:** muestra el ícono y el nombre «ChuspaCalc», y a la derecha los botones de minimizar, maximizar y cerrar del sistema.
- **Barra de menús:** cuatro menús, de izquierda a derecha: **Archivo**, **Carrera**, **Herramientas** y **Ayuda**.
- **Área central:** de color gris claro y vacía. Es lo normal al abrir la aplicación: aquí aparece la herramienta que elijas.
- **Barra de estado** (borde inferior izquierdo): muestra el mensaje «Lista para usar».
 
### 2.3 El menú organizado por carreras
 
Abre el menú **Carrera**. Cada carrera es un submenú que contiene sus herramientas.
 
![Menú Carrera desplegado, con el submenú de Ingeniería Eléctrica abierto y sus herramientas](./captura-02-menu-carreras.png)
 
**Qué ves en la captura:**
 
- El menú **Carrera** desplegado con cinco carreras, en este orden: **Ingeniería Civil**, **Ingeniería Eléctrica**, **Geometría**, **Matemáticas** e **Ingeniería de Sistemas e Informática**.
- Cada carrera tiene una flecha (▸) a su derecha: indica que abre un submenú.
- Detrás de los menús se alcanza a ver el formulario de una herramienta ya abierta (en este caso Ley de Ohm). Si abres el menú recién iniciada la aplicación, el área de atrás estará vacía.
- El submenú de **Ingeniería Eléctrica** está abierto a la derecha, con cuatro herramientas: **Conversión de unidades eléctricas** (resaltada porque el cursor está encima), **Divisor de tensión**, **Ley de Ohm** y **Potencia Trifásica**.
 
Las carreras disponibles son:
 
| Carrera | Herramientas |
|---|---|
| Ingeniería Civil | Carga Crítica de Euler, Combinación de cargas, Diseño Vial |
| Ingeniería Eléctrica | Conversión de unidades eléctricas, Divisor de tensión, Ley de Ohm, Potencia Trifásica |
| Geometría | Cálculo de áreas, Figuras Compuestas, Resolución de triángulos, Transformaciones Geométricas |
| Matemáticas | Calculadora científica, Conversión de unidades, Matemática financiera, Números complejos, Sistemas de ecuaciones lineales |
| Ingeniería de Sistemas e Informática | Complemento a 2, Conversión de bases, Mapas de Karnaugh, Tabla ASCII, Tablas de verdad |
 
El menú **Herramientas** contiene las mismas herramientas en una sola lista, sin agrupar por carrera. Úsalo si ya sabes el nombre de la herramienta.
 
### 2.4 Elegir y cambiar de herramienta
 
1. Abre **Carrera → (una carrera) → (una herramienta)**, o bien **Herramientas → (una herramienta)**.
2. La herramienta aparece en el área central y la barra de estado cambia a «Herramienta activa: » seguido del nombre de la herramienta. Por ejemplo, al elegir Ley de Ohm, la barra de estado muestra «Herramienta activa: HerramientaLeyOhm» (es el nombre interno de la herramienta, no el texto del menú).
3. Para cambiar de herramienta, elige otra en cualquiera de los dos menús. La nueva herramienta reemplaza a la anterior, y **los datos que habías escrito en la anterior se pierden**.
 
### 2.5 Ingresar parámetros y unidades
 
![Formulario de la herramienta Ley de Ohm con los campos de voltaje, corriente y resistencia, los botones Calcular y Limpiar y el campo de potencia con el resultado calculado](./captura-03-formulario-resultado.png)
 
**Qué ves en la captura:**
 
- Arriba, un texto de ayuda: «Ingresa dos valores y deja vacío el tercero para calcularlo.»
- Tres campos con su unidad entre paréntesis: **Voltaje (V)** con `12.0`, **Corriente (A)** con `3.0` y **Resistencia (Ω)** con `4.0`.
- Dos botones que ocupan todo el ancho, uno al lado del otro: **Calcular** y **Limpiar**.
- Debajo de los botones, el campo **Potencia (W)** con el resultado: `36.0`. Mientras no hay resultado, este campo muestra «—».
- En la barra de estado, abajo a la izquierda: «Herramienta activa: HerramientaLeyOhm».
 
Cada campo indica su unidad entre paréntesis en su etiqueta: **Voltaje (V)**, **Corriente (A)**, **Resistencia (Ω)**. En Ley de Ohm se escriben dos valores y se deja vacío el tercero.
 
Los decimales se escriben con **punto** (por ejemplo, `2.5`), no con coma.
 
El botón **Limpiar** vacía todos los campos de la herramienta, incluido el resultado, para que puedas empezar un cálculo nuevo.
 
### 2.6 Leer el resultado
 
Al pulsar **Calcular**, el valor que faltaba se escribe en su campo y se calcula la potencia. En el ejemplo de la captura, con 12 V y 4 Ω, aparecen **Corriente (A) = 3.0** y **Potencia (W) = 36.0**. En Ley de Ohm, la **Potencia (W)** se muestra debajo de los botones.
 
Para llevar el resultado a otro programa, haz clic en el campo del resultado (por ejemplo, **Potencia (W)**), selecciona el valor y cópialo con `Ctrl+C`. Luego pégalo con `Ctrl+V` donde lo necesites.
 
### 2.7 Ajustar el tamaño del texto
 
ChuspaCalc puede mostrar todo el texto más grande. Se configura en un archivo de texto, con uno de estos valores:
 
| Valor | Efecto |
|---|---|
| `1.0` | Tamaño normal (valor por defecto) |
| `1.25` | Texto 25 % más grande |
| `1.5` | Texto 50 % más grande |
 
Pasos:
 
1. **Cierra** ChuspaCalc.
2. Abre (o crea) el archivo `config.yaml` dentro de la carpeta `.config/chuspacalc` de tu carpeta personal:
   - Windows: `C:\Users\TU-USUARIO\.config\chuspacalc\config.yaml`
   - Linux / macOS: `~/.config/chuspacalc/config.yaml`
3. Escribe esta línea y guarda el archivo:
 
```yaml
font_scale: 1.25
```
 
   Si el archivo ya tiene otras líneas, conserva esas líneas y agrega o cambia solo `font_scale`.
4. Abre ChuspaCalc de nuevo. El cambio se aplica al iniciar.
 
Para volver al tamaño normal, escribe `font_scale: 1.0` o borra el archivo. Si el valor no es 1.0, 1.25 o 1.5, o el archivo está mal escrito, ChuspaCalc usa el tamaño normal.
 
### 2.8 El diálogo «Acerca de»
 
Abre el menú **Ayuda** y elige **Acerca de**.
 
![Diálogo Acerca de ChuspaCalc con la versión, las especialidades, la licencia, los créditos y el enlace a la documentación](./captura-04-acerca-de.png)
 
**Qué ves en la captura:** un diálogo titulado «Acerca de ChuspaCalc», con un ícono de información (una «i» blanca sobre un círculo azul) y estos datos:
 
- **ChuspaCalc** y su versión (`0.1.0`).
- Una descripción: suite de herramientas de cálculo para distintas carreras de ingeniería.
- **Especialidades soportadas:** una lista con las cinco carreras, en este orden: Ingeniería de Sistemas e Informática, Matemáticas, Ingeniería Eléctrica, Ingeniería Civil y Geometría. (Es un orden distinto al del menú **Carrera**.)
- **Licencia:** MIT.
- **Créditos:** Carrera de Ingeniería de Sistemas e Informática, Facultad Nacional de Ingeniería, Universidad Técnica de Oruro.
- Un enlace **Documentación técnica**, que se abre en tu navegador.
- Un botón **Cerrar** (abajo a la derecha).
 
El diálogo bloquea la ventana principal hasta que lo cierres, con el botón **Cerrar** o con la tecla `Esc`.
 
### 2.9 Atajos básicos
 
- **Archivo → Salir:** cierra la aplicación.
- `Esc`: cierra el diálogo «Acerca de».
 
## 3. Ejemplos completos de principio a fin
 
### Ejemplo 1 — Calcular con la herramienta «Ley de Ohm»
 
**Datos de entrada:** voltaje de 12 V y resistencia de 4 Ω; la corriente se deja vacía.
 
1. Ejecuta `python -m chuspacalc.app`.
2. Abre **Carrera → Ingeniería Eléctrica → Ley de Ohm**.
3. Escribe `12` en **Voltaje (V)** y `4` en **Resistencia (Ω)**. Deja **Corriente (A)** vacío.
4. Pulsa **Calcular**.
 
**Resultado obtenido:** **Corriente (A) = 3.0** y **Potencia (W) = 36.0**, como se ve en la captura de la sección 2.5.
 
### Ejemplo 2 — Consultar «Acerca de»
 
**Datos de entrada:** ninguno.
 
1. Con la aplicación abierta, abre **Ayuda → Acerca de**.
2. Lee la versión (`0.1.0`), la lista de especialidades, la licencia (MIT) y los créditos.
3. Cierra el diálogo con **Cerrar**.
 
**Resultado obtenido:** el diálogo «Acerca de ChuspaCalc» muestra la versión `0.1.0`, la licencia MIT y los créditos de la Carrera de Ingeniería de Sistemas e Informática de la Facultad Nacional de Ingeniería (UTO). Al cerrarlo, vuelves a la ventana principal.
 
### Ejemplo 3 — Agrandar el texto un 25 %
 
**Datos de entrada:** `font_scale: 1.25`.
 
1. Cierra ChuspaCalc.
2. Crea o edita `config.yaml` en `.config/chuspacalc` (ruta de la sección 2.7).
3. Escribe `font_scale: 1.25` y guarda.
4. Ejecuta `python -m chuspacalc.app`.
 
**Resultado obtenido:** los menús, las etiquetas, los campos y la barra de estado se ven un 25 % más grandes que antes. Para volver al tamaño normal, cambia el valor a `1.0`.
 
## 4. Errores frecuentes y consejos prácticos
 
| Problema | Causa probable | Solución |
|---|---|---|
| La ventana abre y el área central está vacía | Es lo normal al iniciar: aún no elegiste ninguna herramienta | Elige una herramienta en **Carrera** o en **Herramientas**. |
| No encuentro una herramienta | Está dentro del submenú de otra carrera | Búscala en **Herramientas**, que lista todas juntas. |
| El menú **Herramientas** solo muestra «Sin herramientas disponibles» (deshabilitado) | La aplicación no encontró herramientas | Cierra, revisa que la instalación terminó sin errores (Capítulo 01) y vuelve a abrir. |
| Aparece «Error fatal: La aplicación no pudo iniciarse» | Falló el arranque | Lee el mensaje, revisa la instalación y reporta el error en los Issues del proyecto. |
| Aparece el diálogo «Error al cargar herramienta» y el centro muestra «No se pudo cargar la herramienta: …» | Esa herramienta falló al abrirse | Cierra el diálogo, elige otra herramienta y reporta el mensaje en los Issues del proyecto. |
| El texto se ve muy pequeño | Escala de fuente en 1.0 | Configura `font_scale: 1.25` o `1.5` (sección 2.7). |
| Cambié `font_scale` y no pasa nada | La aplicación seguía abierta, o el valor no es válido | Cierra y vuelve a abrir. Usa solo `1.0`, `1.25` o `1.5` y revisa que el archivo esté bien escrito. |
| El enlace «Documentación técnica» no se abre | El sistema no pudo abrir el navegador | Aparece el aviso «No se pudo abrir el enlace»; copia la dirección y ábrela a mano. |
| Aparece el mensaje «Error: «abc» no es número válido» (con el texto que escribiste) | Escribiste letras u otro texto en un campo numérico, o usaste coma como decimal | Escribe solo números y usa punto para los decimales (`2.5`, no `2,5`). Pulsa **Limpiar** y vuelve a intentar. |
 
**Consejos:**
 
- Si cambias de herramienta, los datos de la anterior se pierden: copia el resultado con `Ctrl+C` o anótalo antes de cambiar.
- Para saber qué hace una herramienta antes de abrirla, consulta `python -m chuspacalc listar` (Capítulo 01).
 
## 5. Navegación del manual
 
- Índice del manual: [../README.md](../README.md)
- Capítulo anterior: [01 — Instalación y primer inicio](../01-instalacion-y-primer-inicio/README.md)
- Capítulo siguiente: [03 — Modo CLI y comandos](../03-modo-cli-y-comandos/README.md)