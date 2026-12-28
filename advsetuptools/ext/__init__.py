# Copyright (c) 2026 Phil Hunt

from setuptools import Extension as _Extension
from pathlib import Path

__all__ = [
    "Extension",
]

class Extension(_Extension):

    path: str

    def generate_stubs(self, target:Path) -> None:
        pass

