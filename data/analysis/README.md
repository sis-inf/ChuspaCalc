# Datos de análisis y reproducción de resultados

Esta carpeta cierra el recorrido de los datos en ChuspaCalc: aquí se guardan los
reportes de análisis generados a partir de los datasets del proyecto. Este
documento describe la convención entre `data/raw/`, `data/processed/` y
`data/analysis/`, el esquema de los reportes de benchmarks y cómo reproducir un
análisis.

## Estado actual

Las tres carpetas existen en el repositorio y por ahora están vacías: cada una
contiene únicamente un archivo `.gitkeep` que preserva el directorio en Git.

```text
data/
├── raw/
│   └── .gitkeep
├── processed/
│   └── .gitkeep
└── analysis/
    ├── .gitkeep
    └── README.md   ← este documento
```

El script de análisis `analisis_precision_herramientas.py` todavía no forma
parte del repositorio. Las carpetas `scripts/` y la raíz solo contienen, al
momento de escribir esto, `scripts/generar-changelog.sh`,
`scripts/verificar-pyside6.sh`, `scripts/verificar-tests-ubicacion.sh` y
`build_app.py`. Los comandos de la sección "Reproducir un análisis" describen la
forma de invocación prevista y quedarán operativos en cuanto el script se
incorpore.

## Convención de las tres carpetas

El flujo va siempre en una dirección: `raw/` → `processed/` → `analysis/`.
Ninguna etapa escribe hacia atrás.

### `data/raw/` — datos de referencia sin modificar

Contiene los datos tal como se obtuvieron, sin ninguna transformación. Para
ChuspaCalc, el origen son valores de referencia tomados de fuentes externas
contra los cuales se contrasta la precisión de las herramientas: tablas de
normas técnicas, resultados publicados en bibliografía de ingeniería y casos
resueltos a mano.

Reglas de la carpeta:

- Los archivos nunca se editan. Si una fuente cambia, se agrega una versión
  nueva con la fecha en el nombre.
- Cada archivo se acompaña de su procedencia, ya sea en un `.md` junto al dato
  o en una columna de origen dentro del propio archivo.
- Formatos habituales: `.csv` y `.json`.

### `data/processed/` — datos normalizados y listos para calcular

Contiene el resultado de limpiar y normalizar lo que está en `raw/`: unificar
unidades, descartar filas incompletas, renombrar columnas al vocabulario del
proyecto y convertir a un formato uniforme.

Reglas de la carpeta:

- Todo archivo aquí se puede regenerar desde `raw/`. Si se borra, se vuelve a
  producir ejecutando el procesamiento.
- No se agregan datos nuevos en esta etapa: solo se transforma lo que ya está
  en `raw/`.
- Las unidades quedan explícitas en el nombre de la columna, por ejemplo
  `area_m2` o `tension_v`, de modo que no haya ambigüedad al comparar.

### `data/analysis/` — reportes generados

Contiene la salida de los análisis: los reportes que comparan el resultado de
las herramientas de ChuspaCalc contra los valores de referencia.

Reglas de la carpeta:

- El contenido es derivado y reproducible. Siempre se puede volver a generar
  desde `processed/`.
- Los reportes llevan la fecha de generación en el nombre para poder comparar
  corridas distintas.
- Este `README.md` es el único archivo que se mantiene a mano.

## Esquema JSON de los reportes de benchmarks

Los reportes se guardan en JSON con esta estructura. El objeto raíz tiene dos
claves: `meta`, con las condiciones de la corrida, y `resultados`, con una
entrada por herramienta evaluada.

```json
{
  "meta": {
    "fecha": "2026-11-29T18:40:00",
    "version_chuspacalc": "0.1.0",
    "python": "3.12.1",
    "sistema": "Windows 11",
    "fuente_datos": "data/processed/referencia_civil_normalizada.csv",
    "repeticiones": 1000
  },
  "resultados": [
    {
      "herramienta": "calcular_esfuerzo_axial",
      "modulo": "chuspacalc.modulos.civil.esfuerzo_axial",
      "casos": 24,
      "error_relativo_max": 2.1e-13,
      "error_relativo_medio": 4.7e-15,
      "casos_fuera_de_tolerancia": 0,
      "tolerancia": 1e-9,
      "tiempo_medio_us": 1.84
    }
  ]
}
```

Significado de cada campo de `resultados`:

| Campo | Qué contiene |
|---|---|
| `herramienta` | Nombre de la función pública evaluada |
| `modulo` | Ruta de importación completa de esa función |
| `casos` | Cantidad de casos de referencia comparados |
| `error_relativo_max` | Mayor error relativo observado entre todos los casos |
| `error_relativo_medio` | Promedio de los errores relativos |
| `casos_fuera_de_tolerancia` | Casos cuyo error relativo supera `tolerancia` |
| `tolerancia` | Umbral de error relativo aceptado para esta herramienta |
| `tiempo_medio_us` | Tiempo medio de ejecución en microsegundos |

El campo decisivo es `casos_fuera_de_tolerancia`: mientras valga `0`, la
herramienta reproduce los valores de referencia dentro del margen acordado.

Los tiempos de ejecución de referencia, medidos por separado, están en
[`docs/benchmarks.md`](../../docs/benchmarks.md).

## Reproducir un análisis

Desde la raíz del repositorio, con el entorno virtual activado y el paquete
instalado en modo editable:

```bash
python -m venv .venv
source .venv/bin/activate        # en Windows: .venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
pip install -e .
```

Luego se ejecuta el análisis indicando el dataset normalizado de entrada y el
reporte de salida:

```bash
python scripts/analisis_precision_herramientas.py \
    --entrada data/processed/referencia_civil_normalizada.csv \
    --salida data/analysis/precision-2026-11-29.json
```

El script recorre cada caso del dataset, invoca la herramienta correspondiente
de `src/chuspacalc/modulos/`, compara el resultado contra el valor de
referencia y escribe el reporte con el esquema de la sección anterior.

## Leer el reporte generado

Para una revisión rápida desde la terminal, basta con listar las herramientas
que quedaron fuera de tolerancia:

```bash
python -c "import json; d=json.load(open('data/analysis/precision-2026-11-29.json')); print('\n'.join(f\"{r['herramienta']}: {r['casos_fuera_de_tolerancia']} de {r['casos']} fuera de tolerancia (error max {r['error_relativo_max']:.2e})\" for r in d['resultados']))"
```

Salida esperada cuando todas las herramientas reproducen los valores de
referencia:

```text
calcular_esfuerzo_axial: 0 de 24 fuera de tolerancia (error max 2.10e-13)
calcular_volumen_excavacion: 0 de 18 fuera de tolerancia (error max 0.00e+00)
volumen_areas_extremas: 0 de 12 fuera de tolerancia (error max 1.11e-16)
```

Una línea con un número distinto de cero señala que esa herramienta se apartó
de los valores de referencia más allá de su tolerancia, y conviene revisar el
módulo correspondiente antes de publicar una versión.

Para comparar dos corridas, se contrastan los campos `error_relativo_max` de
ambos reportes: un aumento entre una fecha y la siguiente indica una regresión
numérica introducida en ese intervalo.
