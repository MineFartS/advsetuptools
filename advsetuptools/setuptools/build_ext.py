# Copyright (c) 2026 Phil Hunt

from setuptools.command.build_ext import (build_ext as __build_ext)
from ..utils import remote_import
from ..ext import Extension
from pathlib import Path

__all__ = [
    "build_ext",
]

class build_ext(__build_ext):

    I: 'build_ext' = None
    def __new__(cls, *_):
        cls.I = super().__new__(cls)
        return cls.I

    extensions: list[Extension]
    build_lib: str

    def run(self) -> None:
        super().run()
        for ext in self.extensions:
            try:
                remote_import(ext.name, ext.path)
                fname = ext.name.replace('.', '/') + '.pyi'
                ext.generate_stubs(Path(self.build_lib) / fname)
                ext.generate_stubs(Path.cwd() / fname)
            except ImportError as e:
                print(e)

