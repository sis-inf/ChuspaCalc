# Arquitectura y cierre de migración del paquete `escuadra` a `chuspacalc`

## 1. Objetivo y alcance

Este documento registra el estado de la migración del namespace histórico `escuadra` al namespace canónico `chuspacalc`, identifica las dependencias antiguas encontradas en la rama `dev` y propone verificaciones para retirar la compatibilidad histórica sin romper el proyecto.

La presencia de una referencia no implica por sí sola una dependencia activa en tiempo de ejecución. Cada coincidencia debe clasificarse y validarse antes de eliminarla.

## 2. Estado actual de los namespaces

### 2.1. Namespace canónico: `src/chuspacalc/`

`chuspacalc` es el namespace principal del proyecto. `pyproject.toml` declara el paquete de distribución como `chuspacalc`, y el punto de entrada de consola es `chuspacalc.cli:main`. La aplicación gráfica tiene como punto de entrada `src/chuspacalc/app.py`.

El archivo `src/chuspacalc/modulos/__init__.py` también incorpora una ruta de búsqueda para los módulos estudiantiles que todavía residen en el árbol histórico.

### 2.2. Namespace histórico: `src/escuadra/`

`src/escuadra/__init__.py` implementa un mecanismo de compatibilidad temporal. Su documentación indica que las importaciones `escuadra.*` se redirigen a `chuspacalc.*` mediante un buscador de módulos (`MetaPathFinder`) y un cargador.

Por tanto, `src/escuadra/` todavía proporciona el alias de compatibilidad y aloja módulos estudiantiles heredados.

### 2.3. Módulos estudiantiles que permanecen en el árbol histórico

El archivo `chuspacalc.spec` enumera explícitamente estos archivos bajo `src/escuadra/modulos/`:

| Área | Archivos |
|---|---|
| Estadística | `amplitud_intervalo.py`, `frecuencia_relativa.py`, `puntuacion_z.py` |
| Física | `aceleracion_centripeta.py`, `impulso.py`, `velocidad_angular.py` |
| Química | `formula_empirica.py`, `fraccion_molar.py`, `reactivo_limitante.py`, `vida_media.py` |

El mismo archivo los incorpora como datos de PyInstaller. Además, `src/chuspacalc/modulos/__init__.py` busca `src/escuadra/modulos` y añade esa ubicación a la ruta de búsqueda cuando existe.

Estos elementos deben migrarse o recibir una ubicación definitiva antes de eliminar el directorio histórico.

## 3. Referencias históricas identificadas

### 3.1. Configuración de paquetes: `pyproject.toml`

La configuración actual incluye ambos namespaces:

```toml
[tool.setuptools.packages.find]
where = ["src"]
include = ["chuspacalc*", "escuadra*"]
```

La entrada `escuadra*` permite que el paquete histórico siga formando parte de los paquetes descubiertos por setuptools. No debe retirarse hasta que se haya decidido y probado la eliminación del alias.

### 3.2. Compatibilidad de importaciones: `src/escuadra/__init__.py`

Este archivo mantiene la redirección de importaciones antiguas hacia el namespace canónico. Su eliminación rompería cualquier consumidor que todavía importe módulos como `escuadra.modulos...`.

### 3.3. Descubrimiento de módulos: `src/chuspacalc/modulos/__init__.py`

Este archivo localiza `src/escuadra/modulos` y extiende la ruta de búsqueda. La dependencia desaparecerá cuando los módulos heredados se hayan trasladado y se haya validado su descubrimiento desde `chuspacalc`.

### 3.4. Pruebas: referencias encontradas en `tests/`

Se identificaron importaciones del namespace histórico en:

- `tests/modulos/test_columna_pandeo.py`
- `tests/modulos/test_deflexion_viga.py`
- `tests/modulos/test_electrica_monofasica_no_finitos.py`

Las pruebas anteriores importan módulos mediante `escuadra` y son consumidoras del alias histórico. Deben migrarse o conservarse como pruebas específicas de compatibilidad mientras la política de deprecación esté vigente.

También se identificó `tests/modulos/test_modulos_estudiantiles_integrados.py`. Esta prueba importa los módulos estudiantiles mediante `chuspacalc.modulos` y comprueba sus resultados y validaciones. Además, verifica que las importaciones mediante `escuadra.modulos` y `chuspacalc.modulos` resuelvan al mismo objeto de módulo.

Las pruebas `tests/modulos/test_conversor_presion.py` y `tests/modulos/test_carga_distribuida.py` utilizan el namespace canónico `chuspacalc` y, por tanto, no se consideran consumidoras del alias histórico.

### 3.5. Compilación: `chuspacalc.spec`

El archivo de PyInstaller:

- Incluye rutas físicas de módulos situados bajo `src/escuadra/modulos/`.
- Utiliza `collect_submodules("chuspacalc.modulos")` en `hiddenimports`.
- Incluye los módulos estudiantiles históricos como datos de la aplicación empaquetada.

Aunque los imports ocultos utilizan el namespace canónico `chuspacalc`, todavía existen rutas de datos que apuntan a `src/escuadra/modulos/`.

No basta con cambiar los imports Python: también deben actualizarse las rutas de datos utilizadas por PyInstaller.

### 3.6. Script de compilación: `build_app.py`

El script declara:

```python
SPEC_CANDIDATOS = ("chuspacalc.spec", "escuadra.spec")
```

Esto mantiene `escuadra.spec` como nombre alternativo histórico. Antes de retirar esa alternativa debe confirmarse que `chuspacalc.spec` es el único archivo de especificación requerido por el flujo de compilación y que las automatizaciones usan el nombre canónico.

## 4. Riesgos de retirar `src/escuadra/` antes de completar la migración

1. **Imports rotos:** pruebas, scripts, extensiones o consumidores externos que importen `escuadra.*` podrían fallar con `ModuleNotFoundError`.
2. **Módulos estudiantiles inaccesibles:** los módulos que todavía viven en `src/escuadra/modulos/` dejarían de estar disponibles si se elimina el directorio sin trasladarlos.
3. **Pruebas fallidas:** las pruebas que importan el namespace histórico y la comprobación de compatibilidad del alias dejarían de pasar.
4. **Empaquetado incompleto:** PyInstaller podría no encontrar archivos de datos o rutas que actualmente apuntan a `src/escuadra/`.
5. **Instalación inconsistente:** mantener `escuadra*` en setuptools después de retirar el paquete, o eliminarlo antes de migrar sus consumidores, dejaría una configuración incoherente.
6. **Compatibilidad externa desconocida:** usuarios o scripts externos al repositorio podrían seguir utilizando el namespace antiguo.

## 5. Procedimiento verificable antes de retirar el namespace histórico

Las siguientes comprobaciones deben ejecutarse desde la raíz del repositorio, en una rama que contenga la migración correspondiente.

### Paso 1. Inventariar todas las referencias

Buscar en código fuente, pruebas, scripts y configuración:

```bash
rg -n --hidden -g '!.git' 'escuadra' src tests pyproject.toml build_app.py chuspacalc.spec
```

Clasificar cada coincidencia como importación funcional, mecanismo de compatibilidad, ruta de módulo o archivo de datos, configuración de empaquetado, prueba de compatibilidad o comentario/documentación histórica.

No es suficiente buscar únicamente `import escuadra`: también existen rutas de archivos y nombres de paquetes.

### Paso 2. Migrar los consumidores internos

Actualizar los imports de pruebas y scripts internos para utilizar `chuspacalc` cuando corresponda. Antes de cambiar cada import, comprobar que el módulo equivalente existe bajo el namespace canónico y conserva la misma API.

Los módulos estudiantiles que siguen en `src/escuadra/modulos/` deben trasladarse al destino acordado dentro de `src/chuspacalc/modulos/` antes de retirar su ruta histórica.

### Paso 3. Actualizar el descubrimiento de módulos y el empaquetado

Cuando los módulos hayan sido trasladados:

- Eliminar de `src/chuspacalc/modulos/__init__.py` la extensión de ruta hacia `src/escuadra/modulos`.
- Actualizar `chuspacalc.spec` para utilizar las nuevas rutas físicas.
- Revisar los `hiddenimports` reales de `chuspacalc.spec` y mantener el descubrimiento de módulos mediante `collect_submodules("chuspacalc.modulos")`, actualizándolo solo si cambia la ubicación de los módulos.
- Revisar `build_app.py` y retirar `escuadra.spec` como alternativa cuando el flujo oficial utilice exclusivamente `chuspacalc.spec`.
- Actualizar `pyproject.toml` para dejar de descubrir `escuadra*` cuando el alias ya no forme parte de la distribución.

### Paso 4. Ejecutar pruebas de compatibilidad y regresión

Durante la migración, ejecutar primero las pruebas de los módulos afectados:

```bash
python -m pytest tests/modulos/
```

Después ejecutar la suite completa:

```bash
python -m pytest
```

Si se retira el alias, actualizar o retirar la prueba de compatibilidad únicamente como parte del cambio que formaliza esa retirada. No se debe borrar una prueba para ocultar una regresión.

### Paso 5. Validar imports canónicos

Comprobar que el namespace principal se importa correctamente:

```bash
python -c "import chuspacalc; print(chuspacalc.__name__)"
```

Para cada módulo trasladado, ejecutar una comprobación de importación con su ruta canónica real. La validación debe cubrir todos los módulos que antes se descubrían desde `src/escuadra/modulos/`.

### Paso 6. Validar la aplicación empaquetada

Ejecutar el flujo de compilación documentado por el proyecto utilizando `chuspacalc.spec`.

Comprobar que PyInstaller termina sin errores, que la aplicación empaquetada inicia, que los módulos estudiantiles trasladados se pueden cargar y que no quedan rutas de datos ni imports ocultos que apunten a `src/escuadra/`.

### Paso 7. Repetir la búsqueda global

Volver a ejecutar:

```bash
rg -n --hidden -g '!.git' 'escuadra' .
```

Cada coincidencia restante debe tener una justificación explícita. Antes de eliminar el directorio, no deben quedar imports funcionales, rutas de empaquetado ni dependencias de ejecución sin resolver.

### Condición para autorizar la retirada

La retirada solo podrá aprobarse cuando:

- Los módulos heredados tengan una ubicación canónica y estén incluidos en el empaquetado.
- Las pruebas y scripts internos ya no dependan del alias antiguo, salvo pruebas deliberadas de compatibilidad durante el periodo de deprecación.
- La suite completa pase.
- La aplicación empaquetada funcione.
- La búsqueda global no encuentre dependencias funcionales sin resolver.
- Los mantenedores hayan aprobado la retirada del alias.

## 6. Política propuesta de alias y deprecación

Se propone una retirada gradual para evitar cambios incompatibles inesperados.

### Etapa 1. Congelación del namespace antiguo

- `chuspacalc` será el único namespace recomendado para código nuevo.
- No se añadirán nuevos módulos ni imports bajo `escuadra`.
- Se mantendrá el alias existente mientras haya dependencias internas o externas conocidas.

### Etapa 2. Migración interna

- Trasladar los módulos heredados al namespace canónico.
- Actualizar pruebas, scripts, configuración y empaquetado.
- Verificar que la aplicación funcione sin depender de las rutas históricas.

### Etapa 3. Deprecación anunciada

- Documentar que `escuadra` está obsoleto y que debe utilizarse `chuspacalc`.
- Mantener temporalmente el alias para consumidores que todavía necesiten compatibilidad.
- Acordar con los mantenedores la duración del periodo y la versión de retirada; este documento no fija una fecha sin una decisión del proyecto.

### Etapa 4. Retirada en un cambio independiente

- Una vez cumplidas las condiciones de retirada, eliminar el mecanismo de alias y los archivos históricos que ya hayan sido migrados.
- Retirar `escuadra*` de `pyproject.toml`.
- Eliminar las rutas antiguas de `chuspacalc.spec` y `build_app.py`.
- Ejecutar nuevamente las pruebas y la compilación.
- Comunicar la retirada en las notas de versión.

La retirada definitiva no forma parte de este documento ni debe realizarse como consecuencia automática de su aprobación.

## 7. Conclusión

La migración hacia `chuspacalc` está parcialmente consolidada: el namespace canónico ya es el principal, pero `src/escuadra/` continúa siendo necesario para el alias de compatibilidad y para alojar módulos estudiantiles que el empaquetado y el descubrimiento de módulos todavía utilizan.

Por tanto, no es seguro eliminar `src/escuadra/` en el estado documentado.

El cierre de la migración requiere trasladar los módulos heredados, actualizar las pruebas y los scripts, corregir las referencias de instalación y empaquetado, y superar las verificaciones descritas. La retirada del alias debe realizarse posteriormente, en un cambio independiente y aprobado por los mantenedores.
