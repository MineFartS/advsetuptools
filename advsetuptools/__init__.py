# Copyright (c) 2026 Phil Hunt

#============================================================================================
# Exports

from .setuptools import cpp_lib, cpp_ext, setup, cpp_lib_defkw
from .git import update_submodule
from .utils import remote_import
from .sphinx import Sphinx
from . import shell


__all__ = [
    "cpp_lib",
    "cpp_ext",
    "setup",
    "cpp_lib_defkw",
    "update_submodule",
    "remote_import",
    "Sphinx",
    "shell",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

