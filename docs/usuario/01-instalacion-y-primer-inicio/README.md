# Capítulo 01 — Instalación y primer inicio

## 1. Propósito y qué aprenderás

En este capítulo instalarás ChuspaCalc (la calculadora técnica para ingeniería, presentada en el proyecto también como «Escuadra») en tu computadora, comprobarás desde la terminal que funciona y abrirás su ventana principal por primera vez.

**Al terminar sabrás:**

- Instalar la aplicación en Windows, Linux o macOS.
- Verificar la instalación con los comandos `version` y `listar`.
- Abrir la ventana gráfica y reconocer sus partes principales.

**Requisitos previos:**

- Python 3.10 o superior.
- Windows (64 bits), Linux o macOS.
- Git y conexión a internet (para descargar el proyecto y sus dependencias: PySide6, argcomplete y pyyaml).

## 2. Explicación paso a paso

### 2.1 Comprobar que tienes Python 3.10 o superior

```bash
python --version
```

Debe mostrar `Python 3.10.x` o una versión posterior. En Linux y macOS, si `python` no existe, prueba con `python3` (y úsalo en los pasos siguientes). En Windows también puedes usar `py`.

### 2.2 Descargar el proyecto

```bash
git clone https://github.com/sis-inf/ChuspaCalc.git
cd ChuspaCalc
```

### 2.3 Crear y activar el entorno virtual

El entorno virtual es una carpeta (`.venv`) donde se instala la aplicación sin afectar al resto de tu computadora.

```bash
python -m venv .venv
```

Actívalo según tu sistema:

| Sistema | Comando |
|---|---|
| Linux / macOS | `source .venv/bin/activate` |
| Windows (CMD o PowerShell) | `.venv\Scripts\activate` |
| Windows con Git Bash | `source .venv/Scripts/activate` |

Sabrás que está activo porque verás `(.venv)` al inicio de la línea de la terminal.

### 2.4 Instalar la aplicación

```bash
pip install -e .
```

Esto instala ChuspaCalc y sus dependencias (PySide6, argcomplete y pyyaml). Puede tardar unos minutos la primera vez.

> **Nota:** el README del proyecto usa `pip install -e ".[dev]"`. Esa variante añade herramientas para quienes programan en el proyecto (pruebas, formateo, empaquetado). Si solo vas a usar la calculadora, no la necesitas.

### 2.5 Verificar desde la terminal

Con el entorno activo, ejecuta:

```bash
python -m chuspacalc version
```

El comando muestra la versión de ChuspaCalc y datos de tu entorno. Ejemplo real en un equipo con Windows 10:

```text
ChuspaCalc:      0.1.0
Python:        3.11.2
PySide6:       6.12.0
Plataforma:    Windows-10-10.0.19045-SP0
```

Tus valores de `Python`, `PySide6` y `Plataforma` serán distintos según tu equipo; lo importante es que aparezcan las cuatro líneas.

![Terminal mostrando la salida del comando version: versión de ChuspaCalc, de Python, de PySide6 y la plataforma](./captura-01-version.png)

**Qué ves en la captura:** la terminal con el comando `python -m chuspacalc version` y, debajo, cuatro líneas:

- `ChuspaCalc:` es la versión de la aplicación (`0.1.0`).
- `Python:` es la versión de Python con la que se ejecuta.
- `PySide6:` es la versión de la biblioteca que dibuja la ventana.
- `Plataforma:` es tu sistema operativo.

Si ves estas cuatro líneas, la instalación es correcta.

Ahora comprueba que las herramientas se encuentran:

```bash
python -m chuspacalc listar
```

Muestra las herramientas agrupadas por carrera. Cada carrera aparece con su nombre subrayado por una línea, y debajo cada herramienta con su descripción:

```text

Ingeniería Civil
────────────────
  Carga Crítica de Euler         Calcula la carga crítica de pandeo para columnas a compresión.
  Combinación de cargas          Calcula una combinación simplificada de cargas vivas y muertas.
  Diseño Vial                    Calcula pendiente y peralte de curva para diseño vial.

Ingeniería Eléctrica
────────────────────
  Conversión de unidades eléctricas Convierte entre unidades de potencia (W, kW, HP)y unidades de energía (Wh, kWh, J).
  Divisor de tensión             Calcula el voltaje de salida o las resistencias necesarias en un divisor de tensión.
  Ley de Ohm                     Calcula voltaje, corriente o resistencia a partir de las otras dos magnitudes.
  Potencia Trifásica             Calcula la potencia activa, reactiva y aparente en sistemas trifásicos.

Geometría
─────────
  Cálculo de áreas               Calcula el área de figuras geométricas básicas: triángulo, círculo, rectángulo y trapecio.
  Figuras Compuestas             Calcula el área y volumen total de una figura compuesta.
  Resolución de triángulos       Calcula triángulos usando ley de senos y cosenos.
  Transformaciones Geométricas   Permite rotar, trasladar y escalar puntos en el plano cartesiano.

Matemáticas
───────────
  Calculadora científica         Calculadora con operaciones aritméticas, trigonométricas, logarítmicas y constantes.
  Conversión de unidades         Convierte valores entre unidades de longitud, masa, tiempo y temperatura.
  Matemática financiera          Calcula valor futuro, valor presente e interés compuesto.
  Números complejos              Operaciones con números complejos: suma, resta, producto, división, módulo, conjugado y conversiones entre forma rectangular y polar.
  Sistemas de ecuaciones lineales Resuelve sistemas A·x = b para tamaños entre 2x2 y 5x5.

Ingeniería de Sistemas e Informática
────────────────────────────────────
  Complemento a 2                Convierte entre decimal con signo y representación en complemento a 2.
  Conversión de bases            Convierte un número entre decimal, binario, octal y hexadecimal.
  Mapas de Karnaugh              Genera mapas de Karnaugh y realiza simplificaciones básicas de expresiones booleanas.
  Tabla ASCII                    Convierte caracteres a código ASCII y lista rangos de la tabla estándar.
  Tablas de verdad               Genera la tabla de verdad de una expresión booleana con hasta 4 variables.
```

> En una terminal angosta, las descripciones largas se cortan y continúan en la línea siguiente; es solo un efecto visual de la terminal.

![Terminal mostrando el listado de herramientas agrupadas en cinco carreras](./captura-02-listar.png)

**Qué ves en la captura:** el resultado de `python -m chuspacalc listar`, organizado en cinco bloques. Cada bloque empieza con el nombre de una carrera (Ingeniería Civil, Ingeniería Eléctrica, Geometría, Matemáticas e Ingeniería de Sistemas e Informática) subrayado con una línea. Debajo, cada herramienta aparece en dos columnas: el nombre a la izquierda y una frase corta que explica qué calcula a la derecha.

También puedes ver solo una carrera con `--carrera`:

```bash
python -m chuspacalc listar --carrera CODIGO
```

Reemplaza `CODIGO` por uno de estos códigos:

| Código | Carrera |
|---|---|
| `civil` | Ingeniería Civil |
| `electrica` | Ingeniería Eléctrica |
| `geometria` | Geometría |
| `matematicas` | Matemáticas |
| `sistemas` | Ingeniería de Sistemas e Informática |

Por ejemplo, para ver solo las herramientas de Ingeniería Eléctrica:

```bash
python -m chuspacalc listar --carrera electrica
```

Si escribes un código que no existe, el programa no falla: te avisa y te muestra los códigos disponibles.

```text
No se encontraron herramientas para la carrera 'xyz'.
Carreras disponibles: civil, electrica, geometria, matematicas, sistemas
```

Para ver todas las opciones del programa usa:

```bash
python -m chuspacalc --help
```

Si ejecutas `python -m chuspacalc` sin nada más, tampoco se abre la ventana: se muestra esta misma ayuda, porque es la línea de comandos.

### 2.6 Abrir la ventana gráfica por primera vez

```bash
python -m chuspacalc.app
```

Se abre la ventana principal, con el título **ChuspaCalc** y un tamaño inicial de 1000 × 700 píxeles.

![Ventana principal de ChuspaCalc recién abierta, con la barra de menús y el área central vacía](./captura-03-ventana-principal.png)

**Qué ves en la captura:**

- **Barra de título:** dice «ChuspaCalc».
- **Barra de menús**, con cuatro menús:
  - **Archivo:** contiene **Salir**, que cierra la aplicación.
  - **Carrera:** tiene un submenú por cada carrera, con sus herramientas dentro.
  - **Herramientas:** muestra una lista con todas las herramientas, sin agrupar.
  - **Ayuda:** contiene **Acerca de**.
- **Área central:** al abrir la aplicación está vacía; aquí aparecerá la herramienta que elijas.
- **Barra de estado** (borde inferior): muestra el mensaje «Lista para usar».

Para cerrar la aplicación, usa **Archivo → Salir** o el botón de cerrar de la ventana.

## 3. Ejemplos completos de principio a fin

### Ejemplo 1 — Verificar una instalación nueva

**Datos de entrada:** un equipo con Python 3.10+ y el proyecto recién clonado.

1. Abre una terminal y entra a la carpeta: `cd ChuspaCalc`.
2. Crea el entorno: `python -m venv .venv`.
3. Actívalo (`source .venv/bin/activate` en Linux/macOS o `.venv\Scripts\activate` en Windows).
4. Instala: `pip install -e .`.
5. Ejecuta: `python -m chuspacalc version`.

**Resultado obtenido** (Windows 10, Python 3.11.2):

```text
ChuspaCalc:      0.1.0
Python:        3.11.2
PySide6:       6.12.0
Plataforma:    Windows-10-10.0.19045-SP0
```

### Ejemplo 2 — Encontrar la herramienta «Ley de Ohm»

**Datos de entrada:** quieres saber si ChuspaCalc puede calcular voltaje, corriente o resistencia.

1. Con el entorno activo, ejecuta: `python -m chuspacalc listar`.
2. Busca el bloque **Ingeniería Eléctrica**.
3. Localiza la línea de **Ley de Ohm**.

**Resultado obtenido:**

```text
  Ley de Ohm                     Calcula voltaje, corriente o resistencia a partir de las otras dos magnitudes.
```

La herramienta existe y se encuentra en la carrera Ingeniería Eléctrica, junto con Divisor de tensión, Potencia Trifásica y Conversión de unidades eléctricas.

### Ejemplo 3 — Calcular con la herramienta «Ley de Ohm»

**Datos de entrada:** voltaje de 12 V y resistencia de 4 Ω; la corriente se deja vacía para que el programa la calcule.

1. Con el entorno virtual activo, ejecuta: `python -m chuspacalc.app`.
2. Espera a que aparezca la ventana «ChuspaCalc». La barra inferior muestra «Lista para usar».
3. Abre el menú **Carrera**.
4. Elige **Ingeniería Eléctrica**; se despliegan sus herramientas.
5. Haz clic en **Ley de Ohm**. En el área central aparece el formulario.
6. Escribe `12` en **Voltaje (V)** y `4` en **Resistencia (Ω)**. Deja **Corriente (A)** vacío.
7. Pulsa el botón **Calcular**.
8. Para terminar, usa **Archivo → Salir**.

**Resultado obtenido:**

| Campo | Valor |
|---|---|
| Voltaje (V) | 12.0 |
| Corriente (A) | 3.0 |
| Resistencia (Ω) | 4.0 |
| Potencia (W) | 36.0 |

La corriente se calculó a partir del voltaje y la resistencia (12 ÷ 4 = 3 A), y la potencia resultó de 36 W (12 × 3).

![Ventana de la herramienta Ley de Ohm con voltaje 12.0, corriente 3.0, resistencia 4.0 y potencia 36.0](./captura-04-ley-de-ohm.png)

**Qué ves en la captura:**

- **Barra de menús** con Archivo, Carrera, Herramientas y Ayuda.
- **Texto de ayuda** arriba del formulario: «Ingresa dos valores y deja vacío el tercero para calcularlo.»
- **Tres campos de texto:** Voltaje (V), Corriente (A) y Resistencia (Ω), con los valores 12.0, 3.0 y 4.0.
- **Dos botones:** **Calcular** (a la izquierda) y **Limpiar** (a la derecha).
- **Campo Potencia (W)**, debajo de los botones, con el resultado 36.0.

## 4. Errores frecuentes y consejos prácticos

| Problema | Causa probable | Solución |
|---|---|---|
| `python` no se reconoce como comando | Python no está instalado o no está en el PATH | Reinstala Python marcando «Add Python to PATH», o usa `py` (Windows) / `python3` (Linux/macOS). |
| `Error: ChuspaCalc requiere Python 3.10 o superior.` | Tu versión de Python es anterior a 3.10 | Instala Python 3.10 o superior y vuelve a crear el entorno virtual. |
| `Error: PySide6 no está instalado.` | La instalación no terminó o el entorno virtual no está activo | Activa `.venv` y ejecuta `pip install -e .` (o `pip install PySide6`). |
| `No module named chuspacalc` | Entorno virtual sin activar o `pip install` sin ejecutar | Activa `.venv` (debes ver `(.venv)`) y repite `pip install -e .` desde la carpeta `ChuspaCalc`. |
| En Windows PowerShell, `.venv\Scripts\activate` es bloqueado | La política de ejecución de scripts impide activarlo | Ejecuta `Set-ExecutionPolicy -Scope Process RemoteSigned` (solo afecta a esa ventana de PowerShell) y vuelve a activar; o usa CMD en lugar de PowerShell. |
| `.venv\Scripts\activate` no hace nada en Git Bash | Git Bash usa la sintaxis de Linux | Usa `source .venv/Scripts/activate`. |
| Aparece una ventana «Error fatal: La aplicación no pudo iniciarse» | Ocurrió un error al arrancar la interfaz | Lee el mensaje del diálogo, comprueba que la instalación terminó sin errores y, si persiste, repórtalo en los Issues del proyecto. |
| `python -m chuspacalc` solo muestra ayuda y no abre la ventana | Ese comando es la línea de comandos, no la ventana | Usa `python -m chuspacalc.app` para abrir la ventana. |

**Consejos:**

- Antes de ejecutar cualquier comando, revisa que veas `(.venv)` en la terminal.
- Si cierras la terminal, tendrás que activar el entorno virtual otra vez, pero no hace falta reinstalar.

## 5. Navegación del manual

- Índice del manual: [../README.md](../README.md)
- Capítulo anterior: [Índice](../README.md)
- Capítulo siguiente: [02 — Interfaz gráfica principal](../02-interfaz-grafica-principal/README.md)
