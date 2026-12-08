# Copyright (c) 2026 Phil Hunt

from typing import TYPE_CHECKING
from importlib.util import (
    spec_from_file_location,
    module_from_spec
)
from pathlib import Path
from sys import modules

__all__ = [
    "remote_import",
    "cpp_lib",
]

if TYPE_CHECKING:
    from .cpp_ext import cpp_ext

def remote_import(name:str, file:str|Path):
    spec = spec_from_file_location(name, file)
    mod = module_from_spec(spec)
    modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

class cpp_lib:
    """
    Dynamically loads a Python configuration script to customize a `cpp_ext` instance.

    #### Example:

    *hwinfo/hwinfo.py*
    ```
    from sys import platform

    def run(kw: dict) -> None:
        if platform in ["linux", "darwin"]:
            kw['extra_objects'] += ["hwinfo/*.a"]
    ```

    *setup.py*
    ```
    from advsetuptools import cpp_ext, cpp_lib, setup

    hwinfo_lib = cpp_lib("hwinfo/hwinfo.py")

    ext = cpp_ext(
        "mypkg/my_ext.cpp",
        hwinfo_lib,
    )

    setup(ext)
    ```
    """

    def __init__(self, file:str|Path) -> None:
        self.file = Path(file)
        self.mod = remote_import(
            name = self.file.stem,
            file = self.file
        )

    def run(self, ext:'cpp_ext') -> None:
        self.mod.run(ext)

#========================================================

