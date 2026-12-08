# Copyright (c) 2026 Phil Hunt

from setuptools.command.build import (build as _build)
from .cpp_ext import cpp_ext, defkw as cpp_lib_defkw
from .cpp_lib import cpp_lib, remote_import
from setuptools import (setup as _setup)
from sphinx.errors import ConfigError
from .build_ext import build_ext
from .build_py import build_py
from ..sphinx import Sphinx
from datetime import date

__all__ = [
    "cpp_lib",
    "remote_import",
    "cpp_ext",
    "cpp_lib_defkw",
    "setup",
]

class build(_build):
    def run(self) -> None:
        super().run()
        try:
            Sphinx('.', True).build()
        except ConfigError as e:
            print(e)

def setup(*,
    cpp_exts: list[cpp_ext] = [],
    vendored_pkgs: list[str] = [],
):
    build_py.vendored_pkgs = vendored_pkgs
    return _setup(
        cmdclass = {
            'build_ext': build_ext,
            'build_py': build_py,
            'build': build,
        },
        ext_modules = cpp_exts,
        version = date.today().isoformat().replace('-', '.'),
        include_package_data = True,
    )

