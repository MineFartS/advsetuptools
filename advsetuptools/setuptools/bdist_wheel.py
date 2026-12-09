# Copyright (c) 2026 Phil Hunt

from setuptools.command.bdist_wheel import bdist_wheel as __bdist_wheel

class bdist_wheel(__bdist_wheel):

    def finalize_options(self):
        super().finalize_options()

        # Force platform-specific binary tags instead of py3-none-any
        self.root_is_pure = False

