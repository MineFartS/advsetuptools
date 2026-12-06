#============================================================================================
# Exports

from .utils import at_path, is_pkg_installed
from .git import update_submodule
from .setuptools import setup
from .cpp_ext import cpp_ext
from .cpp_lib import cpp_lib
from .sphinx import Sphinx
from . import shell

from .cpp_ext import (
    defkw as cpp_lib_defkw,
    PYBIND11,
)

__all__ = [
    "at_path",
    "is_pkg_installed",
    "update_submodule",
    "setup",
    "cpp_ext",
    "cpp_lib",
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

