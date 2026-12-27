# Copyright (c) 2026 Phil Hunt

from ..utils import remote_import
from typing import TYPE_CHECKING
from pathlib import Path

__all__ = [
    "cpp_lib",
]

if TYPE_CHECKING:
    from ..ext.cpp import cpp_ext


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

