# Copyright (c) 2026 Phil Hunt

#============================================================================================
# Exports

from .setuptools import cpp_lib, cpp_ext, setup, cpp_lib_defkw
from .utils import remote_import, fmt_pkg_name
from .git import update_submodule
from .sphinx import Sphinx
from . import shell


__all__ = [
    "cpp_lib",
    "cpp_ext",
    "setup",
    "cpp_lib_defkw",
    "remote_import",
    "fmt_pkg_name",
    "update_submodule",
    "Sphinx",
    "shell",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

