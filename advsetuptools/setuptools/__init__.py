# Copyright (c) 2026 Phil Hunt

from .cpp_ext import cpp_ext, defkw as cpp_lib_defkw
from .cpp_lib import cpp_lib, remote_import
from setuptools import setup as _setup
from typing import Iterable
from datetime import date

from .bdist_wheel import bdist_wheel
from .build_ext import build_ext
from .build import build

__all__ = [
    "cpp_lib",
    "remote_import",
    "cpp_ext",
    "cpp_lib_defkw",
    "setup",
]

def setup(*,
    cpp_exts: Iterable[cpp_ext] = [],
):
    return _setup(
        cmdclass = {
            'bdist_wheel': bdist_wheel,
            'build_ext': build_ext,
            'build': build,
        },
        ext_modules = list(cpp_exts),
        version = date.today().isoformat().replace('-', '.'),
    )

