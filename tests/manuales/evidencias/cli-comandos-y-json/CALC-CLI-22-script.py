import argparse, sys, types
from unittest.mock import patch
import chuspacalc.cli as cli

mod = types.ModuleType("chuspacalc.modulos.Demo")
mod.ejecutar = lambda **kw: {"suma": kw["a"] + kw["b"]}
sys.modules["chuspacalc.modulos.Demo"] = mod

args = argparse.Namespace(herramienta="Demo", json=False, a=2, b=3)
with patch.object(cli, "obtener_modulos_disponibles", return_value={"Demo"}):
    cli.ejecutar_herramienta(args)
