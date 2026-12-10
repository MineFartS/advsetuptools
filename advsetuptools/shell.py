# Copyright (c) 2026 Phil Hunt

from subprocess import check_call
from sys import executable

__all__ = [
    "pip",
    "git",
    "sphinx",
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

def nuitka(*args: str) -> None:
    check_call([executable, "-m", "nuitka", *args])

