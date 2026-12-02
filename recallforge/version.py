"""Single version reader used by the package and release tooling."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version as package_version
from pathlib import Path


def get_version() -> str:
    """Return the repository version, with an installed-package fallback."""

    version_file = Path(__file__).resolve().parents[1] / "VERSION"
    if version_file.is_file():
        value = version_file.read_text(encoding="utf-8").strip()
        if value:
            return value
    try:
        return package_version("recallforge-skill")
    except PackageNotFoundError:
        return "0.0.0+unknown"


__version__ = get_version()
