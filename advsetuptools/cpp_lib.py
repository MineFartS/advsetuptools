from typing import TYPE_CHECKING
from importlib.util import (
    spec_from_file_location,
    module_from_spec
)
from pathlib import Path

if TYPE_CHECKING:
    from .cpp_ext import cpp_ext

class cpp_lib:
    """
    Dynamically loads a Python configuration script to customize a `cpp_ext` instance.

    #### Example:

    *hwinfo/hwinfo.py*
    ```
    from advsetuptools import cpp_ext
    from sys import platform

    def run(ext: cpp_ext) -> None:
        if platform in ["linux", "darwin"]:
            ext.extra_objects += ["hwinfo/*.a"]
    ```

    *setup.py*
    ```
    from advsetuptools import cpp_ext, cpp_lib, setup

    hwinfo_lib = cpp_lib("hwinfo/hwinfo.py")

    ext = cpp_ext(
        "mypkg/my_ext.cpp",
        cpp_libs=[hwinfo_lib],
    )

    setup(ext)
    ```
    """

    def __init__(self, file:str|Path) -> None:
        self.file = Path(file)

        spec = spec_from_file_location(self.file.stem, self.file)
        self.mod = module_from_spec(spec)
        spec.loader.exec_module(self.mod)

    def run(self, ext:'cpp_ext') -> None:
        self.mod.run(ext)

#========================================================

