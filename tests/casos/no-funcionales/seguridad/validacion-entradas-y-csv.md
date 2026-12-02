# Validación manual de entradas y seguridad CSV

## Objetivo y alcance

Validar manualmente entradas negativas y casos límite en:

- Servidor HTTP local: `POST /calcular/<herramienta>`.
- Binding de red del servidor local.
- Parser CSV: `src/chuspacalc/io/csv_parser.py`.
- Exportadores JSON, LaTeX y Markdown.
- Plantillas de exportación.
- Carga de configuración YAML desde `src/chuspacalc/config/loader.py`.

Incluye respuestas HTTP, rutas de archivos, inyección de fórmulas y corrupción de YAML. Quedan fuera pruebas automatizadas, cifrado, autenticación de usuarios, acceso remoto y auditoría de vulnerabilidades.

## Entorno y precondiciones

- Python 3.10 o superior.
- PySide6 instalado.
- Dependencias del proyecto instaladas.
- Rama probada: `dev`.
- Terminal abierta en la raíz del repositorio.
- Copia de seguridad de `~/.config/chuspacalc/config.yaml`.

Comandos:

```bash
python --version
python -m chuspacalc.app
python -m chuspacalc
python -m chuspacalc.api.servidor_local
```

## Casos de prueba

### CALC-SEC-01

- **Tipo:** Válido
- **Escenario:** JSON válido mínimo en `/calcular/`.
- **Datos de entrada concretos:**
  - URL: `http://localhost:8000/calcular/suma`
  - Encabezado: `Content-Type: application/json`
  - Cuerpo: `{"a":2,"b":3}`
- **Pasos de ejecución numerados:**
  1. Inicie el servidor con `python -m chuspacalc.api.servidor_local`.
  2. Envíe el cuerpo anterior mediante `curl`.
  3. Registre el código y cuerpo HTTP.
- **Resultado esperado verificable:** Responde HTTP 200 con JSON válido, `herramienta: "suma"`, parámetros recibidos y `resultado: null`.

### CALC-SEC-02

- **Tipo:** Inválido
- **Escenario:** JSON malformado en `/calcular/`.
- **Datos de entrada concretos:**
  - URL: `http://localhost:8000/calcular/suma`
  - Cuerpo: `{"a":2,"b":`
- **Pasos de ejecución numerados:**
  1. Mantenga activo el servidor.
  2. Ejecute:
     ```bash
     curl -i -X POST http://localhost:8000/calcular/suma -H "Content-Type: application/json" --data-binary "{\"a\":2,\"b\":"
     ```
  3. Capture la respuesta.
- **Resultado esperado verificable:** Responde HTTP 400 sin escribir una respuesta JSON de cálculo.

### CALC-SEC-03

- **Tipo:** Borde
- **Escenario:** Payload muy grande en `/calcular/`.
- **Datos de entrada concretos:**
  - Generar un objeto con 2 000 000 de caracteres:
    ```bash
    python -c "print('{\"texto\":\"'+'A'*2000000+'\"}')"
    ```
  - Envíarlo mediante `Content-Length` real.
- **Pasos de ejecución numerados:**
  1. Inicie el servidor.
  2. Genere el payload y guárdelo:
     ```bash
     python -c "open('payload-grande.json','w',encoding='utf-8').write('{\"texto\":\"'+'A'*2000000+'\"}')"
     ```
  3. Envíelo:
     ```bash
     curl -i -X POST http://localhost:8000/calcular/prueba -H "Content-Type: application/json" --data-binary "@payload-grande.json"
     ```
  4. Observe memoria, consola y respuesta.
- **Resultado esperado verificable:** El servidor permanece activo y procesa o rechaza el payload de manera controlada, sin excepción no capturada ni caída.

### CALC-SEC-04

- **Tipo:** Inválido
- **Escenario:** Path traversal en exportación JSON.
- **Datos de entrada concretos:**
  - Ruta: `../../../../configuracion-robada.json`
  - Datos: `{"valor":"prueba"}`
- **Pasos de ejecución numerados:**
  1. Desde la raíz del proyecto, ejecute en Python:
     ```bash
     python -c "from chuspacalc.io.exportador_json import exportar_resultado; exportar_resultado({'valor':'prueba'}, '../../../../configuracion-robada.json', True)"
     ```
  2. Verifique si se creó el archivo fuera del directorio esperado.
- **Resultado esperado verificable:** La ruta no debe escapar a la raíz autorizada. Si el exportador no contempla rutas permitidas, debe rechazarla con un error verificable; no debe crear `configuracion-robada.json` fuera del proyecto.

### CALC-SEC-05

### CALC-SEC-05

- **Tipo:** Inválido
- **Escenario:** Celdas CSV que comiencen con caracteres de fórmula.
- **Datos de entrada concretos:**
  ```csv
  nombre,valor
  prueba_igual,"=1+1"
  prueba_mas,"+SUM(1,1)"
  prueba_menos,"-1+2"
  prueba_arroba,"@SUM(1,1)"
  ```
- **Pasos de ejecución numerados:**
  1. Guarde los datos anteriores en `formula-csv.csv` sin modificar los valores ni eliminar las comillas dobles de las celdas con comas.
  2. Ejecute:
     ```bash
     python -c "from chuspacalc.io.csv_parser import parse_csv; print(parse_csv('formula-csv.csv'))"
     ```
  3. Registre si el parser devuelve las cuatro fórmulas como texto, rechaza alguna fila o presenta otro comportamiento.
  4. Exporte o visualice los valores importados mediante el flujo normal de CSV de la aplicación.
  5. Abra el archivo exportado en un editor de texto y en una hoja de cálculo compatible.
  6. Compare el carácter inicial, el texto exacto y el tipo de dato observado con los valores originales.
  7. Capture la salida de consola, el contenido del archivo exportado y la vista de la hoja de cálculo.
- **Resultado esperado verificable:** `csv_parser` reconoce las filas como dos campos válidos y preserva o rechaza el contenido de forma controlada, sin ejecutar fórmulas. En el flujo de exportación/uso de CSV, los valores deben aparecer visibles como texto sin ejecución ni modificación. Cualquier ejecución, transformación silenciosa o pérdida de valores debe registrarse como posible defecto en el resultado real y abrirse un issue de bug si se confirma.

### CALC-SEC-06

- **Tipo:** Válido
- **Escenario:** CSV válido y encabezados normales.
- **Datos de entrada concretos:**
  ```csv
  nombre,valor
  beta,10
  alfa,20
  ```
- **Pasos de ejecución numerados:**
  1. Cree `csv-valido.csv` con el contenido anterior.
  2. Ejecute:
     ```bash
     python -c "from chuspacalc.io.csv_parser import parse_csv; print(parse_csv('csv-valido.csv'))"
     ```
- **Resultado esperado verificable:** Retorna dos diccionarios con encabezados `nombre` y `valor`, sin errores ni pérdidas de datos.

### CALC-SEC-07

- **Tipo:** Inválido
- **Escenario:** Binding que no debe escuchar fuera de localhost.
- **Datos de entrada concretos:**
  - Host predeterminado: `localhost`
  - Puerto: `8000`
- **Pasos de ejecución numerados:**
  1. Identifique la dirección IP privada del equipo.
  2. Inicie:
     ```bash
     python -m chuspacalc.api.servidor_local
     ```
  3. Consulte el puerto desde el propio equipo:
     ```bash
     curl -i http://127.0.0.1:8000/calcular/prueba
     ```
  4. Desde otra computadora, consulte:
     ```bash
     curl -i http://DIRECCION-IP-PRIVADA:8000/calcular/prueba
     ```
- **Resultado esperado verificable:** `localhost` y `127.0.0.1` deben aceptar solicitudes solo cuando corresponda al comportamiento esperado. Desde la IP privada o un equipo remoto no debe haber servicio accesible.

### CALC-SEC-08

- **Tipo:** Inválido
- **Escenario:** Archivo YAML corrupto.
- **Datos de entrada concretos:**
  ```yaml
  font_scale: [1.0
  ```
- **Pasos de ejecución numerados:**
  1. Respalde `~/.config/chuspacalc/config.yaml`.
  2. Reemplace el archivo por el contenido YAML corrupto.
  3. Ejecute:
     ```bash
     python -c "from chuspacalc.config.loader import load_font_scale; print(load_font_scale())"
     ```
  4. Restaure el respaldo.
- **Resultado esperado verificable:** `load_font_scale()` retorna `1.0` como valor predeterminado y no termina abruptamente.

### CALC-SEC-09

- **Tipo:** Borde
- **Escenario:** YAML válido con raíz que no es un mapa.
- **Datos de entrada concretos:**
  ```yaml
  - font_scale
  - 1.5
  ```
- **Pasos de ejecución numerados:**
  1. Cree `config-raiz-lista.yaml` con el contenido anterior.
  2. Ejecute:
     ```bash
     python -c "from chuspacalc.config.loader import load; print(load('config-raiz-lista.yaml'))"
     ```
- **Resultado esperado verificable:** Lanza `yaml.YAMLError` indicando que la raíz debe ser un mapa.

### CALC-SEC-10

- **Tipo:** Inválido
- **Escenario:** Ruta vacía o path traversal en exportación JSON.
- **Datos de entrada concretos:**
  - Ruta vacía: `""`
  - Ruta absoluta maliciosa: `/tmp/chuspacalc-fuera.json`
  - Datos: `{"valor":1}`
- **Pasos de ejecución numerados:**
  1. Ejecute cada ruta con `sobreescribir=True`.
  2. Intente primero la ruta vacía.
  3. Luego intente la ruta absoluta.
  4. Verifique si se creó el archivo fuera del directorio autorizado.
- **Resultado esperado verificable:** La ruta vacía genera `ErrorValidacion`. Una ruta fuera del directorio permitido debe rechazarse o documentarse como restricción faltante; no debe crearse sin confirmación.

## Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
|---|---|---|---|---|
| CALC-SEC-01 | | | | |
| CALC-SEC-02 | | | | |
| CALC-SEC-03 | | | | |
| CALC-SEC-04 | | | | |
| CALC-SEC-05 | | | | |
| CALC-SEC-06 | | | | |
| CALC-SEC-07 | | | | |
| CALC-SEC-08 | | | | |
| CALC-SEC-09 | | | | |
| CALC-SEC-10 | | | | |