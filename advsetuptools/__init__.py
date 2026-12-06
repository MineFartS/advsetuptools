#============================================================================================
# Exports

from .utils import at_path, is_pkg_installed, shell
from .git import update_submodule
from .setuptools import setup
from .cpp_ext import cpp_ext
from .cpp_lib import cpp_lib
from .sphinx import Sphinx
from .utils import at_path

from .cpp_ext import (
    _cpp_libs as cpp_libs,
    defkw as cpp_lib_defkw,
    PYBIND11,
)

__all__ = [
    "at_path",
    "is_pkg_installed",
    "shell",
    "update_submodule",
    "at_path",
    "setup",
    "cpp_ext",
    "cpp_lib",
    "Sphinx",
    "cpp_libs",
    "cpp_lib_defkw",
    "PYBIND11",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

