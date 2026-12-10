from importlib.util import spec_from_file_location, module_from_spec
from pypi_json import PyPIJSON, ProjectMetadata
from packaging.requirements import Requirement
from typing import Literal, overload
from sys import modules, platform
from io import BufferedWriter
from pathlib import Path

__all__ = [
    "remote_import",
    "fmt_pkg_name",
    "get_pkg_metadata",
    "nstdout",
]

#===========================================================================

def remote_import(name:str, file:str|Path):
    spec = spec_from_file_location(name, file)
    mod = module_from_spec(spec)
    modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

#===========================================================================

_Fmt = Literal['_', '-']

@overload
def fmt_pkg_name(name:None|list[str], fmt:_Fmt) -> list[str]: ...

@overload
def fmt_pkg_name(name:str, fmt:_Fmt) -> str: ...

def fmt_pkg_name(name:str|None|list[str], fmt:_Fmt):
    
    if name is None:
        return []
    
    if isinstance(name, list):
        return [fmt_pkg_name(n, fmt) for n in name]
    
    _name = Requirement(name).name.lower()
    match fmt:
        case '-':
            return _name.replace("_", "-")
        case '_':
            return _name.replace("-", "_")

#===========================================================================

def get_pkg_metadata(req_str: str) -> ProjectMetadata:

    req = Requirement(req_str)

    with PyPIJSON() as client:
        
        metadata = client.get_metadata(req.name)

        if req.specifier:

            versions = dict.fromkeys(filter(
                req.specifier.contains,
                metadata.releases.keys(),
            ))

            metadata.releases.clear()
            metadata.releases.update(versions)

        return client.get_metadata(
            project = req.name,
            version = metadata.get_latest_version(),
        )

#===========================================================================

def nstdout() -> BufferedWriter:
    "Non-Standard Output Buffer"
    if platform == 'win32':
        return open("CONOUT$", "wb")
    else:
        return open("/dev/tty", "wb")

#===========================================================================

