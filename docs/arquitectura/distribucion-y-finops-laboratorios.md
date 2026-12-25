# Distribución y costos de ChuspaCalc en laboratorios de ingeniería

Para elegir cómo atender a un curso completo, conviene comparar el costo de
mantener **30 puestos simultáneos durante un semestre** y qué ocurre si la
red falla en mitad de una práctica. ChuspaCalc dispone de una interfaz de
escritorio en PySide6. La [versión web](propuesta-pwa-o-web-chuspacalc.md)
es una propuesta y requiere trabajo adicional.

## Supuestos de cálculo

Se consideran 16 semanas de 20 horas de uso, con 30 equipos ya disponibles
y dos actualizaciones por semestre. Se supone un costo de soporte de
**Bs 50 por hora**. Los recursos y tarifas son hipótesis para presupuestar
un piloto, sujetos a medición y cotización local. No son requisitos mínimos
medidos ni precios de un proveedor.

Se comparan costos incrementales. Se excluyen los equipos, la energía de
los puestos y la red que el laboratorio ya paga. Para VDI y web se supone
capacidad facturada solo durante las 320 horas de clase, sin cargo adicional
por licencias y con almacenamiento incluido. Si hay licencias por usuario,
discos persistentes o servidores activos fuera de clase, se deben sumar
al presupuesto.

## Recursos y operación

| Modelo | Hardware previsto para el piloto | Mantenimiento por semestre | Uso sin conexión |
| --- | --- | --- | --- |
| Ejecutable local con PyInstaller | Por PC, 2 núcleos, 4 GiB de RAM y 1 GiB libre para el paquete y su actualización | Probar y distribuir cada versión en los 30 puestos. Conservar la versión anterior para volver atrás. | Los cálculos locales funcionan sin red una vez instalado el paquete. |
| Escritorio virtual universitario (VDI) | Cliente de escritorio remoto en cada puesto. Reservar 2 vCPU y 4 GiB por sesión, 60 vCPU y 120 GiB para el curso sin sobreasignación. | Actualizar la imagen común, probar sesiones simultáneas y revisar perfiles y accesos. | Puede funcionar sin Internet con VDI en el campus. Perder la conexión al servidor interrumpe la sesión. |
| Servicio web en contenedor | Navegador por puesto y una instancia compartida de 4 vCPU y 8 GiB. Validar latencia con 30 cálculos concurrentes. | Reconstruir la imagen, actualizar dependencias, vigilar errores y probar el despliegue anterior. | Requiere acceso al servicio. En la intranet puede operar sin Internet. Se supone que no hay cálculo local en el navegador. |

## Presupuesto semestral en bolivianos

El costo recurrente suma infraestructura y horas de mantenimiento. Para el
primer semestre se agrega la preparación inicial de cada alternativa.

| Modelo | Infraestructura (Bs) | Mantenimiento (Bs) | Recurrente (Bs) | Preparación inicial (Bs) | Primer semestre (Bs) |
| --- | ---: | ---: | ---: | ---: | ---: |
| PyInstaller | 0 | 12 h × 50 = 600 | 600 | 4 h × 50 = 200 | 800 |
| VDI | 30 sesiones × 320 h × 0,25 = 2400 | 6 h × 50 = 300 | 2700 | 8 h × 50 = 400 | 3100 |
| Web | 1 instancia × 320 h × 2 = 640 | 8 h × 50 = 400 | 1040 | 60 h × 50 = 3000 | 4040 |

Para el ejecutable se estiman 10 minutos por equipo y actualización
(30 × 2 × 10 minutos = 10 horas), más 2 horas de pruebas. VDI supone una
plataforma institucional existente. El costo inicial web incluye adaptar la
interfaz y probar el servicio. Empaquetar el escritorio en un contenedor
por sí solo no proporciona una interfaz de navegador.

## Ventajas y desventajas

| Modelo | Ventaja | Desventaja |
| --- | --- | --- |
| PyInstaller | Aprovecha las PC existentes y permite continuar la clase ante cortes de red. | Pueden coexistir versiones distintas si faltan equipos durante el despliegue. |
| VDI | Una imagen central mantiene el mismo entorno en todas las sesiones. | El servidor y la red deben sostener la demanda simultánea del curso. |
| Web | Permite usar dispositivos heterogéneos y actualizar un solo servicio. | Requiere desarrollar y proteger la interfaz web. Una caída afecta a todo el curso. |

## Recomendación

Para este laboratorio recomiendo **PyInstaller**. Cuesta Bs 800 el primer
semestre, permite trabajar durante cortes de red y conserva la interfaz que
ya usa el curso. Conviene probar el paquete en los equipos más antiguos y
registrar cuánto tarda cada actualización. Si la universidad ya cubre las
30 sesiones VDI sin costo incremental, el mantenimiento bajaría a Bs 300
semestrales frente a Bs 600 en local. En ese escenario elegiría VDI tras
verificar que la red soporta una clase completa.
