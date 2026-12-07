from setuptools.command.build_ext import (build_ext as __build_ext)
from setuptools.extension import Extension
from pathlib import Path
from . import shell

__all__ = [
    "build_ext",
]

class build_ext(__build_ext):

    extensions: list[Extension]
    build_lib: str

    def run(self) -> None:
        
        super().run()

        for ext in self.extensions:

            self.generate_stubs(self.build_lib, ext.name)

            self.generate_stubs('.', ext.name)

    def generate_stubs(self,
        output_dir: str, 
        module: str
    ) -> None:
        shell.stubgen(
            '--output', output_dir,
            '--module', module,
            '--inspect-mode',
            '--include-private',
            PYTHONPATH = Path(self.build_lib).resolve().as_posix(),
        )

