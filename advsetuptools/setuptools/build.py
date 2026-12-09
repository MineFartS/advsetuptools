# Copyright (c) 2026 Phil Hunt

from setuptools.command.build import (build as _build)
from sphinx.errors import ConfigError
from ..sphinx import Sphinx

class build(_build):

    def run(self) -> None:
        super().run()

        try:
            Sphinx('.', True).build()
        except ConfigError as e:
            print(e)

