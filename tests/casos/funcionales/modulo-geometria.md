# Plan de pruebas manuales — Módulo de geometría

> **Issue:** #2344 · **Rama probada:** `dev` (los resultados de la capa de cálculo se verificaron ejecutando las funciones contra `dev` en el commit `8701a39`; los resultados de la GUI se derivaron de la lectura del código de las herramientas) · **Tipo:** plan de pruebas manuales

## 1. Objetivo y alcance

**Objetivo.** Verificar manualmente que el módulo de geometría calcula áreas, perímetros, volúmenes, figuras compuestas, triángulos, transformaciones 2D, sectores circulares, centroides y conversiones de coordenadas con resultados correctos, y que rechaza los datos inválidos con un mensaje claro y sin cerrar la aplicación.

**Funcionalidades cubiertas** (carpeta `src/chuspacalc/modulos/geometria/`):

| Archivo | Qué cubre | Canal de prueba |
|---|---|---|
| `calculo_area.py` y `herramienta_calculo_area.py` | Área de triángulo, círculo, rectángulo y trapecio | GUI "Cálculo de áreas" y capa de cálculo |
| `perimetro.py` | Perímetro de círculo, cuadrado, rectángulo, triángulo, hexágono, polígono regular y trapecio | Capa de cálculo |
| `volumen.py` | Volumen de cubo, esfera, cilindro, cono y paralelepípedo | Capa de cálculo |
| `figuras_compuestas.py` y `herramienta_figuras_compuestas.py` | Área y volumen de figuras compuestas con operaciones sumar y restar | GUI "Figuras Compuestas" y capa de cálculo |
| `resolucion_triangulos.py` y `herramienta_resolucion_triangulos.py` | Ley de cosenos (tres lados) y ley de senos (un lado y dos ángulos) | GUI "Resolución de triángulos" |
| `transformaciones.py` y `herramienta_transformaciones.py` | Rotación, traslación y escalado (GUI); reflexión (solo capa de cálculo) | GUI "Transformaciones Geométricas" y capa de cálculo |
| `sector_circular.py` | Área de un sector circular | Capa de cálculo |
| `centroide_triangulo.py` | Centroide de un triángulo | Capa de cálculo |
| `coordenadas.py` | Conversión cartesiana, polar, cilíndrica y esférica | Capa de cálculo |

**Comandos de la CLI cubiertos:** `python -m chuspacalc listar --carrera geometria`.

### Fuera del alcance

- Los módulos `area_rombo.py`, `diagonal_rectangulo.py` y `distancia_origen.py`.
- Las conversiones cilíndrica y esférica de `coordenadas.py` (solo se prueban cartesiana a polar y polar a cartesiana).
- Ejecución de herramientas desde la CLI (la CLI no ejecuta herramientas; ver issue #2480) y el modo interactivo.
- Pruebas automatizadas, de rendimiento o de estrés.
- Modificar código de producción.
- Exactitud numérica más allá de los valores indicados en cada caso.

### Línea base analizada

Al planificar se ejecutaron las funciones de la capa de cálculo contra `dev` (commit `8701a39`) y se leyó el código de las herramientas gráficas, **sin abrir la GUI**. Cada caso indica el **resultado esperado**. Cuando `dev` ya difería, el caso lo anota como `Línea base`; el ejecutor debe registrar `Falla` y abrir un bug si lo confirma.

## 2. Entorno y precondiciones

| Elemento | Requisito |
|---|---|
| Sistema operativo | Windows 10/11 o Linux |
| Python | 3.10 o superior |
| Interfaz gráfica | PySide6 instalado |
| Repositorio / rama | ChuspaCalc, rama `dev` |

Preparación:

1. Obtener el repositorio y cambiar a la rama `dev`.
2. Crear y activar un entorno virtual.
3. Instalar las dependencias (`pip install -r requirements.txt -r requirements-dev.txt`) y el paquete (`pip install -e .`).
4. Iniciar la GUI:

```bash
python -m chuspacalc.app
```

5. Usar la CLI:

```bash
python -m chuspacalc
```

6. Para los casos de la capa de cálculo, ejecutar desde la raíz del repositorio con el entorno activo, por ejemplo:

```bash
python -c "from chuspacalc.modulos.geometria.calculo_area import area_rectangulo; print(area_rectangulo(10, 5))"
```

**Convenciones.**

- En la GUI, abrir cada herramienta desde la carrera **Geometría**.
- En los casos de la capa de cálculo con error, el comando termina con un *traceback*; la última línea indica el tipo de excepción y el mensaje (por ejemplo `chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: ...`).
- Registrar el resultado exacto observado (texto del mensaje o valor), no solo "pasa" o "falla".

## 3. Casos de prueba

### CALC-GEO-01

- **Tipo:** Válido
- **Escenario:** Área de un rectángulo en la GUI.
- **Datos de entrada concretos:** Figura `Rectángulo`, `Base = 10`, `Altura = 5`.
- **Pasos de ejecución:**
  1. Abrir la herramienta **Cálculo de áreas**.
  2. En "Figura:" seleccionar `Rectángulo`.
  3. Escribir `10` en Base y `5` en Altura.
  4. Pulsar **Calcular área**.
- **Resultado esperado verificable:** el campo "Resultado:" muestra `50.000000` (unidad m²) y no aparece mensaje de error.

### CALC-GEO-02

- **Tipo:** Válido
- **Escenario:** Área de un círculo en la GUI (la herramienta usa π ≈ 3.1416).
- **Datos de entrada concretos:** Figura `Círculo`, `Radio = 2`.
- **Pasos de ejecución:**
  1. En **Cálculo de áreas** seleccionar `Círculo`.
  2. Escribir `2` en Radio.
  3. Pulsar **Calcular área**.
- **Resultado esperado verificable:** el campo "Resultado:" muestra `12.566400`. Anotar que el valor exacto con π completo sería `12.566371` y que la herramienta usa 3.1416.

### CALC-GEO-03

- **Tipo:** Válido
- **Escenario:** Área de triángulo y de trapecio en la GUI.
- **Datos de entrada concretos:** (a) `Triángulo`, `Base = 6`, `Altura = 4`; (b) `Trapecio`, `Base mayor = 8`, `Base menor = 4`, `Altura = 5`.
- **Pasos de ejecución:**
  1. En **Cálculo de áreas** seleccionar `Triángulo`, escribir los datos (a) y pulsar **Calcular área**.
  2. Seleccionar `Trapecio`, escribir los datos (b) y pulsar **Calcular área**.
- **Resultado esperado verificable:** (a) `12.000000`; (b) `30.000000`. Sin mensaje de error.

### CALC-GEO-04

- **Tipo:** Inválido
- **Escenario:** Dimensiones cero o negativas en la GUI de áreas.
- **Datos de entrada concretos:** (a) `Círculo`, `Radio = 0`; (b) `Rectángulo`, `Base = -3`, `Altura = 5`.
- **Pasos de ejecución:**
  1. En **Cálculo de áreas** seleccionar `Círculo`, escribir `0` en Radio y pulsar **Calcular área**.
  2. Seleccionar `Rectángulo`, escribir `-3` y `5` y pulsar **Calcular área**.
- **Resultado esperado verificable:** (a) mensaje `El radio debe ser mayor que cero`; (b) mensaje `La base y la altura deben ser mayores que cero`. El campo "Resultado:" queda vacío y la aplicación sigue abierta.

### CALC-GEO-05

- **Tipo:** Inválido
- **Escenario:** Campo vacío y texto no numérico en la GUI de áreas.
- **Datos de entrada concretos:** (a) `Rectángulo`, `Base` vacío, `Altura = 5`; (b) `Rectángulo`, `Base = abc`, `Altura = 5`.
- **Pasos de ejecución:**
  1. En **Cálculo de áreas** seleccionar `Rectángulo`, dejar Base vacío, escribir `5` en Altura y pulsar **Calcular área**.
  2. Escribir `abc` en Base y pulsar **Calcular área**.
- **Resultado esperado verificable:** (a) `Error: el campo «Base» está vacío.`; (b) `Error: «abc» no es un número válido.`. Sin resultado y sin cierre de la aplicación.

### CALC-GEO-06

- **Tipo:** Borde
- **Escenario:** Desbordamiento al calcular un área con dimensiones muy grandes (capa de cálculo).
- **Datos de entrada concretos:** `base = 1e200`, `altura = 1e200`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.calculo_area import area_rectangulo; print(area_rectangulo(1e200, 1e200))"`.
- **Resultado esperado verificable:** traceback cuya última línea contiene `ErrorValidacion` y `El area excede el rango numerico`. No se imprime `inf`.

### CALC-GEO-07

- **Tipo:** Válido
- **Escenario:** Perímetros de figuras comunes (capa de cálculo).
- **Datos de entrada concretos:** rectángulo `5 x 3`; triángulo `3, 4, 5`; círculo `r = 1`; polígono regular `5` lados de `2`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.perimetro import perimetro_rectangulo, perimetro_triangulo, perimetro_circulo, perimetro_poligono_regular; print(perimetro_rectangulo(5, 3), perimetro_triangulo(3, 4, 5), perimetro_circulo(1), perimetro_poligono_regular(5, 2))"`.
- **Resultado esperado verificable:** la salida es `16 12 6.283185307179586 10`.

### CALC-GEO-08

- **Tipo:** Inválido
- **Escenario:** Perímetro con desigualdad triangular rota, polígono de pocos lados y lado cero.
- **Datos de entrada concretos:** (a) triángulo `1, 2, 10`; (b) polígono regular de `2` lados de `2`; (c) cuadrado de lado `0`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.perimetro import perimetro_triangulo; print(perimetro_triangulo(1, 2, 10))"`.
  2. Ejecutar `python -c "from chuspacalc.modulos.geometria.perimetro import perimetro_poligono_regular; print(perimetro_poligono_regular(2, 2))"`.
  3. Ejecutar `python -c "from chuspacalc.modulos.geometria.perimetro import perimetro_cuadrado; print(perimetro_cuadrado(0))"`.
- **Resultado esperado verificable:** cada ejecución termina con traceback de `ValueError` y los mensajes (a) `El triángulo no cumple la desigualdad triangular`, (b) `El polígono debe tener al menos 3 lados`, (c) `El lado debe ser mayor que cero`.

### CALC-GEO-09

- **Tipo:** Válido
- **Escenario:** Volúmenes de los cinco sólidos (capa de cálculo).
- **Datos de entrada concretos:** cubo `lado = 3`; cilindro `radio = 2, altura = 5`; esfera `radio = 1`; cono `radio = 3, altura = 4`; paralelepípedo `2, 3, 4`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.volumen import volumen_cubo, volumen_cilindro, volumen_esfera, volumen_cono, volumen_paralelepipedo; print(volumen_cubo(3)); print(volumen_cilindro(2, 5)); print(volumen_esfera(1)); print(volumen_cono(3, 4)); print(volumen_paralelepipedo(2, 3, 4))"`.
- **Resultado esperado verificable:** cinco líneas: `27.0`, `62.83185307179586`, `4.1887902047863905`, `37.69911184307752` y `24.0`.

### CALC-GEO-10

- **Tipo:** Inválido
- **Escenario:** Volumen con dimensión negativa y con desbordamiento.
- **Datos de entrada concretos:** (a) cubo `lado = -1`; (b) cubo `lado = 1e200`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.volumen import volumen_cubo; print(volumen_cubo(-1))"`.
  2. Ejecutar `python -c "from chuspacalc.modulos.geometria.volumen import volumen_cubo; print(volumen_cubo(1e200))"`.
- **Resultado esperado verificable:** (a) traceback con `ErrorValidacion` y `La dimensión debe ser mayor que 0`; (b) traceback con `ErrorValidacion` y `El volumen excede el rango numérico`.

### CALC-GEO-11

- **Tipo:** Válido
- **Escenario:** Área y volumen de una figura compuesta en la GUI, con sumar y restar.
- **Datos de entrada concretos:**
  - Área: `[{"tipo": "rectangulo", "parametros": {"base": 10, "altura": 5}}, {"tipo": "circulo", "parametros": {"radio": 1}, "operacion": "restar"}]`
  - Volumen: `[{"tipo": "cilindro", "parametros": {"radio": 2, "altura": 5}}, {"tipo": "cubo", "parametros": {"lado": 1}, "operacion": "restar"}]`
- **Pasos de ejecución:**
  1. Abrir la herramienta **Figuras Compuestas**.
  2. Pegar el JSON de área en el cuadro de texto y pulsar **Calcular Área**.
  3. Reemplazar el contenido por el JSON de volumen y pulsar **Calcular Volumen**.
- **Resultado esperado verificable:** (área) `ÁREA: 46.8584`; (volumen) `VOLUMEN: 61.83185307179586`. Sin mensaje de error.

### CALC-GEO-12

- **Tipo:** Inválido
- **Escenario:** El ejemplo que la propia herramienta muestra como texto de ayuda.
- **Datos de entrada concretos:** `[{"tipo": "rectangulo", "base": 5, "altura": 3}]` (es el ejemplo del texto de ayuda del cuadro de entrada).
- **Pasos de ejecución:**
  1. En **Figuras Compuestas** leer el texto de ayuda del cuadro de entrada.
  2. Escribir exactamente el ejemplo indicado y pulsar **Calcular Área**.
- **Resultado esperado verificable:** el ejemplo mostrado por la herramienta se acepta y devuelve `ÁREA: 15`, sin mensaje de error.
- **Línea base:** `dev` responde `Error: Figura 0: falta la clave 'parametros'`, porque la función exige los datos dentro de `"parametros"`; el ejemplo del texto de ayuda no coincide con el formato aceptado. El ejecutor debe registrar `Falla` y abrir un bug si lo confirma.

### CALC-GEO-13

- **Tipo:** Inválido
- **Escenario:** Tipo de figura no soportado, operación no válida y JSON mal formado en la GUI.
- **Datos de entrada concretos:**
  - (a) `[{"tipo": "hexagono", "parametros": {}}]`
  - (b) `[{"tipo": "rectangulo", "parametros": {"base": 1, "altura": 1}, "operacion": "multiplicar"}]`
  - (c) `[{"tipo":`
- **Pasos de ejecución:**
  1. En **Figuras Compuestas** escribir (a) y pulsar **Calcular Área**.
  2. Escribir (b) y pulsar **Calcular Área**.
  3. Escribir (c) y pulsar **Calcular Área**.
- **Resultado esperado verificable:** (a) `Error: Figura de área no soportada: hexagono`; (b) `Error: Operación no válida: multiplicar`; (c) un mensaje de error en rojo, sin cierre de la aplicación y sin resultado.
- **Línea base:** en (c) `dev` muestra el texto técnico de Python `Error: Expecting value: line 1 column 10 (char 9)`.

### CALC-GEO-14

- **Tipo:** Borde
- **Escenario:** Triángulo rectángulo 3-4-5 con la ley de cosenos en la GUI.
- **Datos de entrada concretos:** modo `Tres lados (ley de cosenos)`, `Valor 1 = 3`, `Valor 2 = 4`, `Valor 3 = 5`.
- **Pasos de ejecución:**
  1. Abrir la herramienta **Resolución de triángulos**.
  2. Seleccionar el modo `Tres lados (ley de cosenos)`.
  3. Escribir `3`, `4` y `5` en Valor 1, 2 y 3 y pulsar **Resolver**.
- **Resultado esperado verificable:** el resultado muestra `Ángulo A: 36.87°`, `Ángulo B: 53.13°` y `Ángulo C: 90.0°`.

### CALC-GEO-15

- **Tipo:** Borde
- **Escenario:** Triángulo equilátero con la ley de cosenos en la GUI.
- **Datos de entrada concretos:** modo `Tres lados (ley de cosenos)`, `Valor 1 = 1`, `Valor 2 = 1`, `Valor 3 = 1`.
- **Pasos de ejecución:**
  1. En **Resolución de triángulos** seleccionar `Tres lados (ley de cosenos)`.
  2. Escribir `1`, `1` y `1` y pulsar **Resolver**.
- **Resultado esperado verificable:** el resultado muestra `Ángulo A: 60.0°`, `Ángulo B: 60.0°` y `Ángulo C: 60.0°`.

### CALC-GEO-16

- **Tipo:** Válido
- **Escenario:** Ley de senos con un lado y dos ángulos en la GUI.
- **Datos de entrada concretos:** modo `Un lado y dos ángulos (ley de senos)`, `Valor 1 = 10`, `Valor 2 = 30`, `Valor 3 = 60`.
- **Pasos de ejecución:**
  1. En **Resolución de triángulos** seleccionar `Un lado y dos ángulos (ley de senos)`.
  2. Escribir `10`, `30` y `60` y pulsar **Resolver**.
- **Resultado esperado verificable:** el resultado muestra `Lado B: 17.32`, `Lado C: 20.0` y `Ángulo C: 90.0°`.

### CALC-GEO-17

- **Tipo:** Inválido
- **Escenario:** Triángulos imposibles y valores fuera de rango en la GUI.
- **Datos de entrada concretos:**
  - (a) modo `Tres lados`: `1`, `2`, `10`
  - (b) modo `Tres lados`: `0`, `4`, `5`
  - (c) modo `Un lado y dos ángulos`: `10`, `100`, `80`
  - (d) modo `Un lado y dos ángulos`: `10`, `0`, `60`
- **Pasos de ejecución:**
  1. En **Resolución de triángulos**, modo `Tres lados`, escribir los datos (a) y pulsar **Resolver**; repetir con (b).
  2. Cambiar al modo `Un lado y dos ángulos`, escribir los datos (c) y pulsar **Resolver**; repetir con (d).
- **Resultado esperado verificable:** (a) `Los lados no forman un triángulo válido`; (b) `Los tres lados deben ser mayores que cero.`; (c) `La suma de los dos ángulos debe ser menor que 180°.`; (d) `Cada ángulo debe ser mayor que 0° y menor que 180°.`. Sin resultado numérico y sin cierre de la aplicación.

### CALC-GEO-18

- **Tipo:** Válido
- **Escenario:** Rotación, traslación y escalado de un punto en la GUI.
- **Datos de entrada concretos:**
  - (a) Rotar: punto `(1, 0)`, ángulo `90`, centro `(0, 0)`
  - (b) Trasladar: punto `(1, 1)`, `dx = 2`, `dy = 3`
  - (c) Escalar: punto `(2, 3)`, factor `2`, centro `(0, 0)`
- **Pasos de ejecución:**
  1. Abrir la herramienta **Transformaciones Geométricas**.
  2. En "Transformación:" seleccionar `Rotar`, escribir Coordenada X `1` y Coordenada Y `0`, Ángulo `90`, Centro X `0` y Centro Y `0`; pulsar **Aplicar transformación**.
  3. Seleccionar `Trasladar`, escribir X `1`, Y `1`, dx `2` y dy `3`; pulsar **Aplicar transformación**.
  4. Seleccionar `Escalar`, escribir X `2`, Y `3`, Factor `2`, Centro X `0` y Centro Y `0`; pulsar **Aplicar transformación**.
- **Resultado esperado verificable:** (a) `Resultado: X = 0.0000, Y = 1.0000`; (b) `Resultado: X = 3.0000, Y = 4.0000`; (c) `Resultado: X = 4.0000, Y = 6.0000`.

### CALC-GEO-19

- **Tipo:** Borde
- **Escenario:** Rotación con ángulos de 0° y 360°.
- **Datos de entrada concretos:** punto `(1, 0)`, centro `(0, 0)`; (a) ángulo `0`; (b) ángulo `360`.
- **Pasos de ejecución:**
  1. En **Transformaciones Geométricas** seleccionar `Rotar`, escribir X `1` y Y `0`, Centro `(0, 0)`.
  2. Escribir Ángulo `0` y pulsar **Aplicar transformación**.
  3. Escribir Ángulo `360` y pulsar **Aplicar transformación**.
- **Resultado esperado verificable:** en ambos casos `Resultado: X = 1.0000, Y = 0.0000` (el punto vuelve a su posición).
- **Línea base:** en (b) `dev` muestra `Y = -0.0000`, porque la rotación deja un error de redondeo del orden de 1e-16 y el formato conserva el signo negativo. El ejecutor debe registrar `Falla` y abrir un bug si lo confirma.

### CALC-GEO-20

- **Tipo:** Válido
- **Escenario:** Reflexión de un punto respecto a los ejes y al origen (capa de cálculo; la GUI no ofrece reflexión).
- **Datos de entrada concretos:** punto `(2, 3)`; ejes `'x'`, `'y'` y `'origen'`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.transformaciones import reflejar_punto; print(reflejar_punto((2, 3), 'x')); print(reflejar_punto((2, 3), 'y')); print(reflejar_punto((2, 3), 'origen'))"`.
- **Resultado esperado verificable:** tres líneas: `(2.0, -3.0)`, `(-2.0, 3.0)` y `(-2.0, -3.0)`.

### CALC-GEO-21

- **Tipo:** Inválido
- **Escenario:** Reflexión con eje inválido y rotación con valor no finito (capa de cálculo).
- **Datos de entrada concretos:** (a) `reflejar_punto((2, 3), 'z')`; (b) `rotar_punto((float('nan'), 0), 90)`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.transformaciones import reflejar_punto; print(reflejar_punto((2, 3), 'z'))"`.
  2. Ejecutar `python -c "from chuspacalc.modulos.geometria.transformaciones import rotar_punto; print(rotar_punto((float('nan'), 0), 90))"`.
- **Resultado esperado verificable:** (a) traceback con `ErrorValidacion` y `Eje 'z' no valido. Solo se admiten 'x', 'y' y 'origen'.`; (b) traceback con `ErrorValidacion` y `'punto[0]' debe ser un numero finito (sin NaN ni infinitos).`.

### CALC-GEO-22

- **Tipo:** Borde
- **Escenario:** Área de un sector circular con ángulos de 0°, 90° y 360°.
- **Datos de entrada concretos:** `radio = 2` con ángulos `90`, `0` y `360`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.sector_circular import calcular_area_sector; print(calcular_area_sector(2, 90)); print(calcular_area_sector(2, 0)); print(calcular_area_sector(2, 360))"`.
- **Resultado esperado verificable:** tres líneas: `3.141592653589793`, `0.0` y `12.566370614359172` (el sector de 360° equivale al círculo completo).

### CALC-GEO-23

- **Tipo:** Inválido
- **Escenario:** Sector circular con ángulo fuera de rango, radio cero y tipo no numérico.
- **Datos de entrada concretos:** (a) `radio = 2, angulo = 361`; (b) `radio = 0, angulo = 90`; (c) `radio = 'a', angulo = 90`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.sector_circular import calcular_area_sector; print(calcular_area_sector(2, 361))"`.
  2. Ejecutar `python -c "from chuspacalc.modulos.geometria.sector_circular import calcular_area_sector; print(calcular_area_sector(0, 90))"`.
  3. Ejecutar `python -c "from chuspacalc.modulos.geometria.sector_circular import calcular_area_sector; print(calcular_area_sector('a', 90))"`.
- **Resultado esperado verificable:** (a) `ValueError: El ángulo debe estar entre 0 y 360 grados.`; (b) `ValueError: El radio debe ser positivo.`; (c) `TypeError: El radio y el ángulo deben ser numéricos.`.

### CALC-GEO-24

- **Tipo:** Válido
- **Escenario:** Centroide de un triángulo y conversiones cartesiana a polar y polar a cartesiana.
- **Datos de entrada concretos:** centroide de `(0, 0)`, `(6, 0)`, `(0, 6)`; `cartesiana_a_polar(1, 1)`; `polar_a_cartesiana(2, 90)`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.centroide_triangulo import calcular_centroide_triangulo; print(calcular_centroide_triangulo((0, 0), (6, 0), (0, 6)))"`.
  2. Ejecutar `python -c "from chuspacalc.modulos.geometria.coordenadas import cartesiana_a_polar, polar_a_cartesiana; print(cartesiana_a_polar(1, 1)); print(polar_a_cartesiana(2, 90))"`.
- **Resultado esperado verificable:** (1) `(2.0, 2.0)`; (2) `{'r': 1.4142135623730951, 'theta_grados': 45.0, 'theta_radianes': 0.7853981633974483}` y `{'x': 0.0, 'y': 2.0}`.

### CALC-GEO-25

- **Tipo:** Inválido
- **Escenario:** Centroide con un vértice incompleto y coordenada polar con radio negativo.
- **Datos de entrada concretos:** (a) vértices `(0, 0)`, `(6,)`, `(0, 6)`; (b) `polar_a_cartesiana(-1, 90)`.
- **Pasos de ejecución:**
  1. Ejecutar `python -c "from chuspacalc.modulos.geometria.centroide_triangulo import calcular_centroide_triangulo; print(calcular_centroide_triangulo((0, 0), (6,), (0, 6)))"`.
  2. Ejecutar `python -c "from chuspacalc.modulos.geometria.coordenadas import polar_a_cartesiana; print(polar_a_cartesiana(-1, 90))"`.
- **Resultado esperado verificable:** (a) traceback con `ErrorValidacion` y `Cada vértice debe contener dos coordenadas.`; (b) traceback con `ErrorValidacion` y `r debe ser mayor o igual a cero`.

### CALC-GEO-26

- **Tipo:** Válido
- **Escenario:** Listado de las herramientas de geometría en la CLI.
- **Datos de entrada concretos:** `python -m chuspacalc listar --carrera geometria`.
- **Pasos de ejecución:**
  1. Ejecutar el comando desde la raíz del repositorio.
  2. Revisar el encabezado, las herramientas listadas y el código de retorno.
- **Resultado esperado verificable:** se muestra el encabezado `Geometría` con las cuatro herramientas `Cálculo de áreas`, `Figuras Compuestas`, `Resolución de triángulos` y `Transformaciones Geométricas`, sin traceback y con código de retorno `0`.

## 4. Plantilla de registro de resultados

Copiar esta tabla en el informe de ejecución y agregar una fila por cada ID `CALC-GEO-XX`.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
|  |  |  |  |  |
