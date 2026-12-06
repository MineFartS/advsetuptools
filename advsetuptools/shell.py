from subprocess import check_call
from mypy import stubgen as sg
from sys import executable
from os import environ

__all__ = [
    "pip",
    "git",
    "sphinx",
    "stubgen",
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

def stubgen(*args: str) -> None:
    environ["STUBGEN"] = "1"
    try:
        opts = sg.parse_options(list(args))
        sg.generate_stubs(opts)
    finally:
        environ.pop("STUBGEN", None)

