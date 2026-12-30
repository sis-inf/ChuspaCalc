# Protocolo de pruebas de usabilidad Think-Aloud y SUS de ChuspaCalc

> **Issue:** #2413 · **Alcance:** interfaz gráfica de ChuspaCalc (`src/chuspacalc/ui/` y las herramientas de `src/chuspacalc/modulos/`)

## 1. Objetivo y método

Este documento es un protocolo reproducible para conducir sesiones de prueba de usabilidad con estudiantes y cuantificar su percepción de uso. Combina tres elementos:

- **Think-Aloud (pensar en voz alta):** la persona participante realiza 5 tareas diciendo en voz alta lo que piensa, espera y no entiende. La persona moderadora observa y no ayuda.
- **Métricas de desempeño:** éxito, tiempo y errores en cada tarea.
- **Cuestionario SUS** (System Usability Scale): 10 preguntas al final, con una puntuación de 0 a 100.

Complementa la [evaluación heurística de Nielsen](evaluacion-heuristica-nielsen.md), que se hizo inspeccionando el código sin usuarios: este protocolo permite comprobar con personas reales los problemas que aquella evaluación estimó.

Este archivo contiene el protocolo y las plantillas. Las secciones 8 y 9 están vacías a propósito: se llenan con sesiones reales.

## 2. Preparación

### 2.1 Participantes

- 5 estudiantes por ronda (Nielsen recomienda rondas pequeñas de unas 5 personas).
- Que no hayan usado ChuspaCalc antes y que no participen en su desarrollo.
- Registrar solo un código (P01, P02, ...), la carrera y el semestre. No se registran nombres.
- Si no se consiguen 5 personas, anotar el número real en el informe como limitación.

### 2.2 Roles

- **Moderador o moderadora:** conduce la sesión, lee las tareas, cronometra y no ayuda.
- **Anotador o anotadora (opcional):** registra errores, dudas y frases textuales. Si solo hay una persona, grabar la sesión con permiso de quien participa.

### 2.3 Materiales y entorno

- Computadora con ChuspaCalc instalado según la [guía de instalación y primer inicio](../usuario/01-instalacion-y-primer-inicio/README.md). Todas las sesiones usan la misma máquina y la misma versión; anotar la versión o el commit.
- Cronómetro, hoja de consentimiento (sección 3), hoja de tareas (sección 5), cuestionario SUS (sección 7) y plantilla de registro (sección 8).
- Bloc de notas abierto y vacío (se usa en la tarea T2).
- Antes de cada sesión: cerrar otras aplicaciones y dejar ChuspaCalc recién abierto en la ventana principal.

### 2.3.1 Prueba piloto del moderador

Antes de la primera sesión, el moderador realiza las 5 tareas de la sección 5 por su cuenta y comprueba que cada resultado esperado coincide con lo que muestra la aplicación (por ejemplo, el formato exacto del número). Si una tarea no se puede completar con la versión probada, se reemplaza por otra equivalente y se anota en el informe.

## 3. Consentimiento informado (breve)

Texto para leer en voz alta (1 minuto):

> Gracias por participar. Estamos evaluando el programa ChuspaCalc, no a ti: si algo te resulta difícil, es un problema del programa, y eso es justo lo que queremos descubrir. La sesión dura unos 30 minutos. Te pediré que hagas 5 tareas pensando en voz alta y que luego respondas un cuestionario de 10 preguntas. Tu participación es voluntaria y puedes parar en cualquier momento, sin dar explicaciones y sin ninguna consecuencia. No anotaremos tu nombre: tus datos se guardan con un código, por ejemplo P01. Solo grabaremos la pantalla o el audio si lo autorizas. Los resultados se usan para mejorar ChuspaCalc y se presentan de forma agrupada.

Hoja de consentimiento:

- [ ] He entendido lo anterior y acepto participar.
- [ ] Autorizo grabar la pantalla (opcional).
- [ ] Autorizo grabar el audio (opcional).

Código del participante: ______ Fecha: ______ Iniciales: ______

## 4. Guía del moderador (Think-Aloud)

### 4.1 Apertura (3 minutos)

1. Dar la bienvenida, leer el texto de consentimiento y recoger la hoja firmada.
2. Explicar el método: «Te voy a pedir que digas en voz alta todo lo que pienses mientras usas el programa: qué buscas, qué esperas que pase y qué no entiendes. No hay respuestas correctas ni incorrectas».
3. Aclarar que el moderador no podrá responder preguntas sobre cómo usar el programa durante las tareas, y que eso es parte del método.

### 4.2 Calentamiento (2 minutos)

Pedir: «Imagina que quieres sumar 15 y 27 con la calculadora de tu teléfono. Hazlo y dime en voz alta lo que piensas». Si la persona se queda en silencio, recordarle que piense en voz alta. No se cronometra.

### 4.3 Durante las tareas

**Hacer:**

- Entregar la tarea por escrito y leerla tal cual está en la sección 5.
- Iniciar el cronómetro cuando la persona empiece, y detenerlo cuando diga que terminó o se alcance el límite de tiempo.
- Registrar errores, vacilaciones, ayudas dadas y frases textuales.
- Mantener silencio y una actitud neutra.

**No hacer:**

- No explicar la interfaz ni decir dónde hacer clic.
- No confirmar si lo que hace es correcto o incorrecto.
- No defender el diseño ni justificar el programa.
- No reaccionar con gestos o suspiros.

### 4.4 Frases neutras

| Situación | Qué decir |
|---|---|
| Silencio de más de 10 segundos | «¿Qué estás pensando ahora?» |
| Pregunta «¿esto está bien?» | «¿Qué esperabas que pasara?» |
| Pregunta «¿cómo se hace?» | «¿Qué intentarías si estuvieras solo o sola?» |
| Muestra frustración | «Cuéntame qué te está resultando difícil.» |
| Dice que terminó | «¿Cómo sabes que terminaste?» |

### 4.5 Ayudas escalonadas

No se dan instrucciones paso a paso. Solo si la persona lleva 60 segundos bloqueada o pide rendirse, se usa una ayuda y se registra su nivel:

| Nivel | Ayuda | Efecto en el éxito |
|---|---|---|
| 0 | Ninguna | Éxito completo (1) |
| 1 | Repetir la tarea con otras palabras | Con ayuda (0,5) |
| 2 | Pista general sin nombrar botones ni menús, por ejemplo «piensa en qué tipo de cálculo es» | Con ayuda (0,5) |
| 3 | Nombrar el menú o la pantalla donde está la herramienta (no el paso a seguir) | Con ayuda (0,5) |

Si con el nivel 3 sigue sin lograrlo hasta el límite de tiempo, la tarea se marca como fracaso (0).

### 4.6 Cierre (5 minutos)

1. Preguntar: «¿Qué fue lo más difícil?», «¿Qué fue lo más fácil?» y «¿Qué cambiarías?». Anotar las respuestas.
2. Entregar el cuestionario SUS (sección 7).
3. Agradecer y recordar que los datos son anónimos.

## 5. Tareas

Las 5 tareas se hacen en este orden, con ChuspaCalc recién abierto. Se entregan por escrito, una por hoja, y se leen en voz alta. La columna del resultado esperado es solo para el moderador: no se muestra a la persona participante.

| ID | Lo que se le lee a la persona participante | Resultado esperado (solo moderador) | Límite |
|---|---|---|---|
| T1 | «Tienes un circuito con una fuente de 12 V y una resistencia de 4 Ω. Usa ChuspaCalc para saber qué corriente circula.» | Corriente de 3 A (V/R). Herramienta Ley de Ohm, carrera Eléctrica. Si la herramienta muestra la potencia, debe ser 36 W. | 180 s |
| T2 | «Lleva el valor de la corriente a otro programa. El Bloc de notas ya está abierto. Hazlo sin escribir el valor a mano.» | El Bloc de notas contiene el valor de la corriente. La herramienta de T1 debe seguir abierta con el resultado. | 120 s |
| T3 | «Usa ChuspaCalc para escribir el número -5 en complemento a 2 con 8 bits.» | 11111011. Herramienta Complemento a 2, carrera Sistemas. | 180 s |
| T4 | «Intenta escribir el número 9 en complemento a 2 con 4 bits. Si no se puede, explica por qué y qué otro número cercano sí podrías usar.» | La herramienta rechaza el 9: con 4 bits el rango es de -8 a 7 y muestra el mensaje «El número debe estar entre -8 y 7.». Éxito si la persona explica que está fuera de rango y propone un valor válido (por ejemplo 7, que da 0111). | 240 s |
| T5 | «Abre la herramienta Divisor de tensión.» | La herramienta Divisor de tensión queda visible en la ventana. Antes de la tarea, cerrar la herramienta abierta. | 120 s |

Notas para el moderador:

- Los resultados de T1, T3 y T4 salen de las fórmulas y de las pruebas existentes de las herramientas; confirmarlos en la prueba piloto (sección 2.3.1).
- La ruta para llegar a cada herramienta se hace desde los menús de la ventana principal. La persona debe descubrirla sola; la ruta no se dicta.
- No se incluyen tareas del historial ni de la exportación: la evaluación heurística de Nielsen indica que no tienen un punto de entrada visible desde la ventana principal.

## 6. Métricas

Para cada tarea y cada participante se registran tres métricas:

| Métrica | Definición | Cómo se registra |
|---|---|---|
| **Éxito** | 1 = completada sin ayuda, 0,5 = completada con ayuda (nivel 1 a 3), 0 = fracaso o abandono | Según el resultado esperado de la sección 5 |
| **Tiempo** | Segundos desde que la persona empieza hasta que termina o se llega al límite | Cronómetro |
| **Errores** | Cantidad de acciones que alejan de la meta (clic en una opción equivocada, dato mal ingresado) más los mensajes de error que muestre el programa | Observación y anotaciones |

Métricas agregadas por tarea (se calculan en el informe):

- **Tasa de éxito** = suma de los valores de éxito de todas las personas / número de personas.
- **Tasa de éxito sin ayuda** = personas con éxito 1 / número de personas.
- **Tiempo mediano** = mediana de los tiempos de las personas que completaron la tarea sin ayuda. Con grupos tan pequeños se usa la mediana y no la media.
- **Errores promedio** = suma de errores / número de personas.

## 7. Cuestionario SUS

### 7.1 Instrucciones para la persona participante

Indica qué tan de acuerdo estás con cada afirmación, sobre ChuspaCalc, con una escala de 1 a 5: **1 = totalmente en desacuerdo** y **5 = totalmente de acuerdo**. Responde con lo primero que pienses y no dejes ninguna sin responder.

### 7.2 Los 10 ítems

| N.º | Afirmación | Respuesta (1 a 5) |
|---|---|---|
| 1 | Creo que me gustaría usar este sistema con frecuencia. | |
| 2 | Encontré el sistema innecesariamente complejo. | |
| 3 | Pensé que el sistema era fácil de usar. | |
| 4 | Creo que necesitaría el apoyo de un técnico para poder utilizar este sistema. | |
| 5 | Encontré que las diversas funciones del sistema estaban bien integradas. | |
| 6 | Pensé que había demasiada inconsistencia en este sistema. | |
| 7 | Imagino que la mayoría de las personas aprenderían a usar este sistema muy rápidamente. | |
| 8 | Encontré el sistema muy incómodo de usar. | |
| 9 | Me sentí muy seguro o segura al usar el sistema. | |
| 10 | Necesité aprender muchas cosas antes de poder empezar a usar este sistema. | |

### 7.3 Fórmula de puntuación (0 a 100)

1. Para los ítems **impares** (1, 3, 5, 7 y 9): contribución = respuesta - 1.
2. Para los ítems **pares** (2, 4, 6, 8 y 10): contribución = 5 - respuesta.
3. Se suman las 10 contribuciones (el máximo es 40).
4. **Puntuación SUS = suma de las contribuciones × 2,5**.

Ejemplo: con las respuestas 4, 2, 4, 2, 4, 2, 4, 2, 4, 2, cada ítem contribuye 3, la suma es 30 y la puntuación SUS es 30 × 2,5 = **75**.

Cómo interpretarla:

- La puntuación **no es un porcentaje**: va de 0 a 100 en saltos de 2,5.
- Como referencia orientativa, la literatura suele citar un promedio cercano a 68. Con 5 personas, el resultado es indicativo y no concluyente.
- Se reporta el promedio, el mínimo y el máximo del grupo.

## 8. Plantilla de registro de sesión (vacía)

Copiar esta sección una vez por participante.

**Datos de la sesión**

| Campo | Valor |
|---|---|
| Código del participante | |
| Fecha y hora | |
| Moderador | |
| Anotador | |
| Carrera y semestre | |
| Versión o commit de ChuspaCalc | |
| Sistema operativo | |
| Consentimiento firmado | Sí / No |
| Grabación autorizada | Pantalla: Sí / No · Audio: Sí / No |

**Registro por tarea**

| Tarea | Éxito (1 / 0,5 / 0) | Nivel de ayuda (0 a 3) | Tiempo (s) | Errores | Observaciones y frases textuales |
|---|---|---|---|---|---|
| T1 | | | | | |
| T2 | | | | | |
| T3 | | | | | |
| T4 | | | | | |
| T5 | | | | | |

**Respuestas SUS**

| Ítem | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Respuesta (1 a 5) | | | | | | | | | | |
| Contribución | | | | | | | | | | |

Suma de contribuciones: ______ · **Puntuación SUS** (suma × 2,5): ______

**Comentarios finales**

- Lo más difícil:
- Lo más fácil:
- Qué cambiaría:

**Problemas detectados en la sesión**

| N.º | Descripción | Tarea | Severidad (0 a 4) |
|---|---|---|---|
| | | | |

## 9. Plantilla de informe (vacía)

### 9.1 Resumen

(Qué se evaluó, cuántas personas participaron, la puntuación SUS promedio y los 3 problemas más importantes.)

### 9.2 Método

| Campo | Valor |
|---|---|
| Fechas de las sesiones | |
| Número de participantes | |
| Perfil de los participantes | |
| Versión o commit de ChuspaCalc | |
| Cambios respecto al protocolo | |

### 9.3 Resultados por tarea

| Tarea | Tasa de éxito | Tasa de éxito sin ayuda | Tiempo mediano (s) | Errores promedio |
|---|---|---|---|---|
| T1 | | | | |
| T2 | | | | |
| T3 | | | | |
| T4 | | | | |
| T5 | | | | |

### 9.4 Resultados SUS

| Participante | Puntuación SUS |
|---|---|
| P01 | |
| P02 | |
| P03 | |
| P04 | |
| P05 | |
| **Promedio / mínimo / máximo** | |

### 9.5 Hallazgos priorizados

La severidad usa la escala de Nielsen de la [evaluación heurística](evaluacion-heuristica-nielsen.md): 0 = no es un problema, 1 = cosmético, 2 = menor, 3 = mayor, 4 = catastrófico.

| N.º | Hallazgo | Evidencia (tarea y participantes) | Severidad (0 a 4) | Recomendación |
|---|---|---|---|---|
| | | | | |

### 9.6 Comparación con la evaluación heurística

(Qué problemas estimados en la evaluación heurística se confirmaron, cuáles no se observaron y cuáles son nuevos.)

### 9.7 Limitaciones

(Tamaño de la muestra, perfil de los participantes, tareas que se cambiaron, errores del moderador.)

### 9.8 Próximos pasos

(Cambios propuestos, quién los atiende y cuándo se repite la prueba.)

## 10. Referencias

- Brooke, J. (1996). «SUS: a quick and dirty usability scale». En *Usability Evaluation in Industry*. Taylor & Francis.
- Nielsen, J. (1993). *Usability Engineering*. Academic Press.
