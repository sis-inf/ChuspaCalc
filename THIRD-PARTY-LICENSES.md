# Licencias de terceros

ChuspaCalc se distribuye bajo la licencia [MIT](LICENSE). Este documento lista las
dependencias directas declaradas en `pyproject.toml`, la licencia de cada una, su
compatibilidad con MIT y las obligaciones que aparecen al distribuir binarios
empaquetados con PyInstaller.

> Este documento es informativo y no constituye asesoría legal. Las licencias
> vigentes son las publicadas por cada proyecto; verifícalas al actualizar versiones.

## Resumen

### Dependencias de ejecución (`[project].dependencies`)

| Paquete | Licencia | Compatible con MIT | Obligación principal al distribuir |
|---|---|---|---|
| [PySide6](https://pypi.org/project/PySide6/) | `LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only` (o comercial) | Sí, usándola bajo LGPLv3 | Ver [sección PySide6](#pyside6-lgplv3-y-distribución-empaquetada) |
| [PyYAML](https://github.com/yaml/pyyaml) | [MIT](https://opensource.org/license/mit) | Sí | Conservar el aviso de copyright y la licencia |
| [argcomplete](https://github.com/kislyuk/argcomplete) | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) | Sí | Conservar la licencia y los avisos (`NOTICE`, si existe) |

### Dependencias de desarrollo (`[project.optional-dependencies].dev`)

Estas dependencias no se distribuyen con la aplicación, salvo PyInstaller, que
genera el ejecutable pero no se incluye en él.

| Paquete | Licencia | Compatible con MIT | Notas |
|---|---|---|---|
| [pytest](https://github.com/pytest-dev/pytest) | [MIT](https://opensource.org/license/mit) | Sí | Solo desarrollo |
| [pytest-qt](https://github.com/pytest-dev/pytest-qt) | [MIT](https://opensource.org/license/mit) | Sí | Solo desarrollo |
| [ruff](https://github.com/astral-sh/ruff) | [MIT](https://opensource.org/license/mit) | Sí | Solo desarrollo |
| [flake8](https://github.com/PyCQA/flake8) | [MIT](https://opensource.org/license/mit) | Sí | Solo desarrollo |
| [Flake8-pyproject](https://github.com/john-hen/Flake8-pyproject) | [MIT](https://opensource.org/license/mit) | Sí | Solo desarrollo |
| [PyInstaller](https://pyinstaller.org/en/stable/license.html) | [GPL-2.0](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html) con excepción para aplicaciones empaquetadas (algunos archivos bajo [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)) | Sí, como herramienta de construcción | Ver [sección PyInstaller](#pyinstaller) |

## PySide6: LGPLv3 y distribución empaquetada

PySide6 (Qt for Python) se ofrece con licencia de código abierto
`LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only` y con licencia comercial de
[The Qt Company](https://www.qt.io/licensing/). ChuspaCalc la usa **bajo LGPLv3**.

### Compatibilidad con MIT

- Una aplicación MIT puede depender de una biblioteca LGPLv3 que se enlaza de forma
  dinámica (en Python, mediante `import`). El código de ChuspaCalc **sigue siendo MIT**.
- La LGPLv3 aplica a PySide6 y a Qt, no al código de ChuspaCalc.
- No se debe elegir GPL para PySide6: la GPL obligaría a licenciar toda la aplicación
  como GPL, lo que sería incompatible con MIT.

### Obligaciones al distribuir un ejecutable con PyInstaller

Al entregar un binario que incluye PySide6 y las bibliotecas de Qt, se debe:

1. **Incluir el texto de la LGPLv3** y un aviso de que la aplicación usa PySide6/Qt
   bajo esa licencia. Textos oficiales:
   [LGPLv3](https://www.gnu.org/licenses/lgpl-3.0.html) y
   [GPLv3](https://www.gnu.org/licenses/gpl-3.0.html) (la LGPLv3 la referencia).
2. **Ofrecer el código fuente** de las versiones de PySide6 y Qt incluidas, o indicar
   dónde obtenerlas (por ejemplo, [PyPI](https://pypi.org/project/PySide6/) y
   [doc.qt.io/qtforpython-6](https://doc.qt.io/qtforpython-6/)). Las modificaciones
   propias a PySide6/Qt, si las hubiera, deben publicarse bajo LGPLv3.
3. **Permitir reemplazar la biblioteca** (derecho de "relinking"): el usuario debe
   poder usar una versión modificada de PySide6/Qt con la aplicación.
4. **No impedir la ingeniería inversa** necesaria para depurar esas modificaciones:
   los términos de ChuspaCalc no deben prohibirla respecto a la parte LGPL.
5. **Conservar los avisos de copyright** de PySide6 y Qt.

### Implicaciones del empaquetado actual

`chuspacalc.spec` genera un ejecutable de **un solo archivo** (`EXE` sin `COLLECT`) con
`upx=True`. En ese modo las bibliotecas de Qt quedan dentro del `.exe` y se extraen a
un directorio temporal al ejecutar, lo que dificulta que el usuario las reemplace.
Para facilitar el cumplimiento se recomienda:

- Preferir un empaquetado en **carpeta** (`onedir`, con `COLLECT`), donde las DLL de
  Qt/PySide6 son archivos separados y reemplazables, o documentar el procedimiento para
  reconstruir el ejecutable con otra versión de PySide6.
- Publicar en cada release las **instrucciones de reconstrucción** (`build_app.py` y
  `chuspacalc.spec`) junto con el código de ChuspaCalc.
- Incluir una copia de este archivo y de los textos de licencia dentro del paquete
  distribuido.

### Alternativa

Quien no pueda cumplir estas condiciones debe adquirir una licencia comercial de Qt for
Python. Detalles en la [documentación de uso comercial](https://doc.qt.io/qtforpython-6/commercial/index.html).

## PyInstaller

PyInstaller se distribuye con licencia GPL-2.0 y una excepción que permite usarlo para
empaquetar aplicaciones con cualquier licencia. Según su
[documentación oficial](https://pyinstaller.org/en/stable/license.html), el ejecutable
generado puede distribuirse con la licencia que se desee, siempre que se respeten las
licencias de las dependencias incluidas (en este proyecto, principalmente PySide6).
No es necesario incluir la licencia de PyInstaller en la aplicación. Las modificaciones
al propio PyInstaller sí quedan sujetas a los términos de la GPL.

## PyYAML y argcomplete

- **PyYAML (MIT):** incluir el aviso de copyright y el texto de la licencia MIT al
  redistribuir el paquete dentro del binario.
- **argcomplete (Apache-2.0):** incluir una copia de la licencia, conservar los avisos
  de copyright y, si el paquete trae un archivo `NOTICE`, reproducirlo.

## Textos oficiales de las licencias

- MIT: <https://opensource.org/license/mit>
- Apache License 2.0: <https://www.apache.org/licenses/LICENSE-2.0>
- GNU LGPL v3.0: <https://www.gnu.org/licenses/lgpl-3.0.html>
- GNU GPL v3.0: <https://www.gnu.org/licenses/gpl-3.0.html>
- GNU GPL v2.0: <https://www.gnu.org/licenses/old-licenses/gpl-2.0.html>
- Licencia de PyInstaller: <https://pyinstaller.org/en/stable/license.html>
- Licencias de Qt for Python: <https://doc.qt.io/qtforpython-6/commercial/index.html>

## Mantenimiento

Al agregar o actualizar dependencias en `pyproject.toml`, actualiza este archivo en el
mismo Pull Request.
