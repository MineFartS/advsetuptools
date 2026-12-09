from importlib.util import (
    spec_from_file_location,
    module_from_spec
)
from pathlib import Path
from sys import modules

__all__ = [
    "remote_import",
]

def remote_import(name:str, file:str|Path):
    spec = spec_from_file_location(name, file)
    mod = module_from_spec(spec)
    modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

