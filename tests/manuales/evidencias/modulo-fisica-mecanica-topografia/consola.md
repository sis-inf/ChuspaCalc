# Evidencias de consola del #2670

Commit `135fdb94e36e3f4f000d61d0096923723de8e9b1`. Desde la raíz del clon en Bash, con el entorno virtual del proyecto:

```console
$ source .venv/bin/activate
$ export PYTHONPATH="$PWD/src" PYTHONDONTWRITEBYTECODE=1
$ python -c "import chuspacalc; print(chuspacalc.__file__)"
/home/aaraonmh24/Resolu/ChuspaCalc/src/chuspacalc/__init__.py
```

## CALC-FIS-01

```console
$ python -c "from chuspacalc.modulos.fisica.dilatacion_lineal import calcular_dilatacion_lineal as c; print(c(2, 0.000012, 50))"
0.0012000000000000001
```

Código de salida `0`.

## CALC-FIS-02

```console
$ python -c "from chuspacalc.modulos.fisica.energia_cinetica import calcular_energia_cinetica as c; print(c(10, 5))"
125.0
```

Código de salida `0`.

## CALC-FIS-03

```console
$ python -c "from chuspacalc.modulos.fisica.energia_cinetica import calcular_energia_cinetica as c; print(c(10, 0))"
0.0
```

Código de salida `0`.

## CALC-FIS-04

```console
$ python -c "from chuspacalc.modulos.fisica.fuerza_elastica import calcular_fuerza_elastica as c; print(c(200, 0.05))"
-10.0
```

Código de salida `0`.

## CALC-FIS-05

```console
$ python -c "from chuspacalc.modulos.fisica.fuerza_peso import calcular_fuerza_peso as c; print(c(10, 9.81))"
98.10000000000001
```

Código de salida `0`.

## CALC-FIS-06

```console
$ python -c "from chuspacalc.modulos.fisica.presion_hidrostatica import calcular_presion_hidrostatica as c; print(c(1000, 9.81, 2))"
19620.0
```

Código de salida `0`.

## CALC-FIS-07

```console
$ python -c "from chuspacalc.modulos.fisica.presion_hidrostatica import calcular_presion_hidrostatica as c; print(c(1000, 9.81, 0))"
0.0
```

Código de salida `0`.

## CALC-FIS-08

```console
$ python -c "from chuspacalc.modulos.fisica.torque import calcular_torque as c; print(c(10, 2, 90))"
20.0
```

Código de salida `0`.

## CALC-FIS-09

```console
$ python -c "from chuspacalc.modulos.fisica.trabajo_mecanico import calcular_trabajo_mecanico as c; print(c(10, 3, 0))"
30.0
```

Código de salida `0`.

## CALC-FIS-10

```console
$ python -c "from chuspacalc.modulos.fisica.velocidad_media import calcular_velocidad_media as c; print(c(100, 20))"
5.0
```

Código de salida `0`.

## CALC-FIS-11

```console
$ python -c "from chuspacalc.modulos.fisica.velocidad_media import calcular_velocidad_media as c; print(c(100, 0))"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/home/aaraonmh24/Resolu/ChuspaCalc/src/chuspacalc/modulos/fisica/velocidad_media.py", line 40, in calcular_velocidad_media
    raise ValueError("El tiempo debe ser positivo.")
ValueError: El tiempo debe ser positivo.
```

Código de salida `1`.

## CALC-FIS-12

```console
$ python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(10, 2))"
5.0
```

Código de salida `0`.

## CALC-FIS-13

```console
$ python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(10, 0))"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/home/aaraonmh24/Resolu/ChuspaCalc/src/chuspacalc/modulos/mecanica/densidad.py", line 41, in calcular_densidad
    raise ErrorValidacion("El volumen debe ser positivo.")
chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: El volumen debe ser positivo.
```

Código de salida `1`.

## CALC-FIS-14

```console
$ python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(10, -2))"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/home/aaraonmh24/Resolu/ChuspaCalc/src/chuspacalc/modulos/mecanica/densidad.py", line 41, in calcular_densidad
    raise ErrorValidacion("El volumen debe ser positivo.")
chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: El volumen debe ser positivo.
```

Código de salida `1`.

## CALC-FIS-15

```console
$ python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(-10, 2))"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/home/aaraonmh24/Resolu/ChuspaCalc/src/chuspacalc/modulos/mecanica/densidad.py", line 38, in calcular_densidad
    raise ErrorValidacion("La masa no puede ser negativa.")
chuspacalc.modulos.matematicas.error_validacion.ErrorValidacion: La masa no puede ser negativa.
```

Código de salida `1`.

## CALC-FIS-16

```console
$ python -c "from chuspacalc.modulos.mecanica.densidad import calcular_densidad as c; print(c(0, 2))"
0.0
```

Código de salida `0`.

## CALC-FIS-17

```console
$ python -c "from chuspacalc.modulos.topografia.desnivel import calcular_desnivel as c; print(c(100, 125))"
25
```

Código de salida `0`.

## CALC-FIS-18

```console
$ python -c "from chuspacalc.modulos.fisica.velocidad_media import calcular_velocidad_media as c; print(c(100, -5))"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/home/aaraonmh24/Resolu/ChuspaCalc/src/chuspacalc/modulos/fisica/velocidad_media.py", line 40, in calcular_velocidad_media
    raise ValueError("El tiempo debe ser positivo.")
ValueError: El tiempo debe ser positivo.
```

Código de salida `1`.

## CALC-FIS-19

```console
$ python -c "from chuspacalc.core.registry import descubrir_herramientas as d; print([h.__module__ for h in d() if any('.' + area + '.' in h.__module__ for area in ('fisica', 'mecanica', 'topografia'))])"
[]
```

Código de salida `0`.
