# Copyright (c) 2026 Phil Hunt

from setuptools import setup
from datetime import date

setup(
    version = date.today().isoformat().replace('-', '.'),
)
