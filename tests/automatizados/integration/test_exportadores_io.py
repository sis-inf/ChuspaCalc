import json
import pytest

from chuspacalc.io.csv_parser import parse_csv
from chuspacalc.io.exportador_json import exportar_lista, exportar_resultado
from chuspacalc.io.exportador_latex import escapar_latex, exportar_tabla as exportar_tabla_latex
from chuspacalc.io.exportador_markdown import exportar_markdown, exportar_tabla as exportar_tabla_md
from chuspacalc.io.plantilla_exportacion import PlantillaExportacion


def test_exportador_json_roundtrip(tmp_path):
    ruta = tmp_path / "resultado.json"
    datos = {"metodo": "Newton-Raphson", "raiz": 1.4142, "nota": "UTF-8: áéíóú ñ"}
    exportar_resultado(datos, str(ruta))
    cargado = json.loads(ruta.read_text(encoding="utf-8"))
    assert cargado["metodo"] == "Newton-Raphson"
    assert cargado["nota"] == "UTF-8: áéíóú ñ"

    ruta_lista = tmp_path / "lista.json"
    exportar_lista([{"x": 1}, {"x": 2}], str(ruta_lista))
    assert len(json.loads(ruta_lista.read_text(encoding="utf-8"))) == 2


def test_exportador_latex_y_markdown():
    assert "\\&" in escapar_latex("A & B")
    tex = exportar_tabla_latex({"x": 1}, 0.5)
    assert "\\begin{tabular}" in tex and "0.5" in tex

    md = exportar_markdown("Reporte", {"x": 1}, "áéíóú")
    assert "# Reporte" in md and "áéíóú" in md
    tabla = exportar_tabla_md("Tabla", ["Iter", "Error"], [[1, "0.01"]])
    assert "| Iter | Error |" in tabla


def test_plantilla_exportacion():
    p = PlantillaExportacion(formato="json", campos=["raiz", "iteraciones"], incluir_pasos=True)
    assert p.formato == "json"
    assert p.incluir_pasos is True


def test_csv_parser_valido_y_negativo(tmp_path):
    csv_ok = tmp_path / "datos.csv"
    csv_ok.write_text("x,y\n1,2\n3,4\n", encoding="utf-8")
    filas = parse_csv(str(csv_ok))
    assert len(filas) == 2

    csv_vacio = tmp_path / "vacio.csv"
    csv_vacio.write_text("", encoding="utf-8")
    with pytest.raises(Exception):
        parse_csv(str(csv_vacio))
