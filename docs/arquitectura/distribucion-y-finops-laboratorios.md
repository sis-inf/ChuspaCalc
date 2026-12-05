# Distribución y FinOps de ChuspaCalc en laboratorios universitarios
# Distribución y FinOps de ChuspaCalc en laboratorios universitarios

## Alcance

Este documento compara tres modelos para desplegar ChuspaCalc en laboratorios de ingeniería:

1. Ejecutable local generado con PyInstaller en cada PC.
2. Entorno virtualizado o VDI administrado por la universidad.
3. Contenedor o servicio web accesible desde navegadores.

Las estimaciones son referenciales y deben ajustarse a precios locales, licencias de la universidad y cantidad real de equipos. Se considera un laboratorio de **60 estudiantes simultáneos** durante un semestre de **16 semanas**.

## Supuestos de la estimación

- Cada ejecución usa aproximadamente 2 GB de RAM y 500 MB de almacenamiento.
- El costo de soporte técnico se estima en 25 USD/hora.
- El consumo eléctrico se estima en 0,15 USD/kWh.
- Un PC de laboratorio consume 100 W en promedio durante el uso.
- Un servidor VDI usa 400 W por estación virtual y 1 TB de almacenamiento compartido.
- El costo de nube se usa únicamente como referencia. Las universidades pueden reducirlo con infraestructura propia o convenios académicos.

## Modelo 1: ejecutable local PyInstaller

ChuspaCalc se empaqueta como ejecutable independiente mediante PyInstaller y se instala en los equipos del laboratorio o en una unidad compartida.

### Recursos y costos estimados

| Concepto | Estimación |
|---|---:|
| Hardware por PC | 8 GB RAM, 250 GB SSD, CPU de 4 núcleos |
| Almacenamiento por equipo | 500 MB |
| Costo de empaquetado y publicación | 4 horas × 25 USD = 100 USD/semestre |
| Actualización de 60 equipos | 12 horas × 25 USD = 300 USD/semestre |
| Soporte técnico | 8 horas × 25 USD = 200 USD/semestre |
| Consumo eléctrico estimado | 60 × 100 W × 16 × 3 h = 288 kWh; 43,20 USD/semestre |
| **Costo operativo anualizado** | **aproximadamente 643 USD por semestre** |

### Ventajas

- Funciona sin conexión a Internet.
- Los datos pueden procesarse íntegramente en el equipo local.
- No exige mantener servidores ni servicios web.
- La experiencia es similar a una aplicación de escritorio.
- El costo adicional por estudiante es bajo.

### Desventajas

- PyInstaller no realiza compilación cruzada.
- Cada sistema operativo necesita un ejecutable construido específicamente.
- Actualizar todos los equipos puede consumir mucho tiempo.
- Mantener antivirus, permisos y configuraciones requiere soporte local.
- El hardware y el almacenamiento quedan bajo responsabilidad del laboratorio.
- Los resultados pueden variar si las versiones instaladas no están sincronizadas.

## Modelo 2: entorno virtualizado o VDI

ChuspaCalc se instala una sola vez dentro de escritorios virtuales. Los estudiantes acceden mediante un cliente remoto o una aplicación publicada.

### Recursos y costos estimados

| Concepto | Estimación |
|---|---:|
| Escritorios virtuales | 60 sesiones pico |
| Recursos por sesión | 2 vCPU, 4 GB RAM, 15 GB de almacenamiento |
| Recursos totales pico | 120 vCPU, 240 GB RAM, 900 GB temporales |
| Servidor o infraestructura compartida | 2 servidores de 64 GB a 128 GB RAM |
| Almacenamiento compartido | 1 TB |
| Administración mensual estimada | 12 horas × 25 USD/mes × 4 meses = 1.200 USD/semestre |
| Consumo eléctrico estimado | 60 × 400 W × 16 × 3 h = 1.152 kWh; 172,80 USD/semestre |
| Licencias o plataforma | 600 USD/semestre como estimación central |
| **Costo operativo anualizado** | **aproximadamente 1.973 USD por semestre** |

### Ventajas

- Instalación y actualizaciones centralizadas.
- Todos los usuarios ejecutan una configuración uniforme.
- Accesible desde equipos livianos.
- Permite aplicar políticas de seguridad y control de sesiones.
- Facilita recuperación ante fallos o actualizaciones incorrectas.

### Desventajas

- Depende de conectividad LAN o Internet de alta disponibilidad.
- Suele requerir licencias adicionales para VDI o hipervisor.
- Su administración tiene mayor costo.
- Introduce latencia gráfica y puede saturar el servidor en horas pico.
- Las fallas de red o del servidor afectan a todos los usuarios.
- Consume más recursos de cómputo por sesión que la ejecución local.

## Modelo 3: contenedor o servicio web

ChuspaCalc se despliega como contenedor o aplicación web detrás de un proxy inverso. Los estudiantes acceden desde un navegador.

### Recursos y costos estimados

| Concepto | Estimación |
|---|---:|
| Instancias para 60 usuarios concurrentes | 4 vCPU, 8 GB RAM |
| Almacenamiento | 100 GB |
| Tráfico | aproximadamente 100 GB/mes |
| Administración mensual estimada | 8 horas × 25 USD/mes × 4 meses = 800 USD/semestre |
| Infraestructura propia o académica | 40 USD/mes × 4 meses = 160 USD/semestre |
| Infraestructura de nube de referencia | 120 USD/mes × 4 meses = 480 USD/semestre |
| Respaldo y observabilidad | 100 USD/semestre |
| **Costo operativo anualizado** | **aproximadamente 1.060 USD por semestre en infraestructura propia** |
| **Costo operativo anualizado** | **aproximadamente 1.380 USD por semestre en nube** |

### Ventajas

- Versión única accesible desde cualquier navegador moderno.
- Actualización central y despliegue reproducible.
- Bajo requisito de hardware en el equipo del estudiante.
- Permite escalado horizontal si la demanda aumenta.
- Facilita registro de errores y monitoreo.

### Desventajas

- Requiere Internet o acceso a la red interna.
- No ofrece soporte offline completo.
- Puede requerir un backend, autenticación y persistencia.
- Introduce riesgos de seguridad y privacidad si existen datos sensibles.
- La adaptación de PySide6 desde escritorio a web puede ser significativa.
- El costo operativo depende de disponibilidad, dominio, certificados y respaldo.

## Comparación general

| Criterio | PyInstaller local | VDI universitario | Contenedor o web |
|---|---|---|---|
| Hardware requerido en el PC | Alto: 8 GB RAM y CPU moderna | Bajo o medio: navegador/cliente ligero | Bajo: navegador moderno |
| Hardware central | Ninguno adicional | 120 vCPU y 240 GB RAM pico | 4 vCPU y 8 GB RAM |
| Almacenamiento distribuido | 500 MB por equipo | 900 GB pico | 100 GB central |
| Actualización | Individual o masiva | Centralizada | Centralizada |
| Costos estimados por semestre | 643 USD | 1.973 USD | 1.060 USD propio / 1.380 USD nube |
| Mantenimiento por semestre | Alto | Medio-alto | Medio |
| Soporte offline | Completo | Sin soporte offline | Sin soporte offline |
| Complejidad operativa | Media | Alta | Alta |
| Dependencia de red | Baja | Alta | Alta |
| Escalabilidad | Baja | Media | Alta |
| Uniformidad de versiones | Baja | Alta | Alta |
| Adecuación inicial | Alta | Media | Baja-media |

## Tabla de ventajas y desventajas

| Modelo | Ventajas | Desventajas |
|---|---|---|
| Ejecutable local PyInstaller | Sin Internet, bajo costo, datos locales, despliegue simple | Compilación por plataforma, actualización distribuida, soporte en cada PC |
| VDI universitario | Configuración central, buena uniformidad, equipos livianos | Licencias, infraestructura pico, dependencia de red, latencia |
| Contenedor o servicio web | Actualizaciones únicas, escalable, bajo hardware cliente | Backend complejo, sin offline, exposición a Internet y seguridad |
| ... | | |

## Estimación de mantenimiento por semestre

| Actividad | PyInstaller | VDI | Contenedor/web |
|---|---:|---:|---:|
| Instalación o despliegue inicial | 4 h | 20 h | 16 h |
| Actualizaciones | 12 h | 4 h | 4 h |
| Pruebas de compatibilidad | 8 h | 6 h | 8 h |
| Respaldo y recuperación | 2 h | 8 h | 8 h |
| Atención a incidencias | 8 h | 12 h | 10 h |
| **Total estimado** | **34 h** | **50 h** | **46 h** |

Al costo laboral de 25 USD/hora, estas estimaciones equivalen a aproximadamente:

- PyInstaller: 850 USD/semestre.
- VDI: 1.250 USD/semestre.
- Contenedor/web: 1.150 USD/semestre.

Las cifras incluyen horas adicionales a las estimaciones compactadas de la sección anterior. Por ello, la planificación presupuestaria debe usar el total mayor en los primeros semestres y diferenciar el costo de infraestructura del costo laboral.

## Estrategia de soporte offline

Para garantizar operación continua en laboratorios con interrupciones de red:

- Distribuir mediante un instalador firmado en una unidad administrativa central.
- Generar ejecutables separados para Windows, Linux y macOS.
- Publicar una suma SHA-256 junto a cada versión.
- Mantener dos imágenes o imágenes clonadas de los laboratorios.
- Conservar una copia offline de los instaladores y los datos necesarios.
- Establecer una política de congelamiento de versión durante cada semestre.
- Permitir ejecución local aunque el servicio web o el VDI no esté disponible.
- Definir responsables y procedimientos para instalar actualizaciones antes del inicio de clases.

## Recomendación

Se recomienda comenzar con un modelo híbrido: **ejecutable local PyInstaller como opción principal y contenedor o servicio web como opción secundaria**.

El modelo local es el más adecuado para el entorno universitario descrito porque ofrece:

- Operación offline completa durante prácticas.
- Menor costo inicial y menor dependencia de infraestructura central.
- Ejecución en los equipos existentes de laboratorio.
- Menor exposición de datos personales.
- Simplicidad de mantenimiento cuando el laboratorio puede actualizar versiones de forma centralizada.

El VDI debe reservarse para aulas que ya administran escritorios virtuales o para usuarios que usan dispositivos con recursos limitados. El modelo web debe evaluarse en una segunda fase, si la universidad necesita acceso remoto masivo o si el equipo puede justificar el trabajo adicional de adaptar la interfaz PySide6.

### Plan de implantación recomendado

1. Publicar ejecutables firmados para los sistemas operativos de los laboratorios.
2. Probar versiones en una sala piloto con al menos 10 PCs.
3. Automatizar la generación de versiones y comprobar su integridad mediante CI.
4. Congelar la versión aprobada durante el semestre.
5. Mantener una copia offline del paquete y documentar el proceso de reversión.
6. Evaluar un piloto web o VDI solo si una encuesta confirma una demanda real.
7. Revisar costos y incidencias al finalizar el semestre antes de ampliar el despliegue.
