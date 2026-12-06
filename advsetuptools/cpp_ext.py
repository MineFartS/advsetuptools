from collections import defaultdict
from typing import TYPE_CHECKING
from itertools import chain
from copy import deepcopy
from sys import platform
from pathlib import Path
import setuptools as st

if TYPE_CHECKING:
    from .cpp_lib import cpp_lib

#========================================================

PYBIND11 = Path(__file__).parent / "include"

#========================================================

defkw: defaultdict[str, list[str]] = defaultdict(list)
"""Default setuptools.Extension kwargs"""

# extra_compile_args
if platform == "win32":
    defkw['extra_compile_args'] += "/std:c++20", "/EHsc"
else:
    defkw['extra_compile_args'] + "-std=c++20", "-fvisibility=hidden"

# include_dirs
defkw['include_dirs'] = [
    PYBIND11.as_posix(),
    st.find_packages('.')[0],
]

#========================================================

_cpp_libs: list['cpp_lib'] = []

#========================================================

class cpp_ext:

    def __init__(self,
        cpp_path: str|Path,
        cpp_libs: list['cpp_lib'] = [],
    ) -> None:

        kw = deepcopy(defkw)

        cpp_path = Path(cpp_path)
        self.root = cpp_path.parent
        
        self.name = cpp_path.as_posix().rsplit('.', 1)[0].replace('/', '.')

        kw['include_dirs'] += cpp_path.parent.as_posix(),

        kw['sources'] += cpp_path.as_posix(),

        for lib in chain(_cpp_libs, cpp_libs):
            lib.run(kw)

        kw['extra_objects'] = self.glob(*kw['extra_objects'])

        self.ext = st.Extension(
            name = self.name,
            language = 'c++',
            **kw
        )

    def glob(self, *pats:str) -> list[str]:
        paths: list[Path] = []
        for pat in pats:
            paths += self.root.glob(pat)
        return [p.as_posix() for p in paths]

#========================================================

