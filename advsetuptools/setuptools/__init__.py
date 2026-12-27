# Copyright (c) 2026 Phil Hunt

from setuptools import (setup as _setup)
from .build_ext import build_ext
from typing import Iterable
from datetime import date
from .build import build

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..ext.cpp import cpp_ext

__all__ = [
    "setup",
]

def setup(*,
    cpp_exts: Iterable['cpp_ext'] = [],
):
    return _setup(
        cmdclass = {
            'build_ext': build_ext,
            'build': build,
        },
        ext_modules = list(cpp_exts),
        version = date.today().isoformat().replace('-', '.'),
    )

