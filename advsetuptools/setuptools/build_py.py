from vendorize import _download_requirements, _read_top_level_names
from setuptools.command.build_py import build_py as __build_py
from vendoring.tasks.vendor import rewrite_imports
from ..utils import fmt_pkg_name, get_pkg_metadata
from vendorize.files import ensure_file_exists
from packaging.requirements import Requirement
from typing import Generator
from shutil import rmtree
from pathlib import Path

def _resolve_dependencies(pkg_str: str) -> Generator[Requirement, None, None]:

    yield Requirement(pkg_str)

    requires_dist = get_pkg_metadata(pkg_str).info.get("requires_dist") or []

    for req in map(Requirement, requires_dist):
        if req.marker and not req.marker.evaluate({"extra": ""}):
            continue
        yield from _resolve_dependencies(str(req))

class build_py(__build_py):

    vendored_pkgs: list[str]

    def run(self):
        
        dist = self.distribution
        pkg_name = fmt_pkg_name(dist.get_name(), "_")

        if self.vendored_pkgs:

            # TODO: Support multiple versions of the same pkg
            dependencies: set[str] = set()
            for _pkg_name in self.vendored_pkgs:
                for dep in _resolve_dependencies(_pkg_name):
                    dependencies.add(dep.name)

            self.vendored_pkgs = list(dependencies)
            
            if dist.install_requires:

                dist.metadata.install_requires = dist.install_requires

                remove_names = fmt_pkg_name(self.vendored_pkgs, "_")
                for _s in dist.install_requires.copy():
                    if fmt_pkg_name(_s, "_") in remove_names:
                        dist.install_requires.remove(_s)

        super().run()

        if self.vendored_pkgs:

            build_lib = Path(self.build_lib).resolve()
            pkg_dir = build_lib / pkg_name
            vendor_dir = pkg_dir / "_vendor"

            rmtree(vendor_dir, True)

            ensure_file_exists(vendor_dir / "__init__.py")

            _download_requirements(
                cwd = vendor_dir,
                requirements = self.vendored_pkgs,
                target_directory = vendor_dir.as_posix(),
            )

            rewrite_imports(
                destination = build_lib,
                namespace = f"{pkg_name}._vendor",
                vendored_libs = list(_read_top_level_names(vendor_dir)),
                additional_substitutions = [],
            )

