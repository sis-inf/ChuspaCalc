"""Pruebas del despacho entre CLI y GUI del punto de entrada del ejecutable."""

import sys
from unittest.mock import Mock

import pytest

from chuspacalc import app


@pytest.mark.parametrize("argumentos", [["--version"], ["listar"]])
def test_con_argumentos_ejecuta_la_cli(
    monkeypatch: pytest.MonkeyPatch, argumentos: list[str]
) -> None:
    """Con argumentos se llama a la CLI y no se abre la interfaz gráfica."""
    cli_falsa, gui_falsa = Mock(), Mock()
    monkeypatch.setattr("chuspacalc.cli.main", cli_falsa)
    monkeypatch.setattr(app, "main", gui_falsa)
    monkeypatch.setattr(sys, "argv", ["chuspacalc", *argumentos])

    app.despachar()

    cli_falsa.assert_called_once_with()
    gui_falsa.assert_not_called()


def test_sin_argumentos_abre_la_gui(monkeypatch: pytest.MonkeyPatch) -> None:
    """Sin argumentos se abre la interfaz gráfica."""
    cli_falsa, gui_falsa = Mock(), Mock()
    monkeypatch.setattr("chuspacalc.cli.main", cli_falsa)
    monkeypatch.setattr(app, "main", gui_falsa)
    monkeypatch.setattr(sys, "argv", ["chuspacalc"])

    app.despachar()

    gui_falsa.assert_called_once_with()
    cli_falsa.assert_not_called()
