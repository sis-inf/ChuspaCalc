# Gobernanza y mantenimiento de ChuspaCalc

## 1. Propósito

Este documento establece las normas de gobernanza, toma de decisiones técnicas, revisión de contribuciones y mantenimiento del proyecto ChuspaCalc.

Su objetivo es mantener un proceso de desarrollo transparente, ordenado y coherente con la arquitectura y las convenciones del repositorio.

Este documento complementa `CONTRIBUTING.md`, `docs/versionado.md` y `docs/decisiones-arquitectura.md`. No sustituye las instrucciones específicas de esos documentos.

## 2. Roles y responsabilidades

### 2.1. Colaboradores

Los colaboradores pueden proponer mejoras, corregir errores, desarrollar módulos y contribuir a la documentación.

Sus responsabilidades son:

- Consultar o crear un issue antes de iniciar cambios importantes.
- Trabajar en ramas independientes basadas en `dev`.
- Respetar las convenciones de código y arquitectura.
- Incorporar las pruebas y documentación necesarias.
- Crear Pull Requests dirigidos a `dev`.
- Atender las observaciones de los revisores.

### 2.2. Revisores

Los revisores evalúan las contribuciones antes de su integración.

Sus responsabilidades son:

- Comprobar que los cambios resuelven el objetivo del issue.
- Revisar la calidad, legibilidad y mantenibilidad del código.
- Verificar las pruebas y los resultados de integración continua.
- Comprobar el cumplimiento de las decisiones arquitectónicas.
- Solicitar correcciones o aprobar los cambios cuando corresponda.

El archivo `.github/CODEOWNERS` establece los responsables de revisión según las rutas modificadas. Su regla global define un responsable predeterminado cuando no existe una regla más específica.

### 2.3. Mantenedores

Los mantenedores coordinan la evolución técnica y operativa del proyecto.

Sus responsabilidades incluyen:

- Supervisar la integración de contribuciones.
- Coordinar la resolución de conflictos técnicos.
- Velar por la coherencia de la arquitectura.
- Coordinar la preparación de versiones y publicaciones.
- Supervisar el flujo de integración entre `dev` y `main`.

Los permisos efectivos para aprobar, integrar cambios o publicar versiones dependen de la configuración y los accesos establecidos en el repositorio.

## 3. Toma de decisiones técnicas

Las decisiones que afecten a la arquitectura, dependencias, organización de módulos o funcionamiento general del proyecto deben discutirse antes de su implementación.

El proceso recomendado es:

1. Registrar la propuesta mediante un issue.
2. Describir el problema, el objetivo y el alcance del cambio.
3. Analizar las alternativas y sus consecuencias técnicas.
4. Revisar la compatibilidad con las decisiones arquitectónicas existentes.
5. Recibir observaciones de los colaboradores y revisores correspondientes.
6. Acordar la solución antes de integrarla.

Las decisiones arquitectónicas relevantes deben documentarse mediante registros de decisiones de arquitectura (ADR), siguiendo la organización existente en `docs/decisiones-arquitectura.md`.

Cuando no exista consenso, los mantenedores coordinan la resolución y comunican la decisión adoptada.

## 4. Flujo de contribución e integración

El desarrollo del proyecto utiliza `dev` como rama principal de desarrollo y `main` como rama estable.

El flujo establecido es:

1. Crear o seleccionar un issue que describa el trabajo.
2. Crear una rama de trabajo basada en la versión actualizada de `dev`.
3. Implementar los cambios correspondientes al alcance del issue.
4. Ejecutar las pruebas y verificaciones aplicables.
5. Crear un Pull Request dirigido a `dev`.
6. Completar la revisión y resolver las observaciones.
7. Integrar los cambios cuando se cumplan los requisitos de aprobación y CI.

Todo Pull Request debe:

- Estar relacionado con un issue cuando corresponda.
- Tener un alcance claro y acotado.
- Incluir pruebas cuando se modifique código funcional.
- Mantener actualizada la documentación afectada.
- Cumplir las verificaciones automatizadas.
- Contar con al menos una revisión aprobada.

No se permiten integraciones directas mediante push a `dev` o `main`.

### 4.1. Integración de `dev` en `main`

La rama `main` contiene la versión estable del proyecto y recibe cambios procedentes de `dev`.

Antes de preparar una integración se debe:

- Verificar que los cambios previstos estén integrados en `dev`.
- Comprobar que las pruebas y verificaciones correspondientes sean satisfactorias.
- Revisar que la documentación y el historial de cambios estén actualizados.
- Confirmar que no existan problemas conocidos que impidan la publicación.

La integración debe realizarse mediante un proceso de revisión y aprobación coordinado por los mantenedores.

## 5. Incorporación de nuevos módulos de ingeniería

La incorporación de nuevos módulos debe respetar la arquitectura modular y los criterios técnicos del proyecto.

Antes de aprobar un nuevo módulo se deben evaluar los siguientes aspectos:

### 5.1. Organización y arquitectura

- El módulo debe ubicarse dentro del dominio correspondiente en `src/chuspacalc/modulos/`.
- Los nuevos dominios deben contar con su archivo `__init__.py`.
- La implementación debe respetar el patrón de registro y despacho existente.
- Se debe evitar acoplamiento innecesario con otros módulos.
- No se debe duplicar funcionalidad ya disponible.

### 5.2. Separación de responsabilidades

- La lógica de cálculo debe mantenerse separada de la interfaz gráfica.
- Los módulos de cálculo independientes no deben depender de PySide6.
- Las herramientas gráficas deben seguir el contrato de la clase `Herramienta`.
- Las herramientas deben proporcionar la metadata requerida e implementar `crear_widget()`.
- Las herramientas detectadas automáticamente deben respetar las convenciones de nomenclatura existentes.

### 5.3. Calidad técnica y validación

La propuesta debe justificar la utilidad del módulo y describir:

- El problema de ingeniería que resuelve.
- Los fundamentos matemáticos o técnicos utilizados.
- Las unidades, convenciones y supuestos aplicables.
- Las limitaciones conocidas.
- Los resultados esperados y sus condiciones de validez.

Además, debe incorporar pruebas que contemplen:

- Casos de funcionamiento normal.
- Valores límite.
- Entradas inválidas y errores.
- Verificación de resultados esperados.
- Precisión y consistencia de los cálculos, cuando corresponda.

Los cambios deben respetar las decisiones arquitectónicas registradas y evitar dependencias innecesarias.

### 5.4. Revisión y aprobación

Los nuevos módulos deben someterse a revisión técnica antes de integrarse.

La revisión debe considerar la pertinencia del módulo, su corrección técnica, su integración arquitectónica, sus pruebas y su documentación.

Cuando corresponda, se solicitará la revisión de los responsables definidos en `.github/CODEOWNERS`.

## 6. Versiones y publicaciones

ChuspaCalc utiliza el esquema de versionado semántico (Semantic Versioning).

Las versiones siguen el formato:

`MAJOR.MINOR.PATCH`

- **MAJOR:** cambios incompatibles con versiones anteriores.
- **MINOR:** incorporación de funcionalidades compatibles.
- **PATCH:** correcciones compatibles con versiones anteriores.

El historial de cambios debe mantenerse en `CHANGELOG.md`, siguiendo el formato establecido por Keep a Changelog.

Los mantenedores coordinan la preparación de versiones, la actualización del historial de cambios y la publicación de los artefactos.

### 6.1. Preparación de una versión

Antes de publicar una versión se debe:

1. Revisar los cambios integrados en `dev`.
2. Verificar las pruebas y controles de calidad.
3. Revisar y actualizar el `CHANGELOG.md`.
4. Confirmar el número de versión correspondiente.
5. Preparar la versión estable mediante el flujo de integración hacia `main`.

### 6.2. Publicación

Los workflows del repositorio automatizan parte del proceso de publicación:

- `.github/workflows/release.yml` construye las distribuciones del paquete, verifica los artefactos y gestiona su publicación en PyPI.
- `.github/workflows/deploy.yml` construye el ejecutable, genera su suma de verificación y puede crear una publicación de GitHub.

Los workflows de publicación se activan mediante etiquetas que siguen el patrón `v*`. El workflow de despliegue también permite ejecución manual.

La creación de etiquetas y la coordinación de las publicaciones corresponden a los mantenedores autorizados.

## 7. Mantenimiento de esta política

Esta política puede actualizarse cuando cambien las necesidades del proyecto, su arquitectura o sus procesos de colaboración.

Las modificaciones a este documento deben proponerse mediante un issue o Pull Request, someterse a revisión y respetar el flujo de integración establecido.

Las actualizaciones deben mantener la coherencia con `CONTRIBUTING.md`, `.github/CODEOWNERS` y la documentación técnica del proyecto.