# Copyright (c) 2026 Phil Hunt

from setuptools import Extension as _Extension
from typing import TYPE_CHECKING
from pathlib import Path

__all__ = [
    "Extension",
]

class Extension(_Extension):

    path: str

    if TYPE_CHECKING:
        def __new__(cls, ext: _Extension) -> "Extension": ...
    else:
        def __init__(self, *args, **kwargs) -> None:
            if args and isinstance(args[0], _Extension):
                self.__dict__ |= args[0].__dict__
            else:
                super().__init__(*args, **kwargs)

    def generate_stubs(self, target:Path) -> None:
        pass

