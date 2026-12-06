from setuptools.command.build_ext import (build_ext as __build_ext)
from setuptools.extension import Extension
from .utils import at_path
from .utils import shell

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

    @staticmethod
    def generate_stubs(
        output_dir: str, 
        module: str
    ) -> None:
        with at_path(output_dir):
            shell.stubgen(
                '--output', output_dir,
                '--module', module,
                '--inspect-mode',
                '--include-private',
            )

