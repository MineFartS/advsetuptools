# Copyright (c) 2026 Phil Hunt

from setuptools.command.build_ext import (build_ext as __build_ext)
from mypy.stubgenc import generate_stub_for_c_module
from setuptools.extension import Extension
from .cpp_lib import remote_import
from pathlib import Path

__all__ = [
    "build_ext",
]

class build_ext(__build_ext):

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
        generate_stub_for_c_module(
            target = (output_dir / (ext.name.replace('.', '/') + '.pyi')).as_posix(),
            known_modules = [ext.name],
            module_name = ext.name,
            include_private = True,
        )

