"""Pruebas de integración de los exportadores y del parser CSV."""

import json
from pathlib import Path

import pytest

from chuspacalc.io import exportador_json, exportador_latex, exportador_markdown
from chuspacalc.io.csv_parser import parse_csv
from chuspacalc.io.plantilla_exportacion import PlantillaExportacion
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion

pytestmark = pytest.mark.integration


def test_json_resultado_utf8(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    datos = {
        "herramienta": "Cálculo de tensión",
        "parametros": {"corriente": 3, "resistencia": 4},
        "resultado": 12,
        "unidad": "Ω",
        "descripcion": "Área, ángulo y medición",
    }
    ruta = tmp_path / "resultados" / "resultado.json"

    exportador_json.exportar_resultado(datos, ruta.name)

    assert ruta.is_file()
    contenido = ruta.read_text(encoding="utf-8")
    assert json.loads(contenido) == datos
    assert "Cálculo de tensión" in contenido
    assert "Ω" in contenido


def test_json_lista_resultados(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    datos = [
        {"nombre": "Área", "resultado": 25},
        {"nombre": "Perímetro", "resultado": 20},
    ]
    ruta = tmp_path / "lista.json"

    exportador_json.exportar_lista(datos, ruta.name)

    assert json.loads(ruta.read_text(encoding="utf-8")) == datos


@pytest.mark.parametrize("datos", [{}, []])
def test_json_datos_vacios(tmp_path: Path, datos: object, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta = tmp_path / "vacio.json"

    if isinstance(datos, dict):
        exportador_json.exportar_resultado(datos, ruta.name)
    else:
        exportador_json.exportar_lista(datos, ruta.name)

    assert json.loads(ruta.read_text(encoding="utf-8")) == datos


def test_json_sobrescritura(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta = tmp_path / "resultado.json"
    original = {"resultado": 10}
    nuevo = {"resultado": 20}

    exportador_json.exportar_resultado(original, ruta.name)

    with pytest.raises(FileExistsError):
        exportador_json.exportar_resultado(nuevo, ruta.name)

    assert json.loads(ruta.read_text(encoding="utf-8")) == original

    exportador_json.exportar_resultado(
        nuevo, ruta.name, sobreescribir=True
    )

    assert json.loads(ruta.read_text(encoding="utf-8")) == nuevo


def test_json_datos_no_serializables(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta = tmp_path / "invalido.json"

    with pytest.raises(ErrorValidacion):
        exportador_json.exportar_resultado(
            {"resultado": {1, 2, 3}}, ruta.name
        )

    assert not ruta.exists()


def test_json_tipo_invalido(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta = tmp_path / "invalido.json"

    with pytest.raises(ErrorValidacion):
        exportador_json.exportar_resultado([], ruta.name)

    assert not ruta.exists()


def test_json_conserva_archivo_ante_error(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta = tmp_path / "resultado.json"
    datos = {"resultado": 15}

    exportador_json.exportar_resultado(datos, ruta.name)

    with pytest.raises(ErrorValidacion):
        exportador_json.exportar_resultado(
            {"resultado": object()}, ruta.name, sobreescribir=True
        )

    assert json.loads(ruta.read_text(encoding="utf-8")) == datos


def test_latex_tabla_con_formula(tmp_path: Path) -> None:
    ruta = tmp_path / "resultado.tex"
    formula = r"A = b \cdot h"

    contenido = exportador_latex.exportar_tabla(
        {"Base": 5, "Altura": 4}, 20, formula
    )
    ruta.write_text(contenido, encoding="utf-8")
    texto = ruta.read_text(encoding="utf-8")

    assert r"\begin{tabular}" in texto
    assert r"\end{tabular}" in texto
    assert "Base & 5" in texto
    assert "Altura & 4" in texto
    assert "Resultado & 20" in texto
    assert formula in texto


def test_latex_caracteres_especiales(tmp_path: Path) -> None:
    ruta = tmp_path / "especiales.tex"
    contenido = exportador_latex.exportar_tabla(
        {"Área_1": "50%", "A&B": "$20", "Código#": "Ω"},
        "Medición",
    )

    ruta.write_text(contenido, encoding="utf-8")
    texto = ruta.read_text(encoding="utf-8")

    assert r"Área\_1 & 50\%" in texto
    assert r"A\&B & \$20" in texto
    assert r"Código\# & Ω" in texto
    assert "Resultado & Medición" in texto


def test_latex_parametros_vacios(tmp_path: Path) -> None:
    ruta = tmp_path / "vacio.tex"
    contenido = exportador_latex.exportar_tabla({}, 0)

    ruta.write_text(contenido, encoding="utf-8")
    texto = ruta.read_text(encoding="utf-8")

    assert "Resultado & 0" in texto
    assert r"\end{tabular}" in texto


@pytest.mark.parametrize(
    "resultado", [None, True, float("inf"), float("nan")]
)
def test_latex_resultado_invalido(
    tmp_path: Path, resultado: object
) -> None:
    ruta = tmp_path / "invalido.tex"

    with pytest.raises(ErrorValidacion):
        ruta.write_text(
            exportador_latex.exportar_tabla({}, resultado),
            encoding="utf-8",
        )

    assert not ruta.exists()


def test_markdown_resultado_utf8(tmp_path: Path) -> None:
    ruta = tmp_path / "resultado.md"
    contenido = exportador_markdown.exportar_markdown(
        "Cálculo de área",
        {"Base": 5, "Altura": 4},
        20,
        descripcion="Área del rectángulo",
        unidad="m²",
    )

    ruta.write_text(contenido, encoding="utf-8")
    texto = ruta.read_text(encoding="utf-8")

    assert "# Cálculo de área" in texto
    assert "| Base | 5 |" in texto
    assert "| Altura | 4 |" in texto
    assert "**Área del rectángulo**" in texto
    assert "20 m²" in texto


def test_markdown_tabla_caracteres_especiales(tmp_path: Path) -> None:
    ruta = tmp_path / "tabla.md"
    contenido = exportador_markdown.exportar_tabla(
        "Mediciones",
        ["Parámetro", "Valor"],
        [["A|B", "Línea 1\nLínea 2"], ["Resistencia", "4 Ω"]],
    )

    ruta.write_text(contenido, encoding="utf-8")
    texto = ruta.read_text(encoding="utf-8")

    assert "| Parámetro | Valor |" in texto
    assert r"| A\|B | Línea 1 Línea 2 |" in texto
    assert "| Resistencia | 4 Ω |" in texto


def test_markdown_tabla_vacia(tmp_path: Path) -> None:
    ruta = tmp_path / "vacio.md"
    contenido = exportador_markdown.exportar_tabla(
        "Tabla vacía", ["Nombre", "Valor"], []
    )

    ruta.write_text(contenido, encoding="utf-8")
    texto = ruta.read_text(encoding="utf-8")

    assert "## Tabla vacía" in texto
    assert "| Nombre | Valor |" in texto
    assert "| --- | --- |" in texto
    assert len(texto.strip().splitlines()) == 4


def test_markdown_codigo_y_lista(tmp_path: Path) -> None:
    ruta = tmp_path / "procedimiento.md"
    codigo = exportador_markdown.exportar_codigo(
        "Operación", "area = 5 * 4"
    )
    lista = exportador_markdown.exportar_lista(
        "Pasos", ["Multiplicar", "Obtener resultado"], ordenada=True
    )

    ruta.write_text(codigo + lista, encoding="utf-8")
    texto = ruta.read_text(encoding="utf-8")

    assert "```python" in texto
    assert "area = 5 * 4" in texto
    assert "1. Multiplicar" in texto
    assert "2. Obtener resultado" in texto


def test_markdown_fila_incompatible(tmp_path: Path) -> None:
    ruta = tmp_path / "invalido.md"

    with pytest.raises(ErrorValidacion):
        ruta.write_text(
            exportador_markdown.exportar_tabla(
                "Tabla", ["A", "B"], [[1]]
            ),
            encoding="utf-8",
        )

    assert not ruta.exists()


def test_markdown_titulo_vacio(tmp_path: Path) -> None:
    ruta = tmp_path / "invalido.md"

    with pytest.raises(ErrorValidacion):
        ruta.write_text(
            exportador_markdown.exportar_markdown("", {}, 10),
            encoding="utf-8",
        )

    assert not ruta.exists()


@pytest.mark.parametrize("formato", ["json", "latex", "markdown"])
def test_plantilla_guardar_y_cargar(
    tmp_path: Path, formato: str
, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta = tmp_path / "plantilla.json"
    plantilla = PlantillaExportacion(
        formato=formato,
        incluir_pasos=True,
        campos=["Área", "Tensión", "Resultado"],
    )

    exportador_json.exportar_resultado(
        plantilla.guardar(), ruta.name
    )
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    recuperada = PlantillaExportacion.cargar(datos)

    assert recuperada.formato == formato
    assert recuperada.incluir_pasos is True
    assert recuperada.campos == ["Área", "Tensión", "Resultado"]
    assert recuperada.guardar() == plantilla.guardar()


def test_plantilla_actualizar_y_copiar(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta = tmp_path / "plantilla.json"
    original = PlantillaExportacion(campos=["Área"])
    copia = original.copiar()

    copia.actualizar(
        formato="markdown",
        incluir_pasos=True,
        campos=["Área", "Perímetro"],
    )

    exportador_json.exportar_resultado(copia.guardar(), ruta.name)
    recuperada = PlantillaExportacion.cargar(
        json.loads(ruta.read_text(encoding="utf-8"))
    )

    assert original.formato == "json"
    assert original.campos == ["Área"]
    assert recuperada.formato == "markdown"
    assert recuperada.incluir_pasos is True
    assert recuperada.campos == ["Área", "Perímetro"]


def test_plantilla_datos_vacios(tmp_path: Path) -> None:
    ruta = tmp_path / "plantilla.json"
    ruta.write_text("{}", encoding="utf-8")

    plantilla = PlantillaExportacion.cargar(
        json.loads(ruta.read_text(encoding="utf-8"))
    )

    assert plantilla.formato == "json"
    assert plantilla.incluir_pasos is False
    assert plantilla.campos == []


@pytest.mark.parametrize(
    "datos",
    [
        {"formato": "xml"},
        {"campos": "Área"},
        {"incluir_pasos": "si"},
    ],
)
def test_plantilla_invalida(tmp_path: Path, datos: dict, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta = tmp_path / "invalida.json"
    exportador_json.exportar_resultado(datos, ruta.name)

    with pytest.raises(ErrorValidacion):
        PlantillaExportacion.cargar(
            json.loads(ruta.read_text(encoding="utf-8"))
        )


def test_csv_con_encabezados_utf8(tmp_path: Path) -> None:
    ruta = tmp_path / "datos.csv"
    ruta.write_text(
        'nombre,valor\n"Área, total",25\nTensión,12\n',
        encoding="utf-8",
    )

    assert parse_csv(ruta) == [
        {"nombre": "Área, total", "valor": "25"},
        {"nombre": "Tensión", "valor": "12"},
    ]


def test_csv_delimitador_personalizado(tmp_path: Path) -> None:
    ruta = tmp_path / "datos.csv"
    ruta.write_text("nombre;valor\nÁrea;25\n", encoding="utf-8")

    assert parse_csv(ruta, delimiter=";") == [
        {"nombre": "Área", "valor": "25"}
    ]


def test_csv_sin_encabezados(tmp_path: Path) -> None:
    ruta = tmp_path / "datos.csv"
    ruta.write_text("1,2,3\n4,5,6\n", encoding="utf-8")

    assert parse_csv(ruta, has_header=False) == [
        ["1", "2", "3"],
        ["4", "5", "6"],
    ]


def test_csv_codificacion_latin1(tmp_path: Path) -> None:
    ruta = tmp_path / "datos.csv"
    ruta.write_text("nombre,valor\nÁrea,25\n", encoding="latin-1")

    assert parse_csv(ruta) == [
        {"nombre": "Área", "valor": "25"}
    ]


def test_csv_archivo_vacio(tmp_path: Path) -> None:
    ruta = tmp_path / "vacio.csv"
    ruta.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="vacío"):
        parse_csv(ruta)

    assert parse_csv(ruta, has_header=False) == []


def test_csv_solo_encabezados(tmp_path: Path) -> None:
    ruta = tmp_path / "datos.csv"
    ruta.write_text("nombre,valor\n", encoding="utf-8")

    assert parse_csv(ruta) == []


@pytest.mark.parametrize(
    ("contenido", "mensaje"),
    [
        ("nombre,valor\nÁrea\n", "campos"),
        ("nombre,valor\nÁrea,25,30\n", "campos"),
        ("nombre,nombre\nÁrea,25\n", "duplicado"),
        ("nombre,\nÁrea,25\n", "vacío"),
        ('nombre,valor\n"Área,25\n', "CSV inválido"),
    ],
)
def test_csv_malformado(
    tmp_path: Path, contenido: str, mensaje: str
) -> None:
    ruta = tmp_path / "malformado.csv"
    ruta.write_text(contenido, encoding="utf-8")

    with pytest.raises(ValueError, match=mensaje):
        parse_csv(ruta)


def test_csv_archivo_inexistente(tmp_path: Path) -> None:
    ruta = tmp_path / "inexistente.csv"

    with pytest.raises(FileNotFoundError):
        parse_csv(ruta)


def test_integracion_csv_a_exportadores(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    ruta_csv = tmp_path / "entrada.csv"
    ruta_json = tmp_path / "salida.json"
    ruta_latex = tmp_path / "salida.tex"
    ruta_md = tmp_path / "salida.md"

    ruta_csv.write_text(
        "parametro,valor\nBase,5\nAltura,4\n",
        encoding="utf-8",
    )

    registros = parse_csv(ruta_csv)
    parametros = {
        fila["parametro"]: int(fila["valor"])
        for fila in registros
    }
    resultado = parametros["Base"] * parametros["Altura"]

    exportador_json.exportar_resultado(
        {"parametros": parametros, "resultado": resultado},
        ruta_json.name,
    )
    ruta_latex.write_text(
        exportador_latex.exportar_tabla(parametros, resultado),
        encoding="utf-8",
    )
    ruta_md.write_text(
        exportador_markdown.exportar_markdown(
            "Cálculo de área", parametros, resultado
        ),
        encoding="utf-8",
    )

    assert json.loads(ruta_json.read_text(encoding="utf-8")) == {
        "parametros": {"Base": 5, "Altura": 4},
        "resultado": 20,
    }

    latex = ruta_latex.read_text(encoding="utf-8")
    markdown = ruta_md.read_text(encoding="utf-8")

    assert "Base & 5" in latex
    assert "Altura & 4" in latex
    assert "Resultado & 20" in latex
    assert "| Base | 5 |" in markdown
    assert "| Altura | 4 |" in markdown
    assert "\n20\n" in markdown
