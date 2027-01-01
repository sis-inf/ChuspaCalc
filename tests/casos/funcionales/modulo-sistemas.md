# Plan de pruebas manuales: módulo de sistemas

## Objetivo y alcance
- *Funcionalidades cubiertas:* Herramientas del módulo de sistemas en ChuspaCalc (conversor_bases.py, complemento_a_2.py, calculadora_subred.py, codigo_paridad.py, karnaugh.py, tabla_ascii.py, conversor_color.py y herramienta_tablas_verdad.py) tanto en GUI como en CLI.
- *Rutas y pantallas de referencia:* src/chuspacalc/modulos/sistemas/ sobre la rama dev.
- *Fuera de alcance:* Pruebas automatizadas unitarias en CI, empaquetado de instaladores y módulos numéricos/estadísticos ajenos al módulo de sistemas.

## Entorno y precondiciones
- *Python:* 3.10+ con PySide6 instalado.
- *Arranque GUI:* python -m chuspacalc.app sobre la rama dev.
- *Arranque CLI:* python -m chuspacalc sobre la rama dev.
- *Precondiciones:* Entorno virtual o dependencias activas; terminal con soporte UTF-8.

## Referencia y regla de independencia
- *Archivo de planificación:* tests/casos/funcionales/modulo-sistemas.md
- *Regla de independencia:* Este plan solo puede ejecutarse una vez que tests/casos/funcionales/modulo-sistemas.md esté fusionado en dev, y la ejecución debe realizarla una persona distinta al autor de la planificación.

## Casos de prueba

| ID | Tipo | Escenario | Datos de entrada concretos | Pasos de ejecución | Resultado esperado verificable |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CALC-SIS-01 | Válido | Conversión de base binaria a decimal y hex | Base origen: bin, valor: 10101100 | 1. Abrir conversor de bases. 2. Ingresar 10101100. | Muestra decimal 172 y hexadecimal AC sin errores. |
| CALC-SIS-02 | Válido | Conversión octal a binario y decimal | Base origen: oct, valor: 755 | 1. Seleccionar oct. 2. Ingresar 755. | Muestra binario 111101101 y decimal 493. |
| CALC-SIS-03 | Válido | Conversión hexadecimal a binario y octal | Base origen: hex, valor: FF | 1. Seleccionar hex. 2. Ingresar FF. | Muestra binario 11111111 y octal 377. |
| CALC-SIS-04 | Borde | Complemento a 2 con overflow de bits | Ancho: 4 bits, valor: 8 | 1. Abrir complemento a 2. 2. Probar 8 con 4 bits. | Advierte o reporta overflow fuera del rango [-8, 7]. |
| CALC-SIS-05 | Válido | Cálculo de subred IPv4 /24 | CIDR: 192.168.1.10/24 | 1. Abrir calculadora de subred. 2. Ingresar 192.168.1.10/24. | Red 192.168.1.0, máscara 255.255.255.0, broadcast 192.168.1.255. |
| CALC-SIS-06 | Borde | Cálculo de subred IPv4 /30 | CIDR: 10.0.0.1/30 | 1. Ingresar 10.0.0.1/30. | Red 10.0.0.0, broadcast 10.0.0.3, 2 hosts utilizables. |
| CALC-SIS-07 | Borde | Cálculo de subred IPv4 /32 | CIDR: 172.16.0.5/32 | 1. Ingresar 172.16.0.5/32. | Máscara 255.255.255.255 y host único 172.16.0.5. |
| CALC-SIS-08 | Inválido | Dirección IPv4 inválida en subred | Entrada: 999.999.1.1/24 | 1. Ingresar IP fuera de rango. 2. Ejecutar cálculo. | Rechaza la entrada con mensaje de error legible. |
| CALC-SIS-09 | Válido | Código de paridad par e impar | Datos: 1011001 | 1. Abrir código de paridad. 2. Evaluar par e impar. | Bit de paridad par 1 y bit de paridad impar 0. |
| CALC-SIS-10 | Válido | Simplificación de mapa de Karnaugh | Minitérminos: 0, 1, 2, 3 (2 variables) | 1. Abrir Karnaugh. 2. Marcar minitérminos 0, 1, 2, 3. | Agrupa correctamente y devuelve expresión simplificada A'. |
| CALC-SIS-11 | Válido | Evaluación de expresión booleana y tabla de verdad | Expresión: (A && B) \|\| !C | 1. Abrir tablas de verdad. 2. Evaluar expresión. | Genera las 8 filas de verdad con salida coherente. |
| CALC-SIS-12 | Válido | Consulta de tabla ASCII y conversión RGB/Hex | Código: 65, Color: rgb(255, 0, 128) | 1. Consultar ASCII 65 (A). 2. Convertir RGB a Hex (#FF0080). | Muestra A en ASCII y #FF0080 en hexadecimal. |

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| :--- | :--- | :--- | :--- | :--- |
| CALC-SIS-01 | | | | |
| CALC-SIS-02 | | | | |
| CALC-SIS-03 | | | | |
| CALC-SIS-04 | | | | |
| CALC-SIS-05 | | | | |
| CALC-SIS-06 | | | | |
| CALC-SIS-07 | | | | |
| CALC-SIS-08 | | | | |
| CALC-SIS-09 | | | | |
| CALC-SIS-10 | | | | |
| CALC-SIS-11 | | | | |
| CALC-SIS-12 | | | | |
