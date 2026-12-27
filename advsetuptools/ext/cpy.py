# Copyright (c) 2026 Phil Hunt

from Cython.Build import cythonize
from setuptools import Extension

__all__ = [
    "cpy_ext",
]

_compiler_directives = {
    "language_level": "3"
}

class cpy_ext(Extension):

    def __init__(self, path:str) -> None:
        self.__dict__ |= cythonize(
            module_list = [path],
            compiler_directives = _compiler_directives,
        )[0].__dict__

