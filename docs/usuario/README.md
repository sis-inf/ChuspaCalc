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
# Manual de Usuario de ChuspaCalc

ChuspaCalc es una aplicación de escritorio que reúne herramientas de cálculo para estudiantes y docentes de ingeniería: conversión de bases, circuitos, estadística, geometría y más. Este manual explica, paso a paso, cómo instalarla, usarla y resolver los problemas más comunes.

![Ventana principal de ChuspaCalc con una herramienta cargada](../img/ventana-principal.png)

*Ventana principal de ChuspaCalc.*

## ¿Para quién es este manual?

- **Estudiantes de ingeniería** que necesitan resolver cálculos de su carrera.
- **Docentes** que quieren mostrar ejemplos rápidos en clase.

No necesitas saber programar para seguir los capítulos.

## Requisitos rápidos

- **Python** 3.10 o superior.
- **Sistema operativo:** Windows, Linux o macOS.
- Conexión a internet solo para la instalación inicial.

El capítulo 01 explica cómo instalarlo todo.

## Cómo leer este manual

Cada capítulo usa estas convenciones:

> **Nota:** información útil que te ayuda a entender o ahorrar tiempo.

> **Advertencia:** algo que puede dar un resultado incorrecto o un error si no lo tienes en cuenta.

- **Ejemplos de línea de comandos (CLI):** aparecen en bloques de código. Se escriben en la terminal y se confirman con Enter.

  ```
  python -m chuspacalc version
  ```

- **Ejemplos de la interfaz gráfica (GUI):** indican qué botón o campo usar, con el texto tal como lo ves en pantalla.
- **Capturas de pantalla:** muestran lo que debes ver en tu pantalla.

## Índice de capítulos

### Primeros pasos

1. [Instalación y primer inicio](01-instalacion-y-primer-inicio/README.md)
2. [Interfaz gráfica principal](02-interfaz-grafica-principal/README.md)
3. [Modo CLI y comandos](03-modo-cli-y-comandos/README.md)
4. [Modo interactivo (REPL)](04-modo-interactivo-repl/README.md)
5. [Historial, comparación y estadísticas](05-historial-comparacion-y-estadisticas/README.md)
6. [Exportación y vista previa](06-exportacion-y-vista-previa/README.md)
7. [Servidor HTTP local](07-servidor-http-local/README.md)

### Módulos por carrera

8. [Módulo civil: estructuras](08-modulo-civil-estructuras/README.md)
9. [Módulo civil: pandeo, vial y terreno](09-modulo-civil-pandeo-vial-terreno/README.md)
10. [Módulo eléctrica: básica](10-modulo-electrica-basica/README.md)
11. [Módulo eléctrica: potencia AC](11-modulo-electrica-potencia-ac/README.md)
12. [Módulo de geometría](12-modulo-geometria/README.md)
13. [Módulo de matemáticas: conversores](13-modulo-matematicas-conversores/README.md)
14. [Módulo de matemáticas avanzadas](14-modulo-matematicas-avanzadas/README.md)
15. [Módulo de sistemas](15-modulo-sistemas/README.md)
16. [Módulos de física, mecánica y topografía](16-modulos-fisica-mecanica-topografia/README.md)
17. [Módulos de química, estadística e IO](17-modulos-quimica-estadistica-io/README.md)

### Ayuda

18. [Solución de problemas y FAQ](18-solucion-de-problemas-y-faq/README.md)

## ¿Necesitas ayuda?

Si no encuentras la respuesta en este manual, consulta el capítulo [Solución de problemas y FAQ](18-solucion-de-problemas-y-faq/README.md).
