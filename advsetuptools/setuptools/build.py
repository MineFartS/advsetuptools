# Copyright (c) 2026 Phil Hunt

from setuptools.command.build import build as _build
from sphinx.errors import ConfigError
from pathlib import Path

from ..utils import fmt_pkg_name
from ..sphinx import Sphinx
from ..shell import nuitka

class build(_build):

    def compile_pkg(self) -> None:

        pkg_name = fmt_pkg_name(self.distribution.get_name(), "_")
        build_lib = Path(self.build_lib)
        pkg_dir = build_lib / pkg_name

        nuitka(
            "--module",
            f"--include-package={pkg_name}",
            f"--output-dir={build_lib}",
            "--remove-output",
            str(pkg_dir),
        )

        for p in pkg_dir.rglob("*.py"):
            p.unlink()
        
    def run(self) -> None:
        super().run()
        self.compile_pkg()

        try:
            Sphinx(".", True).build()
        except ConfigError as e:
            print(e)

