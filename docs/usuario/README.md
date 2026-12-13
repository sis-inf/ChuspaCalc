# Herramientas disponibles por carrera

Esta sección presenta las herramientas disponibles en ChuspaCalc, organizadas por carrera y modalidad de uso.

## 1. Herramientas disponibles

La lista de herramientas se obtiene mediante el comando:

bash
python -m chuspacalc listar


Este comando muestra las herramientas agrupadas por carrera, junto con sus nombres y descripciones.

Para consultar las herramientas de una carrera específica se utiliza:

bash
python -m chuspacalc listar --carrera sistemas


## 2. Herramientas identificadas

| Herramienta | Carrera | GUI | CLI |
|---|---|---|---|
| Carga Crítica de Euler | Ingeniería Civil | Por verificar | Disponible en listado |
| Combinación de cargas | Ingeniería Civil | Por verificar | Disponible en listado |
| Diseño Vial | Ingeniería Civil | Por verificar | Disponible en listado |
| Conversión de unidades eléctricas | Ingeniería Eléctrica | Por verificar | Disponible en listado |
| Divisor de tensión | Ingeniería Eléctrica | Por verificar | Disponible en listado |
| Ley de Ohm | Ingeniería Eléctrica | Por verificar | Disponible en listado |
| Potencia Trifásica | Ingeniería Eléctrica | Por verificar | Disponible en listado |
| Cálculo de áreas | Geometría | Por verificar | Disponible en listado |
| Figuras Compuestas | Geometría | Por verificar | Disponible en listado |
| Resolución de triángulos | Geometría | Por verificar | Disponible en listado |
| Transformaciones Geométricas | Geometría | Por verificar | Disponible en listado |
| Calculadora científica | Matemáticas | Por verificar | Disponible en listado |
| Conversión de unidades | Matemáticas | Por verificar | Disponible en listado |
| Matemática financiera | Matemáticas | Por verificar | Disponible en listado |
| Números complejos | Matemáticas | Por verificar | Disponible en listado |
| Sistemas de ecuaciones lineales | Matemáticas | Por verificar | Disponible en listado |
| Complemento a 2 | Sistemas | Por verificar | Disponible en listado |
| Conversión de bases | Sistemas | Por verificar | Disponible en listado |
| Mapas de Karnaugh | Sistemas | Por verificar | Disponible en listado |
| Tabla ASCII | Sistemas | Por verificar | Disponible en listado |
| Tablas de verdad | Sistemas | Por verificar | Disponible en listado |

## 3. Modalidades de uso

### Interfaz gráfica (GUI)

Permite utilizar las herramientas mediante ventanas, menús y controles gráficos.

### Línea de comandos (CLI)

Permite consultar y ejecutar herramientas desde una terminal mediante comandos de ChuspaCalc.

## 4. Verificación

Las herramientas y modalidades deben contrastarse con la salida real de la rama dev y las evidencias de pruebas manuales.

*Comando de referencia:*

bash
python -m chuspacalc listar


*Fuente:* Checklist ejecutable de pruebas manuales de CLI y API local, rama dev.
