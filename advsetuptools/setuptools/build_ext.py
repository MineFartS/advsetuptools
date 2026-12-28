# Copyright (c) 2026 Phil Hunt

from setuptools.command.build_ext import (build_ext as __build_ext)
from ..utils import remote_import
from typing import TYPE_CHECKING
from pathlib import Path

if TYPE_CHECKING:
    from ..ext.cpp import cpp_ext
    from ..ext.cpy import cpy_ext
type Extension = 'cpp_ext | cpy_ext'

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
                self.generate_stubs(Path(self.build_lib), ext)
                self.generate_stubs(Path.cwd(), ext)
            except ImportError as e:
                print(e)

    def generate_stubs(self,
        output_dir: Path,
        ext: Extension,
    ) -> None:
        remote_import(
            name = ext.name,
            file = self.get_ext_fullpath(ext.name)
        )
        ext.generate_stubs(
            target = (output_dir / (ext.name.replace('.', '/') + '.pyi')).as_posix(),
        )

