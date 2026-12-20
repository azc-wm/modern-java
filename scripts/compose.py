#!/usr/bin/env python3
"""Compose source skill templates and shared policies into skills/."""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path, PurePosixPath


INCLUDE = re.compile(rb"^[ \t]*<!-- @include ([^<>\r\n]+) -->[ \t]*(\r?\n)?$")


class CompositionError(Exception):
    """Raised when a skill template cannot be safely composed."""


def _include_policy(root: Path, raw_path: bytes, line_ending: bytes) -> bytes:
    try:
        value = raw_path.decode("utf-8")
    except UnicodeDecodeError as error:
        raise CompositionError("inclusion path is not valid UTF-8") from error

    path = PurePosixPath(value)
    if path.is_absolute() or "\\" in value or ".." in path.parts or path.parts[:1] != ("policies",):
        raise CompositionError(f"inclusion path must stay within policies/: {value!r}")

    policies = root / "policies"
    candidate = root.joinpath(*path.parts)
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(policies.resolve(strict=True))
    except (OSError, ValueError) as error:
        raise CompositionError(f"missing or out-of-policy inclusion path: {value!r}") from error

    if not resolved.is_file():
        raise CompositionError(f"inclusion path is not a file: {value!r}")

    content = resolved.read_bytes()
    if b"@include" in content:
        raise CompositionError(f"nested or unresolved inclusion in policy: {value!r}")
    if line_ending and content and not content.endswith((b"\n", b"\r")):
        content += line_ending
    return content


def _compose_template(root: Path, template: Path) -> bytes:
    source = template.read_bytes()
    output: list[bytes] = []

    for line in source.splitlines(keepends=True):
        match = INCLUDE.fullmatch(line)
        if match:
            output.append(_include_policy(root, match.group(1), match.group(2) or b""))
        elif b"@include" in line:
            raise CompositionError(f"malformed inclusion directive in {template.relative_to(root)}")
        else:
            output.append(line)

    composed = b"".join(output)
    if b"<!-- @include" in composed or b"@include" in composed:
        raise CompositionError(f"unresolved inclusion directive in {template.relative_to(root)}")
    return composed


def _expected_files(root: Path) -> dict[Path, bytes]:
    sources = root / "src"
    if not sources.is_dir():
        raise CompositionError("source directory does not exist: src/")

    expected: dict[Path, bytes] = {}
    for template in sorted(sources.glob("*/SKILL.template.md")):
        if template.is_symlink() or not template.is_file():
            raise CompositionError(f"skill template must be a regular file: {template.relative_to(root)}")
        skill_name = template.parent.name
        skill_root = template.parent
        output_root = Path(skill_name)
        expected[output_root / "SKILL.md"] = _compose_template(root, template)

        for resource in sorted(skill_root.rglob("*")):
            if resource == template:
                continue
            if resource.is_symlink():
                raise CompositionError(f"skill resources cannot be symlinks: {resource.relative_to(root)}")
            if resource.is_file():
                expected[output_root / resource.relative_to(skill_root)] = resource.read_bytes()

    nested_templates = [path for path in sources.rglob("SKILL.template.md") if path.parent.parent != sources]
    if nested_templates:
        names = ", ".join(str(path.relative_to(root)) for path in sorted(nested_templates))
        raise CompositionError(f"skill templates must be direct children of src/: {names}")

    for path, content in expected.items():
        if b"@include" in content:
            raise CompositionError(f"unresolved inclusion directive in generated file: skills/{path}")
        if b"policies/" in content:
            raise CompositionError(f"repository policy dependency in generated file: skills/{path}")

    return expected


def _actual_files(distribution: Path) -> set[Path]:
    if not distribution.exists():
        return set()
    return {
        path.relative_to(distribution)
        for path in distribution.rglob("*")
        if path.is_file() or path.is_symlink()
    }


def _actual_directories(distribution: Path) -> set[Path]:
    if not distribution.exists():
        return set()
    return {path.relative_to(distribution) for path in distribution.rglob("*") if path.is_dir()}


def _expected_directories(files: dict[Path, bytes]) -> set[Path]:
    directories: set[Path] = set()
    for path in files:
        parent = path.parent
        while parent != Path("."):
            directories.add(parent)
            parent = parent.parent
    return directories


def _check_distribution(root: Path, expected: dict[Path, bytes]) -> list[str]:
    distribution = root / "skills"
    expected_files = set(expected)
    actual_files = _actual_files(distribution)
    problems: list[str] = []

    for path in sorted(expected_files - actual_files):
        problems.append(f"missing: skills/{path}")
    for path in sorted(expected_files & actual_files):
        target = distribution / path
        if target.is_symlink() or target.read_bytes() != expected[path]:
            problems.append(f"modified: skills/{path}")
    for path in sorted(actual_files - expected_files):
        problems.append(f"unexpected: skills/{path}")

    unexpected_directories = _actual_directories(distribution) - _expected_directories(expected)
    for path in sorted(unexpected_directories):
        problems.append(f"unexpected directory: skills/{path}")
    return problems


def _write_distribution(root: Path, expected: dict[Path, bytes]) -> None:
    distribution = root / "skills"
    distribution.mkdir(parents=True, exist_ok=True)
    expected_files = set(expected)

    for path in sorted(_actual_files(distribution) - expected_files):
        target = distribution / path
        if target.is_dir() and not target.is_symlink():
            shutil.rmtree(target)
        else:
            target.unlink()

    for path, content in sorted(expected.items()):
        target = distribution / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.is_symlink():
            target.unlink()
        if not target.exists() or target.read_bytes() != content:
            target.write_bytes(content)

    for directory in sorted(_actual_directories(distribution), key=lambda item: len(item.parts), reverse=True):
        target = distribution / directory
        try:
            target.rmdir()
        except OSError:
            pass


def compose(root: Path, check: bool = False) -> int:
    """Generate or check the committed distribution beneath ``root``."""
    root = root.resolve()
    expected = _expected_files(root)
    if check:
        problems = _check_distribution(root, expected)
        if problems:
            for problem in problems:
                print(problem, file=sys.stderr)
            return 1
        print("Generated skills are up to date.")
        return 0

    _write_distribution(root, expected)
    print("Generated skills in skills/.")
    return 0


def main(argv: list[str] | None = None, root: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check distribution without modifying files")
    args = parser.parse_args(argv)
    try:
        return compose(root or Path(__file__).resolve().parents[1], check=args.check)
    except (CompositionError, OSError) as error:
        print(f"composition error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
