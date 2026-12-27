# Copyright (c) 2026 Phil Hunt

from collections import defaultdict
from typing import TYPE_CHECKING
from pybind20 import get_include
from copy import deepcopy
from sys import platform
from pathlib import Path
import setuptools as st

if TYPE_CHECKING:
    from ..setuptools.cpp_lib import cpp_lib

__all__ = [
    "defkw",
    "cpp_ext",
]

#========================================================

defkw: defaultdict[str, list[str]] = defaultdict(list)
"""Default setuptools.Extension kwargs"""

# extra_compile_args
if platform == "win32":
    defkw['extra_compile_args'] += "/std:c++20", "/EHsc"
else:
    defkw['extra_compile_args'] += "-std=c++20", "-fvisibility=hidden"

# include_dirs
defkw['include_dirs'] = [
    get_include(),
    *st.find_packages('.'),
]

#========================================================

class cpp_ext(st.Extension):

    def __init__(self,
        cpp_path: str|Path,
        *cpp_libs: 'cpp_lib',
    ) -> None:

        kw = deepcopy(defkw)

        cpp_path = Path(cpp_path)
        
        self.name = cpp_path.as_posix().rsplit('.', 1)[0].replace('/', '.')

        kw['include_dirs'] += cpp_path.parent.as_posix(),

        kw['sources'] += cpp_path.as_posix(),

        for lib in cpp_libs:
            lib.run(kw)

        super().__init__(
            name = self.name,
            language = 'c++',
            **kw
        )

#========================================================

