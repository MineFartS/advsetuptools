# Copyright (c) 2026 Phil Hunt

#============================================================================================
# Exports

from .utils import remote_import, fmt_pkg_name, get_pkg_metadata, nstdout
from .setuptools import cpp_lib, cpp_ext, setup, cpp_lib_defkw
from .git import update_submodule
from .sphinx import Sphinx
from . import shell


__all__ = [
    "remote_import",
    "fmt_pkg_name",
    "get_pkg_metadata",
    "nstdout",
    "cpp_lib",
    "cpp_ext",
    "setup",
    "cpp_lib_defkw",
    "update_submodule",
    "Sphinx",
    "shell",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

