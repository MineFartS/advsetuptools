from typing import TYPE_CHECKING
from typing import Literal
from sys import platform
from pathlib import Path
import setuptools as st

if TYPE_CHECKING:
    from .cpp_lib import cpp_lib

#========================================================

_platforms = Literal['win32', 'linux', 'darwin']

#========================================================

_extra_compile_args: list[str]
if platform == "win32":
    _extra_compile_args = ["/std:c++20", "/EHsc", "/Zi"]
else:
    _extra_compile_args = ["-std=c++20", "-fvisibility=hidden"]

#========================================================

_extra_objects: list[str] = []

#========================================================

_extra_link_args: list[str] = []
if platform == "win32":
    _extra_link_args += ["/DEBUG"]

#========================================================

_include_dirs: list[str] = [
    (Path(__file__).parent / "include").as_posix(),
    st.find_packages('.')[0],
]

#========================================================

_cpp_libs: list['cpp_lib'] = []

#========================================================

class cpp_ext:

    def __init__(self,
        cpp_path: str|Path,
        *,
        platforms: list[_platforms] = ['win32', 'linux', 'darwin'],
        extra_objects: list[str] = [],
        include_dirs: list[str] = [],
        sources: list[str] = [],
        extra_link_args: list[str] = [],
        extra_compile_args: list[str] = [],
        cpp_libs: list['cpp_lib'] = [],
    ) -> None:

        self.cpp_path = Path(cpp_path)
        self.root = self.cpp_path.parent
        
        self.platforms = platforms
        
        self.name = self.cpp_path.as_posix().rsplit('.', 1)[0].replace('/', '.')
        
        self.extra_objects = [
            *extra_objects,
            *_extra_objects,
        ]

        self.include_dirs = [
            self.root.as_posix(),
            *include_dirs,
            *_include_dirs,
        ]

        self.sources = [
            self.cpp_path.as_posix(), 
            *sources,
        ]

        self.extra_link_args = [
            *extra_link_args,
            *_extra_link_args,
        ]

        self.extra_compile_args = [
            *extra_compile_args,
            *_extra_compile_args,
        ]

        self.cpp_libs = [
            *cpp_libs,
            *_cpp_libs,
        ]

    def glob(self, *pats:str) -> list[str]:
        paths: list[Path] = []
        for pat in pats:
            paths += self.root.glob(pat)
        return [p.as_posix() for p in paths]

    def build(self) -> st.Extension:

        for lib in self.cpp_libs:
            lib.run(self)

        return st.Extension(
            name = self.name,
            language = 'c++',
            extra_objects = self.glob(*self.extra_objects),
            include_dirs = self.include_dirs,
            sources = self.sources,
            extra_link_args = self.extra_link_args,
            extra_compile_args = self.extra_compile_args,           
        )

    def __bool__(self) -> bool:
        return platform in self.platforms

#========================================================

