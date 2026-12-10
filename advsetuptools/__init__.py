# Copyright (c) 2026 Phil Hunt

#============================================================================================
# Exports

from .setuptools import cpp_lib, cpp_ext, setup, cpp_lib_defkw
from .git import update_submodule
from .sphinx import Sphinx
from . import shell, utils

__all__ = [
    "cpp_lib",
    "cpp_ext",
    "setup",
    "cpp_lib_defkw",
    "update_submodule",
    "Sphinx",
    "shell",
    "utils",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

