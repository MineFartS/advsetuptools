# Copyright (c) 2026 Phil Hunt

from mypy.stubgenc import generate_stub_for_c_module
from ..setuptools.build_ext import build_ext
from setuptools import find_packages
from collections import defaultdict
from ..utils import remote_import
from pybind20 import get_include
from in_place import InPlace
from copy import deepcopy
from sys import platform
from pathlib import Path
from . import Extension

__all__ = [
    "defkw",
    "cpp_ext",
    "cpp_lib",
]

#========================================================

defkw: defaultdict[str, list[str]] = defaultdict(list)
"""Default setuptools.Extension kwargs"""

# extra_compile_args
if platform == "win32":
    defkw['extra_compile_args'] += "/std:c++20", "/EHsc"
else:
    defkw['extra_compile_args'] += "-std=c++20", "-fvisibility=hidden"

# include_dirs
defkw['include_dirs'] = [
    get_include(),
    *find_packages('.'),
]

#========================================================

_conduit_line = "def _pybind11_conduit_v1_(self, *args, **kwargs): ..."

class cpp_ext(Extension):

    def __init__(self,
        cpp_path: str|Path,
        *cpp_libs: 'cpp_lib',
    ) -> None:

        kw = deepcopy(defkw)

        cpp_path = Path(cpp_path)
        
        self.name = cpp_path.as_posix().rsplit('.', 1)[0].replace('/', '.')

        kw['include_dirs'] += cpp_path.parent.as_posix(),

        kw['sources'] += cpp_path.as_posix(),

        for lib in cpp_libs:
            lib.run(kw)

        super().__init__(
            name = self.name,
            language = 'c++',
            **kw
        )

    @property
    def path(self) -> str:
        return build_ext.I.get_ext_fullpath(self.name)

    def generate_stubs(self, target:Path) -> None:

        remote_import(self.name, self.path)

        generate_stub_for_c_module(
            target = target.as_posix(),
            known_modules = [self.name],
            module_name = self.name,
            include_private = True,
            include_docstrings = True,
        )

        with InPlace(target, encoding="utf-8") as f:
            f.writelines(line for line in f if line.strip() != _conduit_line)

#========================================================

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
