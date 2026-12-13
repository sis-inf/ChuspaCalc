# Propuesta técnica: versión web/PWA de ChuspaCalc para el aula

**Estado:** propuesta para discusión del equipo
**Alcance:** evaluar cómo exponer los módulos de cálculo de `src/chuspacalc/modulos/` en teléfonos y tabletas, donde no se puede instalar PySide6.

## 1. Contexto y problema

ChuspaCalc es hoy una aplicación de escritorio (PySide6) con CLI, REPL y un servidor HTTP local. Muchos estudiantes asisten a clase con teléfono o tableta y no pueden instalar PySide6 ni Python. Se necesita una forma de usar las herramientas de cálculo desde el navegador del móvil, idealmente también con poca o ninguna conexión.

Se evalúan dos arquitecturas:

- **Opción A:** frontend PWA que consume una API HTTP (local o institucional).
- **Opción B:** ejecución 100 % en el cliente con Pyodide (Python compilado a WebAssembly), reutilizando los módulos Python puros.

## 2. Estado actual verificado en `dev`

Hallazgos obtenidos revisando el código (análisis estático de imports, sin ejecutar en Pyodide):

| Hallazgo | Detalle |
|---|---|
| Módulos en `src/chuspacalc/modulos/` | 118 archivos `.py` (sin contar `__init__.py`) |
| Con PySide6 | 21, todos envoltorios `herramienta_*.py` que heredan de `Herramienta` |
| Sin PySide6 | 97 |
| Dependencias de terceros en los 97 | Ninguna: solo biblioteca estándar y otros módulos del proyecto |
| Uso de `os`, `subprocess`, `threading`, `socket`, `sqlite3`, `open()` en `modulos/` y `math/` | No se encontró |
| `chuspacalc.core.herramienta` | Importa `PySide6.QtWidgets`; el registry (`core/registry.py`) importa la clase base |
| Servidor local (`api/servidor_local.py`) | Solo `POST /calcular/<herramienta>`; responde `resultado: null` (no calcula todavía); no envía cabeceras CORS; sin autenticación; escucha en `localhost` |
| CLI `--json` | No ejecuta herramientas por un fallo de importación del nombre (issue #2480) |

Consecuencias directas:

1. La **lógica de cálculo ya está separada de la interfaz**: los módulos puros no dependen de Qt.
2. Lo que **bloquea** reutilizarla fuera del escritorio es el **catálogo de herramientas** (registry y metadatos), que pasa por clases con PySide6.
3. La API HTTP actual es un esqueleto: sirve para el contrato, no para producción.

## 3. Criterios de evaluación

- Esfuerzo de desarrollo y mantenimiento.
- Uso sin conexión (offline).
- Rendimiento y tiempo de arranque en móviles de gama media/baja.
- Arquitectura y acoplamiento con el código existente.
- Seguridad, privacidad y costos operativos.

## 4. Opción A: PWA + API HTTP

### Arquitectura

```mermaid
flowchart LR
    M[Móvil / tableta<br/>PWA en el navegador] -- HTTPS + JSON --> API[API HTTP<br/>local o institucional]
    API --> N[Núcleo de cálculo<br/>modulos/ Python puro]
```

La PWA muestra formularios y envía los parámetros a `POST /calcular/<herramienta>`. El servidor ejecuta el módulo Python y devuelve JSON.

### Pros

- El código Python no cambia de entorno: se ejecuta con CPython real, sin límites de WebAssembly.
- La PWA es liviana: solo HTML, CSS y JavaScript.
- Un único punto de despliegue y de actualización del cálculo.
- Útil también para otros clientes (CLI remota, integraciones, herramientas para LLM).

### Contras

- **Sin red no hay cálculo.** La PWA puede cachear la interfaz, pero cada cálculo necesita al servidor.
- Un teléfono no puede usar el `localhost` de otro equipo: hace falta un servidor accesible en la red del aula, y **HTTPS** para instalar la PWA y usar service workers (el contexto seguro solo exime a `localhost`).
- Trabajo pendiente en la API: implementar el cálculo real (hoy devuelve `null`), CORS, autenticación o límites de uso, catálogo de herramientas (GET), validación y manejo de errores, y despliegue con monitoreo.
- Costo y mantenimiento de un servidor institucional; es un punto único de falla en horas de clase.
- Latencia y carga concentrada si muchos estudiantes calculan a la vez.

## 5. Opción B: ejecución en el cliente con Pyodide

### Arquitectura

```mermaid
flowchart LR
    subgraph Navegador del móvil
      UI[PWA<br/>formularios] <--> W[Web Worker]
      W --> P[Pyodide<br/>Python en WebAssembly]
      P --> N[Wheel puro de chuspacalc<br/>modulos/ sin PySide6]
    end
    SW[Service worker<br/>caché offline] -.-> UI
    SW -.-> P
```

La PWA carga Pyodide en un Web Worker, instala un wheel Python puro con los módulos de cálculo y llama a las funciones directamente. No hay servidor de cálculo: basta con hosting estático.

Según la documentación oficial de Pyodide, `micropip` instala wheels de Python puro desde una URL propia (el nombre debe seguir PEP 427) y la distribución se puede alojar en un servidor propio con tipo MIME WASM y CORS correctos.

### Pros

- **Funciona offline** una vez cacheados Pyodide y el wheel.
- Sin servidor de cálculo: solo hosting estático con HTTPS; costo bajo y sin punto único de falla.
- Escala sola: el cálculo corre en el dispositivo de cada estudiante.
- Aprovecha el código existente sin reescribirlo en JavaScript.
- Privacidad: los datos de entrada no salen del dispositivo.

### Contras

- **Primera carga pesada.** La distribución completa de Pyodide supera los 200 MB; el conjunto mínimo (núcleo) es mucho menor, pero su tamaño real debe medirse (fase 0). Hay que cachearlo bien para que solo se pague una vez.
- Arranque en frío de varios segundos en móviles de gama baja y consumo de memoria mayor que una página normal (por validar).
- Depuración más compleja (Python dentro de un Worker).
- Los módulos deben ser portables a WebAssembly: sin hilos, sin sistema de archivos real, sin extensiones C no disponibles para Emscripten. Los módulos puros revisados cumplen esto a nivel de imports, pero falta probarlos.
- Requiere desacoplar el catálogo de herramientas de PySide6 (sección 7).

## 6. Comparación

| Criterio | A: PWA + API | B: Pyodide en el cliente |
|---|---|---|
| Esfuerzo inicial | Medio-alto (API real, CORS, auth, despliegue) | Medio (empaquetado, catálogo sin Qt, Worker) |
| Mantenimiento | Servidor + frontend | Solo frontend y wheel; hosting estático |
| Uso offline | Solo la interfaz; el cálculo no | Completo tras la primera carga |
| Primera carga | Rápida | Lenta (descarga de Pyodide) |
| Rendimiento por cálculo | Bueno (CPython en servidor), más latencia de red | Bueno tras arrancar; más lento que CPython nativo |
| Carga con muchos usuarios | Se concentra en el servidor | Distribuida en los dispositivos |
| Seguridad y privacidad | Hay que proteger la API; los datos viajan | Superficie menor; los datos quedan en el dispositivo |
| Costo operativo | Servidor institucional | Hosting estático |
| Encaje con el código actual | Reutiliza `modulos/`; la API está incompleta | Reutiliza `modulos/`; exige separar el catálogo de PySide6 |
| Riesgo técnico principal | Disponibilidad y red en el aula | Peso y tiempo de arranque en móviles |

## 7. Compatibilidad de los módulos con Pyodide

### Criterio de clasificación

Un módulo se considera **candidato a Pyodide** si:

1. No importa PySide6.
2. No usa dependencias de terceros (solo biblioteca estándar y módulos del proyecto).
3. No usa sistema de archivos, hilos, procesos ni sockets.

Es un análisis estático de imports; **no** se ejecutó cada módulo en Pyodide. La fase 0 debe confirmarlo con pruebas.

### Resultado por paquete

| Paquete `modulos/` | Candidatos (sin PySide6) | Envoltorios con PySide6 (excluidos) |
|---|---|---|
| `civil` | 14 | 3 |
| `electrica` | 11 | 4 |
| `electricidad` | 4 | 0 |
| `estadistica` | 6 | 0 |
| `fisica` | 8 | 0 |
| `geometria` | 12 | 4 |
| `investigacion_operativa` | 1 | 0 |
| `matematicas` | 19 | 5 |
| `mecanica` | 1 | 0 |
| `quimica` | 11 | 0 |
| `sistemas` | 9 | 5 |
| `topografia` | 1 | 0 |
| **Total** | **97** | **21** |

También es puro `chuspacalc/math/sistemas_lineales_nxn.py` (solo `math`, `collections.abc` y `error_validacion`).

### Puntos de atención

- Los 21 archivos `herramienta_*.py` con PySide6 **no** son portables: son la capa de interfaz de escritorio. La web debe tener su propia capa de interfaz.
- `chuspacalc/modulos/__init__.py` usa `pathlib` para añadir al `__path__` la carpeta heredada `src/escuadra/modulos` si existe. En `dev` esa carpeta no existe (`src/escuadra` solo contiene `__init__.py`) y el código está protegido con `is_dir()`, por lo que no debería afectar; la fase 0 debe confirmarlo en el wheel.
- Muchos módulos importan `chuspacalc.modulos.matematicas` (por ejemplo `error_validacion`); ese paquete es puro y debe ir en el mismo wheel.
- Cuatro archivos `herramienta_*.py` no importan PySide6 (`herramienta_circuitos_rc_rl`, `herramienta_correccion_fp`, `herramienta_calculadora_subred`, `herramienta_codigo_paridad`); hay que revisar si dependen de algo más antes de incluirlos.
- Hay módulos con el mismo nombre en `electrica` y `electricidad` (por ejemplo `divisor_tension.py`). Conviene definir qué versión se publica para no duplicar herramientas en la web.

### Bloqueo principal: el catálogo de herramientas

`core/registry.py` descubre las herramientas importando clases que heredan de `Herramienta`, y esa clase base importa PySide6. En Pyodide no se podrá usar tal cual. Se necesita un **catálogo independiente de la interfaz**, por ejemplo un archivo JSON generado en la construcción con nombre, carrera, descripción y parámetros de cada herramienta, más una función `ejecutar(herramienta, parametros)` sin dependencias de Qt. El mismo catálogo serviría a la Opción A (endpoint de listado) y al contrato `ResultadoCalculo` ya documentado en `docs/contrato-resultado-uniforme.md`.

## 8. Recomendación

Adoptar la **Opción B (Pyodide)** como camino principal para el aula y dejar la **Opción A** como complemento opcional:

- En clase la conectividad es incierta; el uso offline pesa más que el tiempo de la primera carga.
- No requiere operar un servidor institucional ni protegerlo.
- Los 97 módulos candidatos están listos a nivel de dependencias.
- El desacople del catálogo respecto de PySide6 beneficia también a la API (A), a la CLI y a futuras integraciones.

La Opción A se justifica más adelante si se quiere compartir resultados, centralizar datos o ejecutar cálculos que no corran bien en el navegador. La decisión final corresponde al equipo; esta recomendación depende de los resultados de la fase 0.

## 9. Plan incremental

### Fase 0: validación técnica (spike)

- Empaquetar un subconjunto de módulos puros como wheel y cargarlo en Pyodide.
- Ejecutar los tests existentes de esos módulos dentro de Pyodide (en Node o en el navegador).
- Medir tamaño de descarga, tiempo de arranque en frío y memoria en al menos un móvil de gama baja y uno medio.
- **Salida:** informe con cifras reales y lista de módulos que no funcionan.

### Fase 1: desacople del catálogo

- Definir el catálogo de herramientas sin dependencias de PySide6 (metadatos y parámetros).
- Añadir una función de ejecución uniforme que devuelva el contrato `ResultadoCalculo` (hoy solo está documentado en `docs/contrato-resultado-uniforme.md`; no hay una clase con ese nombre en `src/`).
- Verificar que CLI y escritorio siguen funcionando con el mismo catálogo.
- **Salida:** paquete importable sin PySide6, con pruebas.

### Fase 2: prototipo PWA mínimo

- Interfaz móvil con 3 a 5 herramientas representativas (por ejemplo Ley de Ohm, conversión de bases, cálculo de áreas).
- Pyodide en un Web Worker; formularios generados desde el catálogo.
- Hosting estático con HTTPS (por ejemplo GitHub Pages) para pruebas.
- **Salida:** demostración utilizable en un teléfono real.

### Fase 3: offline e instalación

- Manifest y service worker con caché versionada de Pyodide, wheel y recursos.
- Estrategia de actualización (avisar cuando hay nueva versión).
- Prueba sin conexión en modo avión.
- **Salida:** PWA instalable que funciona sin red tras la primera visita.

### Fase 4: cobertura ampliada

- Incorporar el resto de los módulos candidatos, por paquete, con pruebas por herramienta.
- Accesibilidad móvil (tamaños táctiles, lector de pantalla) y mensajes de error claros.
- Decidir qué hacer con módulos duplicados o heredados.

### Fase 5 (opcional): API institucional

- Completar la API (cálculo real, CORS, autenticación, listado de herramientas) si el equipo necesita cálculo en servidor.
- Reutilizar el mismo catálogo y contrato de la fase 1.

## 10. Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| Descarga inicial demasiado pesada para redes del aula | Medir en fase 0; alojar el núcleo propio; precargar en casa o en la red del aula; caché agresiva |
| Móviles de gama baja con poca memoria | Cargar solo lo necesario; probar en dispositivos reales antes de comprometer cobertura |
| Un módulo falla en WebAssembly | Pruebas automáticas dentro de Pyodide por módulo; lista de excluidos documentada |
| Divergencia entre escritorio y web | Un único catálogo y un único contrato de resultado; pruebas compartidas |
| Actualizaciones que dejan versiones viejas en caché | Versionar el wheel y la caché; aviso de actualización |
| Cambios de versión de Pyodide | Fijar versión; actualizar de forma planificada |

## 11. Decisiones pendientes para el equipo

1. ¿Se prioriza el uso offline (Opción B) o la centralización en servidor (Opción A)?
2. ¿Qué herramientas entran en el primer prototipo?
3. ¿Dónde se alojará la versión web (hosting estático institucional o público)?
4. ¿Qué versión se publica cuando hay módulos repetidos entre `electrica` y `electricidad`?
5. ¿Qué dispositivos mínimos hay que soportar?

## 12. Referencias

- Pyodide, descarga y despliegue: <https://pyodide.org/en/stable/usage/downloading-and-deploying.html>
- Pyodide, carga de paquetes y `micropip`: <https://pyodide.org/en/stable/usage/loading-packages.html>
- MDN, Progressive Web Apps: <https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps>
- En este repositorio: `src/chuspacalc/modulos/`, `src/chuspacalc/core/registry.py`, `src/chuspacalc/core/herramienta.py`, `src/chuspacalc/api/servidor_local.py`, `docs/contrato-resultado-uniforme.md`.
