# Copyright (c) 2026 Phil Hunt

from mypy.stubgen import StubSource, generate_stub_for_py_module, generate_asts_for_modules
from ..setuptools.build_ext import build_ext
from Cython.Build import cythonize
from mypy.options import Options
from os import getcwd, makedirs
from tempfile import mkdtemp
from atexit import register
from shutil import rmtree
from pathlib import Path
from . import Extension

__all__ = [
    "cpy_ext",
]

_compiler_directives = {
    "language_level": "3"
}

makedirs("build", exist_ok=True)
_build_dir = Path(mkdtemp(prefix="cython_", dir='build')).absolute()
register(rmtree, _build_dir, ignore_errors=True)

class cpy_ext(Extension):

    def __init__(self, path:str) -> None:
        self.path = path
        ext = cythonize(
            module_list = [path],
            build_dir = _build_dir.relative_to(getcwd()),
            compiler_directives = _compiler_directives,
        )[0]
        super().__init__(ext)

    def generate_stubs(self, target:Path) -> None:

        source = StubSource(self.name, self.path)

        generate_asts_for_modules(
            py_modules = [source],
            parse_only = True,
            mypy_options = Options().apply_changes({
                "include_docstrings": True,
                "mypy_path": [build_ext.I.build_lib],
            }),
            verbose = False,
        )

        generate_stub_for_py_module(
            mod = source,
            target = target.as_posix(),
            include_private = True,
            include_docstrings = True,
            all_modules = [self.name],
        )

