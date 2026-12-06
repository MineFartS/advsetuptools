from setuptools.command.build_ext import (build_ext as __build_ext)
from mypy.stubgen import (generate_stubs as _generate_stubs)
from setuptools.extension import Extension
from mypy.stubgen import parse_options
from .utils import at_path
from os import environ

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
        environ["STUBGEN"] = "1"
        try:
            with at_path(output_dir):
                _generate_stubs(parse_options([
                    '--output', output_dir,
                    '--module', module,
                    '--inspect-mode',
                    '--include-private',
                ]))
        finally:
            environ.pop("STUBGEN", None)

