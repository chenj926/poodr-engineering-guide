#!/usr/bin/env python3
"""Build or check the generated resources in the POODR Agent Skill."""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path
from typing import Sequence


ENGINEERING_PACKAGE_DIR = Path("skills/poodr-engineering")
QUICK_PACKAGE_DIR = Path("skills/poodr-quick")
PACKAGE_SOURCES = {
    ENGINEERING_PACKAGE_DIR
    / "references/general-engineering.md": Path("guide/general-engineering.md"),
    ENGINEERING_PACKAGE_DIR / "assets/architecture.md": Path(
        "templates/architecture.md"
    ),
    ENGINEERING_PACKAGE_DIR / "assets/design.md": Path("templates/design.md"),
    ENGINEERING_PACKAGE_DIR / "assets/testing.md": Path("templates/testing.md"),
    ENGINEERING_PACKAGE_DIR / "assets/ACR.md": Path("templates/ACR.md"),
    ENGINEERING_PACKAGE_DIR / "LICENSE": Path("LICENSE"),
    ENGINEERING_PACKAGE_DIR / "NOTICE": Path("NOTICE"),
    QUICK_PACKAGE_DIR / "LICENSE": Path("LICENSE"),
    QUICK_PACKAGE_DIR / "NOTICE": Path("NOTICE"),
}
SEMANTIC_VERSION = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")


def read_guide_version(repository: Path) -> str:
    """Return the semantic version in the canonical guide frontmatter.

    Parameters
    ----------
    repository : Path
        Repository root containing ``guide/general-engineering.md``.

    Returns
    -------
    str
        Canonical semantic version.

    Raises
    ------
    ValueError
        If the guide has no valid ``version`` in its opening frontmatter.
    """
    guide = repository / "guide/general-engineering.md"
    text = guide.read_text(encoding="utf-8")
    parts = text.split("---", maxsplit=2)
    if len(parts) != 3 or parts[0].strip():
        raise ValueError(f"{guide} must start with YAML frontmatter")

    version = None
    for line in parts[1].splitlines():
        if line.startswith("version:"):
            version = line.partition(":")[2].strip().strip('"')
            break

    if version is None or SEMANTIC_VERSION.fullmatch(version) is None:
        raise ValueError(f"{guide} must declare a semantic version")
    return version


def rendered_source(repository: Path, source: Path) -> bytes:
    """Render one canonical source for its package location."""
    data = (repository / source).read_bytes()
    if source == Path("guide/general-engineering.md"):
        data = data.replace(b"../templates/", b"../assets/")
    return data


def package_issues(repository: Path) -> list[str]:
    """Return missing or stale generated package paths."""
    read_guide_version(repository)
    issues: list[str] = []
    for destination, source in PACKAGE_SOURCES.items():
        target = repository / destination
        if not target.exists():
            issues.append(f"missing: {destination}")
        elif target.read_bytes() != rendered_source(repository, source):
            issues.append(f"stale: {destination}")
    return issues


def synchronize(repository: Path) -> None:
    """Replace generated package resources with canonical content."""
    read_guide_version(repository)
    for destination, source in PACKAGE_SOURCES.items():
        target = repository / destination
        target.parent.mkdir(parents=True, exist_ok=True)
        if source == Path("guide/general-engineering.md"):
            target.write_bytes(rendered_source(repository, source))
        else:
            shutil.copyfile(repository / source, target)


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Build or check the generated POODR Skill resources."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="report missing or stale generated files without writing",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """Run the package synchronization command."""
    args = parse_args(argv)
    repository = Path(__file__).resolve().parents[1]

    if args.check:
        issues = package_issues(repository)
        if issues:
            for issue in issues:
                print(issue)
            print("Run: python scripts/sync_skill_package.py")
            return 1
        version = read_guide_version(repository)
        print(f"Skill packages are current (guide {version}).")
        return 0

    synchronize(repository)
    version = read_guide_version(repository)
    print(f"Synced Skill packages from guide {version}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
