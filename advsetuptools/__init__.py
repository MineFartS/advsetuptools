# Copyright (c) 2026 Phil Hunt

#============================================================================================
# Exports

from .ext import cpp_ext, cpp_lib, cpp_lib_defkw
from .git import update_submodule
from .setuptools import setup
from .sphinx import Sphinx
from . import shell, utils

__all__ = [
    "cpp_ext",
    "cpp_lib",
    "cpp_lib_defkw",
    "update_submodule",
    "setup",
    "Sphinx",
    "shell",
    "utils",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

