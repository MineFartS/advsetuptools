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
    _extra_compile_args as extra_compile_args,
    _extra_objects as extra_objects,
    _include_dirs as include_dirs,
    _extra_link_args as extra_link_args,
    _cpp_libs as cpp_libs,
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
    "extra_compile_args",
    "extra_objects",
    "include_dirs",
    "extra_link_args",
    "cpp_libs",
    "PYBIND11",
]

#============================================================================================
# Warnings

from warnings import filterwarnings

filterwarnings("ignore", category=UserWarning, message="Normalizing .* to .*")

#============================================================================================

