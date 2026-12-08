# Copyright (c) 2026 Phil Hunt

#============================================================================================
# Exports

from .cpp_lib import cpp_lib, remote_import
from .cpp_ext import defkw as cpp_lib_defkw
from .git import update_submodule
from .setuptools import setup
from .cpp_ext import cpp_ext
from .sphinx import Sphinx
from . import shell


__all__ = [
    "cpp_lib",
    "remote_import",
    "cpp_lib_defkw",
    "update_submodule",
    "setup",
    "cpp_ext",
    "Sphinx",
    "shell",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

