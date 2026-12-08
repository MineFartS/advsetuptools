# Copyright (c) 2026 Phil Hunt

from setuptools.command.build import (build as _build)
from setuptools import (setup as _setup)
from sphinx.errors import ConfigError
from .build_ext import build_ext
from .cpp_ext import cpp_ext
from .sphinx import Sphinx
from datetime import date

__all__ = [
    "setup",
]

class build(_build):
    def run(self) -> None:
        super().run()
        try:
            Sphinx('.', True).build()
        except ConfigError as e:
            print(e)

def setup(*ext_modules:cpp_ext):
    return _setup(
        cmdclass = {
            'build_ext': build_ext,
            'build': build,
        },
        ext_modules = list(ext_modules),
        version = date.today().isoformat().replace('-', '.'),
    )

