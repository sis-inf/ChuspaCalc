"""Pruebas unitarias para validación de escala de fuente en config/loader.py."""

import pytest

from chuspacalc.config import loader


def test_load_font_scale_rechaza_booleanos(tmp_path, monkeypatch):
    config_file = tmp_path / "config.yaml"
    config_file.write_text("font_scale: true\n", encoding="utf-8")
    monkeypatch.setattr(loader, "_get_config_path", lambda: config_file)

    assert loader.load_font_scale() == loader.DEFAULT_FONT_SCALE


def test_load_font_scale_acepta_opciones_numericas(tmp_path, monkeypatch):
    config_file = tmp_path / "config.yaml"
    config_file.write_text("font_scale: 1.25\n", encoding="utf-8")
    monkeypatch.setattr(loader, "_get_config_path", lambda: config_file)

    assert loader.load_font_scale() == 1.25


def test_save_font_scale_rechaza_booleanos(tmp_path, monkeypatch):
    config_file = tmp_path / "config.yaml"
    monkeypatch.setattr(loader, "_get_config_path", lambda: config_file)

    with pytest.raises(ValueError):
        loader.save_font_scale(True)  # type: ignore[arg-type]
