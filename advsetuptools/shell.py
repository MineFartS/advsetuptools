# Copyright (c) 2026 Phil Hunt

from subprocess import check_call, STDOUT
from unittest.mock import patch
from mypy import stubgen as sg
from .utils import nstdout
from sys import executable
from os import environ

__all__ = [
    "pip",
    "git",
    "sphinx",
    "stubgen",
    "nuitka",
]

def pip(*args: str) -> None:
    check_call([executable, "-m", "pip", *args])

def git(*args: str) -> None:
    check_call(['git', *args])

def sphinx(*args: str) -> None:
    from sphinx.cmd.quickstart import main
    result = main(args)
    if result != 0:
        raise RuntimeError(f'{result=}')

def stubgen(*args:str, **env_patch:str) -> None:
    env_patch["STUBGEN"] = "1"
    with patch.dict(environ, env_patch):
        opts = sg.parse_options(list(args))
        sg.generate_stubs(opts)

def nuitka(*args: str) -> None:
    with nstdout() as out:
        check_call(
            [executable, "-m", "nuitka", *args],
            stdout = out,
            stderr = STDOUT,
        )

