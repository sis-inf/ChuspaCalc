# Changelog

Todos los cambios notables de este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es/1.1.0/)
y este proyecto sigue el versionado [SemVer](https://semver.org/lang/es/).

## Generación automática

El archivo `CHANGELOG.md` puede generarse automáticamente a partir del historial de commits utilizando **git-cliff**, siguiendo la convención de Conventional Commits.

Para generar o actualizar el changelog ejecute:

```bash
./scripts/generar-changelog.sh
```

El script genera las entradas del changelog a partir de los commits desde el último tag disponible.

## [Unreleased]

### Fixed
- fix(api): el servidor local responde 400 cuando el cuerpo no es UTF-8 válido, en lugar de cerrar la conexión sin respuesta (#2666)
- fix(civil): `combinar_cargas_lrfd` rechaza con `ErrorValidacion` los factores de carga negativos (#2596)
- fix(geometria): «Figuras Compuestas» acepta el ejemplo de su texto de ayuda también en formato plano (`{"tipo": "rectangulo", "base": 5, "altura": 3}`), además del formato con `"parametros"` (#2571)
- fix(gui): «Calculadora científica» y «Números complejos» muestran su pantalla con campos, botones, resultado y mensajes de error en lugar de un área vacía (#2599)
- fix(geometria): «Transformaciones Geométricas» ya no muestra `-0.0000` al rotar vueltas completas; los valores que redondean a cero se muestran como `0.0000` (#2572)
- fix(cli): el modo interactivo sale limpiamente al agotarse la entrada estándar (EOF) en lugar de terminar con `EOFError` (#2563)
- fix(conversion_bases): validación estricta de base, tipo y dígitos con mensajes descriptivos; se rechazan prefijos, guiones bajos y signos repetidos (#2026)
- fix(cli): resuelve las herramientas por su nombre registrado y ofrece cálculos en texto y JSON para la calculadora científica, Ley de Ohm y conversión de bases (#2480)
- fix(tabla_ascii): mensajes de validación descriptivos para códigos vacíos, no enteros o fuera del rango 0 a 127
- fix(cli): restaurar el menú interactivo mediante el registro de herramientas vigente (#2479).
- fix(empaquetado): el ejecutable atiende los comandos de la CLI como `--version` y `listar`, y sin argumentos abre la interfaz gráfica; el despliegue compila con `chuspacalc.spec` (#2499).

### Added
- feat(conversor_longitud): agregado módulo de conversión de longitud
- feat(herramienta_calculo_area): agregada herramienta de cálculo de áreas
- feat(caida_tension): agregado cálculo de caída de tensión
- feat(tablas_verdad): agregada generación de tablas de verdad
- feat(conversor_bases): agregado conversor entre sistemas numéricos
- feat(viga): agregado módulo de cálculo para vigas
- feat(error_validacion): agregados validadores numericos (tipo, finitud, no cero y rango)
- feat(atajos): permite abrir las últimas nueve herramientas utilizadas mediante Ctrl+1 a Ctrl+9.

### Changed
- refactor(herramienta_complemento_a_2): la herramienta convierte los errores de rango y formato a ErrorValidacion, valida los campos vacíos y prueba los límites por ancho de bits (#2025).
- fix(circuito_serie_paralelo): validar resistencias y capacitancias con ErrorValidacion, completar tipos y conservar equivalentes representables sin desbordar los inversos intermedios (#1954).
- refactor(herramienta_codigo_paridad): el adaptador devuelve un resultado tipado de cinco claves y propaga ErrorValidacion del motor (#2024).
- refactor(conversor_presion): convertir_presion lanza ErrorValidacion en lugar de ValueError, rechaza tipos no numéricos, bool y enteros desbordados, y añade anotaciones de tipo completas (#1996).
- refactor(discriminante): calcular_discriminante lanza ErrorValidacion en lugar de TypeError y ValueError y añade anotaciones de tipo completas (#1999).
- refactor(conversor_masa): convertir_masa lanza ErrorValidacion en lugar de ValueError, rechaza tipos no numéricos, bool y enteros desbordados, y añade anotaciones de tipo completas (#1995).
- fix(diseno_vial): validar entradas y resultados de la herramienta con ErrorValidacion, completar tipos y mostrar errores descriptivos en la interfaz (#1944).
- refactor(area_seccion): validación de parámetros numéricos finitos y positivos, control de desbordamientos mediante ErrorValidacion y anotaciones de tipo completas (#1935).
- chore(core): documentar y tipar componentes en registry (#1921)
- chore(dev): objetivos de calidad del Makefile alineados con CI y limpieza portátil y segura con `scripts/clean.py` (#1899)
- refactor(linear_solver): solve_linear_2x2 rechaza con ErrorValidacion valores no numéricos, bool y determinantes o resultados no finitos (#1929).
- refactor(herramienta_columna_pandeo): la herramienta valida los campos con ErrorValidacion y rechaza cero, NaN e infinito antes de calcular (#1942).
- refactor(divisor_tension): entradas positivas y finitas mediante ErrorValidacion, tipos completos y cálculo estable en valores extremos (#1957).
- fix(divisor_tension): unificar la validación de resistencias y el cálculo estable en la interfaz y el núcleo; mostrar resultados grandes en notación científica (#2525).
- refactor(electricidad): validación mediante ErrorValidacion (reemplaza TypeError y ValueError), control de desbordamiento y anotaciones de tipo completas en potencia_electrica (#1969).
- refactor(resistencia_paralelo): validación de lista, tipos numéricos, NaN, infinitos y límites de dominio mediante ErrorValidacion y anotaciones de tipo completas (#1971).
- refactor(herramienta_combinacion_cargas): la herramienta valida las cargas con ErrorValidacion y muestra el error en la etiqueta del resultado en lugar de dejar escapar la excepción (#1943).
- refactor(diseno_vial): validación de valores finitos y resultados con ErrorValidacion; ErrorDisenoVial pasa a ser ErrorValidacion (#1940).
- refactor(deflexion_viga): calcular_deflexion_max valida reales finitos con ErrorValidacion y rechaza bool, texto, NaN e infinito (#1939).
- refactor(circuitos_rc_rl): validación de parámetros numéricos mediante ErrorValidacion y anotaciones de tipo completas (#1955).
- refactor(momento_flector): las entradas inválidas de calcular_momento_max y calcular_momento_maximo lanzan ErrorValidacion; se añade regresión de ambos contratos (#1945).
- refactor(volumen_excavacion): validación de dimensiones finitas y positivas mediante ErrorValidacion y anotaciones de tipo completas (#1951).
- refactor(electricidad): validación mediante ErrorValidacion (reemplaza TypeError y ValueError) y anotaciones de tipo completas en electricidad/divisor_tension (#1968).
- refactor(electrica): validación defensiva y anotaciones de tipo completas en herramienta_circuitos_rc_rl (#1958).
- refactor(terreno): validación de áreas no negativas y longitud positiva mediante ErrorValidacion y anotaciones de tipo completas (#1949).
- refactor(geometria): validación numérica y anotaciones de tipo en centroide_triangulo (#1977).
- refactor(geometria): validación de dimensiones finitas y positivas mediante ErrorValidacion y anotaciones de tipo completas en calculo_area (#1976).
- chore(utils): documentación y anotaciones de tipos en logging_config (#2048).
- refactor(ley_ohm): validación de tipos numéricos, NaN, infinitos y desbordamiento de resultados mediante ErrorValidacion y anotaciones de tipo completas (#1964).
- chore(changelog): actualización de módulos documentados en desarrollo
- refactor(rigidez_axial): validaciones tipadas mediante ErrorValidacion y detección de resultados no representables conservando E*A/L (#1948).
- refactor(validation): normalización de validaciones numéricas, valores no finitos y contratos de entrada en módulos de cálculo
- refactor(matrix): validación de matrices nulas o irregulares y escalares no finitos en operaciones matriciales (#1930).
- refactor(typing): corrección de anotaciones, valores opcionales, parámetros y retornos para validar el paquete con mypy
- refactor(resolucion_triangulos): validación de lados y ángulos finitos mediante ErrorValidacion y tipos de retorno completos (#1986).
- refactor(herramienta_resolucion_triangulos): validación de entradas numéricas y finitas, lados positivos y ángulos interiores válidos mediante ErrorValidacion, con anotaciones de tipo completas y pruebas de interfaz ampliadas (#1983).
- refactor(packaging): consolidación del namespace `chuspacalc` manteniendo el shim de compatibilidad `escuadra`
- refactor(geometria): validación de dimensiones numéricas, control de desbordamientos mediante ErrorValidacion y anotaciones de tipo completas en volumen (#1988).
- refactor(coordenadas): validación de coordenadas finitas, radio polar y límites numéricos mediante ErrorValidacion (#1978).
- chore(dependencies): incorporación de `pytest-qt` a las dependencias de desarrollo utilizadas por la suite y CI
- chore(quality): normalización selectiva del código y las pruebas para Ruff y Black
- fix(correccion_fp): validación numérica y tipos completos, con cálculo estable para factores de potencia pequeños, cercanos y operaciones intermedias subnormales (#1956).
- chore(ui): captura segura de errores y comentarios descriptivos en `progress` (#2042)
- chore(ui): normalización de señales y captura segura de errores en `ventana_principal` (#2043)
- refactor(csv_parser): validación de rutas y opciones de lectura, con detección de CSV malformado y compatibilidad con Latin-1 (#1923).
- chore(core): agregados docstrings y type hints en la clase base `Herramienta` (#1919)
- chore(core): agregados docstrings y type hints en el despachador `dispatcher` (#1917)
- chore(ui): normalización de señales y slots y captura segura de errores en `widget_herramienta` (#2044)
- test(chuspacalc): migrar imports históricos a chuspacalc en test_correccion_fp.py (#1873)
- refactor(transformaciones): validación de parámetros numéricos finitos, detección de resultados desbordados mediante ErrorValidacion y anotaciones de tipo completas (#1987).
- refactor(exportador_latex): validación de mapeos, claves, valores, resultados y fórmulas mediante ErrorValidacion, rechazo de valores nulos, booleanos y números no finitos, y anotaciones de tipo completas (#1925).
- refactor(herramienta_transformaciones): validación de parámetros numéricos finitos y rangos permitidos, captura de ErrorValidacion en la interfaz y rechazo de resultados no finitos con anotaciones de tipo completas (#1984).
- refactor(exportador_markdown): validación de entradas nulas, tipos y dimensiones de tablas mediante ErrorValidacion, conservando el escape de celdas (#1926).
- chore(ui): normalización de señales y captura segura de errores en `dialogo_acerca_de` (#2036)
- chore(ui): normalización de señales y captura segura de errores en `cargador_herramienta`, mostrando un widget informativo cuando falla la carga de una herramienta (#2034)
- refactor(herramienta_financiera): validación de capital, tasa y períodos mediante ErrorValidacion, con tope de períodos y anotaciones de tipo completas (#2005).
- refactor(calculadora_cientifica): validación de expresión y modo angular, errores de dominio de funciones mediante ErrorValidacion y anotaciones de tipo completas (#2003).
- chore(converter): documentación de módulo y docstrings en formato estándar con Args y Returns, y corrección del ejemplo de celsius_to_fahrenheit (#2046).
- chore(ui): normalización de señales y captura segura de errores en `dialogo_comparar_historial` (#2037)
- refactor(geometria): validar parámetros numéricos y tipado en diagonal_rectangulo (#1979).
- refactor(conversor_angulo): validación de valor y unidades mediante ErrorValidacion, rechazo de booleanos, texto y valores no finitos, detección de resultados desbordados y anotaciones de tipo completas (#1991).
- fix(numeros_complejos): división estable de operandos finitos extremos, conservando por separado cada componente representable y las validaciones existentes (#2009).
- refactor(conversor_longitud): validación de valor y unidades mediante ErrorValidacion, rechazo de booleanos, texto y valores no finitos, y TypedDict preciso para el retorno (#1993).
- refactor(conversor_temperatura): validación de tipos numéricos, NaN e infinitos mediante ErrorValidacion y anotaciones de tipo completas (#1997).
- refactor(matematicas): validar parámetros numéricos y tipado en conversor_energia (#1992).
- refactor(conversor_velocidad): validación de tipos numéricos, NaN, infinitos y unidades mediante ErrorValidacion y anotaciones de tipo completas (#1998).
- refactor(carga_distribuida): validación de tipos numéricos, NaN e infinitos mediante ErrorValidacion y anotaciones de tipo completas (#1936).
- refactor(sistemas): validación de parámetros con `ErrorValidacion` y type hints completos en `tabla_ascii` (#2031)
- chore(ui): las subclases de `ErrorValidacion` (p. ej. `ErrorCIDR`) muestran el mensaje de validación en `mensajes` y se documentan sus funciones (#2039)
- refactor(potencias_raices): validación de valores finitos, booleanos, desbordes, cero con exponente negativo, raíz par negativa y bases logarítmicas inválidas mediante ErrorValidacion y anotaciones de tipo completas (#2011).
- chore(ui): panel_estadisticas_uso captura ErrorValidacion al actualizar estadísticas y muestra el mensaje en la interfaz (#2040)
- chore(ui): panel_historial captura ErrorValidacion al consultar y editar el historial y muestra el mensaje en la interfaz (#2041).
- refactor(electrica): la herramienta de Ley de Ohm valida con ErrorValidacion valores NaN, infinitos, divisores en cero y desbordes, y completa sus type hints (#1962)
- refactor(herramienta_potencia_trifasica): validación de voltaje y corriente positivos y finitos, factor de potencia dentro del rango [0, 1], rechazo de entradas inválidas y resultados no finitos mediante ErrorValidacion, y anotaciones de tipo completas (#1963).
- refactor(punto_equilibrio): validación de costos y precios mediante ErrorValidacion, rechazo de booleanos, texto y valores no finitos, detección de márgenes y resultados desbordados, y anotaciones de tipo completas (#1989).
- refactor(herramienta_conversion_unidades): validación de valores, categorías y unidades mediante ErrorValidacion, rechazo de booleanos, texto y valores no finitos, cero absoluto, detección de resultados desbordados y anotaciones de tipo completas (#2004).
- refactor(sistemas_lineales): validación de parámetros numéricos finitos, captura de errores de cálculo mediante ErrorValidacion y anotaciones de tipo completas en la herramienta de sistemas lineales (#2007).
- refactor(exportador_json): validación de tipos de entrada y de la ruta, detección de datos no serializables sin dejar archivos a medias y propagación de ErrorValidacion con anotaciones de tipo completas (#1924).
- refactor(numeros_primos): es_numero_primo lanza ErrorValidacion ante valores no enteros, booleanos, NaN o infinitos y completa sus anotaciones de tipo (#2010).
- refactor(progresion_aritmetica): validación de posición, operandos y resultado finitos mediante ErrorValidacion y tipos de retorno completos (#2012).
- fix(trigonometria): rechazo de booleanos mediante ErrorValidacion en seno, coseno, tangente y arcofunciones, con prueba de regresión (#2013).
- refactor(numeros_complejos): validación de operandos complejos finitos, control de desbordes y divisiones por cero mediante ErrorValidacion y anotaciones de tipo completas en el módulo de números complejos (#2006).
- refactor(financiera): validación de parámetros numéricos finitos, control de desbordes y divisiones por cero mediante ErrorValidacion y anotaciones de tipo completas en el módulo de matemática financiera (#2002).
- refactor(reacciones_carga_distribuida): validación de tipos numéricos, NaN, infinitos y resultados desbordados mediante ErrorValidacion y anotaciones de tipo completas (#1946).
- refactor(esfuerzo_axial): validación de fuerza y área finitas mediante ErrorValidacion y anotaciones de tipo completas (#1941).
- refactor(reacciones_viga): validación de carga y longitud positivas mediante ErrorValidacion y anotaciones de tipo completas (#1947).
- refactor(combinacion_cargas): validación de cargas, factores y viento finitos mediante ErrorValidacion y anotaciones de tipo completas (#1938).
- refactor(potencia): validación de tipos numéricos, NaN, infinitos y desbordamiento de resultados mediante ErrorValidacion y anotaciones de tipo completas (#1965).
- refactor(mecanica): calcular_densidad lanza ErrorValidacion ante datos inválidos o un resultado no finito y agrega type hints (#2014).
- refactor(topografia): calcular_desnivel lanza ErrorValidacion ante datos inválidos o un resultado no finito y agrega type hints (#2032).
- refactor(fisica): validar parametros con ErrorValidacion y agregar tipado en energia_cinetica (#1973)
- refactor(fisica): validar parametros con ErrorValidacion y agregar tipado en presion_hidrostatica (#1974)
- refactor(matematicas): validar datos con ErrorValidacion y agregar tipado en estadisticas (#2001)
- refactor(plantilla_exportacion): validación de formato, campos e incluir_pasos mediante ErrorValidacion, actualización atómica que solo modifica opciones válidas y anotaciones de tipo completas (#1927).
- refactor(columna_pandeo): errores de entrada y dominio de `calcular_carga_critica_euler` mediante ErrorValidacion, con rechazo de booleanos, texto, valores no finitos y enteros desbordados (#1937).
- refactor(potencia_trifasica): validación de tipos numéricos, NaN, infinitos y rangos mediante ErrorValidacion; los tipos inválidos ya no lanzan TypeError (#1966).
- refactor(karnaugh): validación de tipos de entrada, número de variables y valores de la tabla de verdad mediante ErrorValidacion, conservando los mensajes existentes (#2030).
- refactor(reactancia_capacitiva): las entradas inválidas, no finitas o fuera de dominio lanzan ErrorValidacion (antes TypeError o ValueError) y se agregan anotaciones de tipo completas (#1970).
- chore(constructor_menu): el menú se limpia antes de reconstruirse para no duplicar acciones y los errores al seleccionar una herramienta se muestran en un cuadro de diálogo; se aplica Black (#2035).
- chore(dialogo_preview_exportacion): el diálogo se abre aunque falle la vista previa, los errores al generarla, alternar o copiar se muestran en un aviso, los botones pasan a ser atributos y se aplica Black (#2038).
- refactor(transformadores): validación de voltajes y potencia positivos mediante ErrorValidacion y anotaciones de tipo completas (#1967).
- refactor(herramienta_divisor_tension): validación de tipos numéricos, NaN, infinitos y resultados desbordados mediante ErrorValidacion y anotaciones de tipo completas (#1961).
- refactor(herramienta_karnaugh): validación del número de variables y de los minterms mediante ErrorValidacion en lugar de ignorar en silencio los valores fuera de rango, con anotaciones de tipo completas (#2027).
- refactor(minimo_comun_multiplo): validación de argumentos enteros (rechazo de bool, float, NaN, infinitos y tipos no numéricos) mediante ErrorValidacion y anotaciones de tipo completas (#2008).
- refactor(rango_estadistico): validación de listas, elementos no numéricos, NaN, infinitos y resultados desbordados mediante ErrorValidacion y anotaciones de tipo completas (#1972).
- refactor(figuras_compuestas): validación de parámetros numéricos finitos y positivos mediante ErrorValidacion y anotaciones de tipo completas en herramienta_figuras_compuestas (#1982).
- refactor(caida_tension): validar tipos, rangos y valores no finitos mediante ErrorValidacion y controlar desbordamientos numéricos (#1953).

### Security
- security(evaluators): sustitución de evaluación dinámica insegura por evaluadores matemáticos y lógicos con listas blancas y límites de complejidad
- security(inputs): endurecimiento de validaciones de expresiones, exponentes, resultados no finitos y datos suministrados por el usuario

### Fixed
- fix(changelog): corrección de entradas faltantes del sprint actual
- chore(lint): limpieza de espacios en blanco y newlines finales (ruff W293/W292)
- fix(herramienta_resolucion_triangulos): herramienta registrada en Geometría en lugar de Matemáticas y documentada
- fix(civil): restauración de los contratos compatibles de cálculo de momento flector y corrección de validaciones estructurales
- fix(calculations): corrección de contratos y casos límite en cálculos civiles, eléctricos, geométricos, matemáticos y de sistemas
- fix(tests): corrección de la colección de pytest y adición de pruebas de regresión para seguridad, tipado, compatibilidad y módulos integrados
- fix(packaging): inclusión de módulos descubiertos dinámicamente y de los módulos estudiantiles conservados bajo el namespace histórico
- fix(pyinstaller): exclusión selectiva de bibliotecas ICU incompatibles procedentes de `OpenAI.CodexPrimaryRuntime` al construir el ejecutable Qt
- fix(utils): `validar_numero` rechaza `nan`, `inf` y `-inf` y se agregan pruebas de IO Unicode y de portapapeles con aislamiento de `QApplication` (#2045).

## [0.1.0] - 2026-04-19

### Agregado
- Inicio del proyecto
- Creación del repositorio
