#============================================================================================
# Exports

from .cpp_lib import cpp_lib, remote_import
from .git import update_submodule
from .setuptools import setup
from .cpp_ext import cpp_ext
from .sphinx import Sphinx
from . import shell

from .cpp_ext import (
    defkw as cpp_lib_defkw,
    PYBIND11,
)

__all__ = [
    "cpp_lib",
    "remote_import",
    "update_submodule",
    "setup",
    "cpp_ext",
    "Sphinx",
    "shell",
    "cpp_lib_defkw",
    "PYBIND11",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

