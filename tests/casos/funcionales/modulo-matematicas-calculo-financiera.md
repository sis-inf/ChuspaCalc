# Plan de pruebas manuales: matemáticas (científica, financiera, complejos y sistemas lineales)

## Objetivo y alcance

Verificar manualmente el comportamiento de las herramientas matemáticas de `src/chuspacalc/modulos/matematicas/`.

| Archivo | Cómo se prueba |
|---|---|
| `herramienta_financiera.py` | GUI: Matemáticas > Matemática financiera |
| `herramienta_sistemas_lineales.py` (usa `chuspacalc/math/sistemas_lineales_nxn.py`) | GUI: Matemáticas > Sistemas de ecuaciones lineales (2x2 a 5x5) |
| `financiera.py` (interés simple y cuota de préstamo) | Llamada desde Python |
| `herramienta_calculadora_cientifica.py` | Llamada desde Python |
| `numeros_complejos.py` | Llamada desde Python |
| `trigonometria.py`, `potencias_raices.py`, `discriminante.py`, `numeros_primos.py`, `minimo_comun_multiplo.py` | Llamada desde Python |

Limitaciones de la implementación revisada:

- Las pantallas "Calculadora científica" y "Números complejos" aparecen en el menú, pero su contenido está vacío.
- La CLI (`python -m chuspacalc`) lista las herramientas, pero no ejecuta los cálculos matemáticos.
- La interfaz de interés simple y anualidades no existe; se prueban las funciones. Las anualidades se cubren con `calcular_cuota_prestamo`.

Fuera de alcance: conversores de unidades, estadísticas, progresión aritmética, variación porcentual, otras carreras, pruebas automatizadas y de rendimiento.

## Entorno y precondiciones

- Python 3.10 o superior, con PySide6 instalado.
- Rama `dev` actualizada. Resultados esperados verificados en el commit `8f6da89`.
- Instalación desde la raíz del repositorio (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
```

- Arranque GUI: `python -m chuspacalc.app`
- Arranque CLI: `python -m chuspacalc listar`

## Casos de prueba

### CALC-MAT-01: Interés simple

- **Tipo:** Válido
- **Escenario:** Interés simple.
- **Datos de entrada:** capital=1000, tasa=0.05, periodos=3
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import financiera as f
   try: print(f.calcular_interes_simple(1000, 0.05, 3))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `150.0`.

### CALC-MAT-02: Valor futuro, valor presente e interés compuesto en la GUI

- **Tipo:** Válido
- **Escenario:** Valor futuro, valor presente e interés compuesto en la GUI.
- **Datos de entrada:** VF: monto=1000, tasa=0.05, períodos=3. VP: monto=1157.625, tasa=0.05, períodos=3. Interés: monto=1000, tasa=0.05, períodos=3
- **Pasos de ejecución:**

1. Ejecutar `python -m chuspacalc.app`.
2. En el menú, abrir **Matemáticas > Matemática financiera**.
3. Elegir "Valor futuro", ingresar sus datos y pulsar **Calcular**.
4. Elegir "Valor presente", ingresar sus datos y pulsar **Calcular**.
5. Elegir "Interés compuesto", ingresar sus datos y pulsar **Calcular**.

- **Resultado esperado:** Resultados, en orden: `1157.6250`, `1000.0000`, `157.6250`. No aparece mensaje de error.

### CALC-MAT-03: Anualidad: cuota nivelada de un préstamo (sistema francés)

- **Tipo:** Válido
- **Escenario:** Anualidad: cuota nivelada de un préstamo (sistema francés).
- **Datos de entrada:** capital=10000, tasa=0.01, periodos=12
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import financiera as f
   try: print(round(f.calcular_cuota_prestamo(10000, 0.01, 12), 2))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `888.49`.

### CALC-MAT-04: Anualidad con tasa cero

- **Tipo:** Borde
- **Escenario:** Anualidad con tasa cero.
- **Datos de entrada:** capital=1200, tasa=0, periodos=12
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import financiera as f
   try: print(f.calcular_cuota_prestamo(1200, 0, 12))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `100.0`, sin error de división por cero.

### CALC-MAT-05: Datos financieros no permitidos en la GUI

- **Tipo:** Inválido
- **Escenario:** Datos financieros no permitidos en la GUI.
- **Datos de entrada:** Intento A: monto=-1000, tasa=0.05, períodos=3. Intento B: monto=1000, tasa=0.05, períodos=0
- **Pasos de ejecución:**

1. Ejecutar `python -m chuspacalc.app`.
2. En el menú, abrir **Matemáticas > Matemática financiera**.
3. Elegir "Valor futuro", ingresar el intento A y pulsar **Calcular**.
4. Ingresar el intento B y pulsar **Calcular**.

- **Resultado esperado:** A: `Error: «Valor presente (capital):» no puede ser negativo.` B: `Error: Los períodos deben ser mayores que 0.` En ambos, el campo Resultado queda vacío.

### CALC-MAT-06: Suma, producto y módulo de complejos

- **Tipo:** Válido
- **Escenario:** Suma, producto y módulo de complejos.
- **Datos de entrada:** a=3+4j, b=1-2j
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import numeros_complejos as c
   try: print(c.sumar(3+4j, 1-2j))
   except Exception as e: print(type(e).__name__, e)
   try: print(c.multiplicar(3+4j, 1-2j))
   except Exception as e: print(type(e).__name__, e)
   try: print(c.modulo(3+4j))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime, en orden: `(4+2j)`, `(11-2j)`, `5.0`.

### CALC-MAT-07: División de un complejo por 0+0i

- **Tipo:** Inválido
- **Escenario:** División de un complejo por 0+0i.
- **Datos de entrada:** a=3+4j, b=0+0j
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import numeros_complejos as c
   try: print(c.dividir(3+4j, 0+0j))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `ErrorDivisionPorCero No es posible dividir entre cero.`

### CALC-MAT-08: Sistema 2x2 con solución única

- **Tipo:** Válido
- **Escenario:** Sistema 2x2 con solución única.
- **Datos de entrada:** 2x1 + x2 = 5; x1 - x2 = 1
- **Pasos de ejecución:**

1. Ejecutar `python -m chuspacalc.app`.
2. En el menú, abrir **Matemáticas > Sistemas de ecuaciones lineales**.
3. Dejar el tamaño en 2.
4. Ingresar fila 1: 2, 1, b=5. Fila 2: 1, -1, b=1.
5. Pulsar **Resolver**.

- **Resultado esperado:** Muestra `Solución:` con `x1 = 2.0` y `x2 = 1.0`.

### CALC-MAT-09: Sistema 3x3 con solución única

- **Tipo:** Válido
- **Escenario:** Sistema 3x3 con solución única.
- **Datos de entrada:** Filas [A | b]: [2, 1, -1 | 8], [-3, -1, 2 | -11], [-2, 1, 2 | -3]
- **Pasos de ejecución:**

1. Ejecutar `python -m chuspacalc.app`.
2. En el menú, abrir **Matemáticas > Sistemas de ecuaciones lineales**.
3. Cambiar el tamaño a 3.
4. Ingresar las tres filas.
5. Pulsar **Resolver**.

- **Resultado esperado:** Muestra `x1 = 2.0`, `x2 = 3.0`, `x3 = -1.0`.

### CALC-MAT-10: Matriz singular

- **Tipo:** Inválido
- **Escenario:** Matriz singular.
- **Datos de entrada:** Filas [A | b]: [1, 2 | 3], [2, 4 | 6]
- **Pasos de ejecución:**

1. Ejecutar `python -m chuspacalc.app`.
2. En el menú, abrir **Matemáticas > Sistemas de ecuaciones lineales**.
3. Dejar el tamaño en 2.
4. Ingresar las dos filas.
5. Pulsar **Resolver**.

- **Resultado esperado:** Muestra `El sistema no tiene solución única (matriz singular).` y ninguna solución.

### CALC-MAT-11: Valor no finito en la matriz

- **Tipo:** Inválido
- **Escenario:** Valor no finito en la matriz.
- **Datos de entrada:** Filas [A | b]: [nan, 1 | 1], [1, 1 | 2]
- **Pasos de ejecución:**

1. Ejecutar `python -m chuspacalc.app`.
2. En el menú, abrir **Matemáticas > Sistemas de ecuaciones lineales**.
3. Dejar el tamaño en 2.
4. Ingresar las dos filas, escribiendo `nan` en la primera celda.
5. Pulsar **Resolver** y observar la ventana y la consola.

- **Resultado esperado:** La ventana muestra un mensaje de error que indica que el valor debe ser finito, sin traza de excepción en la consola.

### CALC-MAT-12: Trigonometría en grados

- **Tipo:** Válido
- **Escenario:** Trigonometría en grados.
- **Datos de entrada:** seno(30), coseno(60), tangente(45)
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import trigonometria as t
   try: print(round(t.seno(30), 6))
   except Exception as e: print(type(e).__name__, e)
   try: print(round(t.coseno(60), 6))
   except Exception as e: print(type(e).__name__, e)
   try: print(round(t.tangente(45), 6))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime, en orden: `0.5`, `0.5`, `1.0`.

### CALC-MAT-13: Calculadora científica en radianes y en grados

- **Tipo:** Válido
- **Escenario:** Calculadora científica en radianes y en grados.
- **Datos de entrada:** sin(pi/2) en Radianes; sin(90) en Grados
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas.herramienta_calculadora_cientifica import HerramientaCalculadoraCientifica as H
   try: print(H().evaluar_expresion('sin(pi/2)'))
   except Exception as e: print(type(e).__name__, e)
   try: print(H().evaluar_expresion('sin(90)', 'Grados'))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `1.0` dos veces.

### CALC-MAT-14: Tangente indefinida

- **Tipo:** Borde
- **Escenario:** Tangente indefinida.
- **Datos de entrada:** tangente(90)
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import trigonometria as t
   try: print(t.tangente(90))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `ErrorValidacion Tangente indefinida para este ángulo`.

### CALC-MAT-15: Raíz cuadrada de un número negativo

- **Tipo:** Inválido
- **Escenario:** Raíz cuadrada de un número negativo.
- **Datos de entrada:** raiz_cuadrada(-4); sqrt(-4) en la calculadora científica
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import potencias_raices as p
   from chuspacalc.modulos.matematicas.herramienta_calculadora_cientifica import HerramientaCalculadoraCientifica as H
   try: print(p.raiz_cuadrada(-4))
   except Exception as e: print(type(e).__name__, e)
   try: print(H().evaluar_expresion('sqrt(-4)'))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `ErrorValidacion No se puede calcular la raíz cuadrada de un número negativo` y `ErrorValidacion Error de dominio o sintaxis: Argumento fuera del dominio de sqrt(-4).`

### CALC-MAT-16: Raíz impar y raíz par de un número negativo

- **Tipo:** Borde
- **Escenario:** Raíz impar y raíz par de un número negativo.
- **Datos de entrada:** raiz_n(-27, 3); raiz_n(-16, 2)
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas import potencias_raices as p
   try: print(round(p.raiz_n(-27, 3), 6))
   except Exception as e: print(type(e).__name__, e)
   try: print(p.raiz_n(-16, 2))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `-3.0` y `ErrorValidacion No existe raíz par real de un número negativo`.

### CALC-MAT-17: Discriminante positivo, cero y negativo

- **Tipo:** Borde
- **Escenario:** Discriminante positivo, cero y negativo.
- **Datos de entrada:** (a,b,c) = (1,-3,2), (1,2,1), (1,0,1)
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas.discriminante import calcular_discriminante as d
   try: print(d(1, -3, 2))
   except Exception as e: print(type(e).__name__, e)
   try: print(d(1, 2, 1))
   except Exception as e: print(type(e).__name__, e)
   try: print(d(1, 0, 1))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime, en orden: `1`, `0`, `-4`.

### CALC-MAT-18: Números primos en los límites

- **Tipo:** Borde
- **Escenario:** Números primos en los límites.
- **Datos de entrada:** -7, 1, 2, 9, 97
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas.numeros_primos import es_numero_primo as e_p
   try: print(e_p(-7))
   except Exception as e: print(type(e).__name__, e)
   try: print(e_p(1))
   except Exception as e: print(type(e).__name__, e)
   try: print(e_p(2))
   except Exception as e: print(type(e).__name__, e)
   try: print(e_p(9))
   except Exception as e: print(type(e).__name__, e)
   try: print(e_p(97))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime, en orden: `False`, `False`, `True`, `False`, `True`.

### CALC-MAT-19: MCM con positivos, negativos y cero

- **Tipo:** Borde
- **Escenario:** MCM con positivos, negativos y cero.
- **Datos de entrada:** (12,18), (-4,6), (0,5)
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas.minimo_comun_multiplo import calcular_mcm as m
   try: print(m(12, 18))
   except Exception as e: print(type(e).__name__, e)
   try: print(m(-4, 6))
   except Exception as e: print(type(e).__name__, e)
   try: print(m(0, 5))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime, en orden: `36`, `12`, `0`.

### CALC-MAT-20: Primos y MCM con datos no enteros

- **Tipo:** Inválido
- **Escenario:** Primos y MCM con datos no enteros.
- **Datos de entrada:** es_numero_primo(2.5); calcular_mcm(4.5, 6)
- **Pasos de ejecución:**

1. Abrir una terminal en la raíz del repositorio con el entorno virtual activado.
2. Ejecutar:
   
   ```powershell
   python -c "from chuspacalc.modulos.matematicas.numeros_primos import es_numero_primo as e_p
   from chuspacalc.modulos.matematicas.minimo_comun_multiplo import calcular_mcm as m
   try: print(e_p(2.5))
   except Exception as e: print(type(e).__name__, e)
   try: print(m(4.5, 6))
   except Exception as e: print(type(e).__name__, e)"
   ```
3. Copiar la salida completa de la consola como evidencia.

- **Resultado esperado:** Imprime `ErrorValidacion El argumento debe ser un número entero.` y `TypeError Los argumentos deben ser numeros enteros.`

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-MAT-01 | | | | |
| CALC-MAT-02 | | | | |
| CALC-MAT-03 | | | | |
| CALC-MAT-04 | | | | |
| CALC-MAT-05 | | | | |
| CALC-MAT-06 | | | | |
| CALC-MAT-07 | | | | |
| CALC-MAT-08 | | | | |
| CALC-MAT-09 | | | | |
| CALC-MAT-10 | | | | |
| CALC-MAT-11 | | | | |
| CALC-MAT-12 | | | | |
| CALC-MAT-13 | | | | |
| CALC-MAT-14 | | | | |
| CALC-MAT-15 | | | | |
| CALC-MAT-16 | | | | |
| CALC-MAT-17 | | | | |
| CALC-MAT-18 | | | | |
| CALC-MAT-19 | | | | |
| CALC-MAT-20 | | | | |
