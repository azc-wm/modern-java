#!/usr/bin/env python3
"""Validate generated Agent Skills using the repository's YAML subset."""

import argparse
import json
import re
import sys
from pathlib import Path


FIELDS = {"name", "description", "license", "compatibility", "allowed-tools", "metadata"}
PAIR = re.compile(r"([a-zA-Z0-9_-]+):(?: (.*))?")


def _scalar(value):
    """Read an unambiguous single-line YAML string, rejecting other syntax."""
    if not value:
        raise ValueError("empty scalar: use a quoted string")
    if value.startswith('"'):
        result = json.loads(value)
        if not isinstance(result, str):
            raise ValueError("expected a string")
        return result
    if value.startswith("'"):
        if not re.fullmatch(r"'(?:[^']|'')*'", value):
            raise ValueError("invalid single-quoted string")
        return value[1:-1].replace("''", "'")
    if (
        value[0] in "-?:,[]{}#&*!|>'\"%@`"
        or re.search(r":(?:\s|$)|\s#", value)
        or value.lower() in {"true", "false", "yes", "no", "on", "off", "null", "~", ".nan", ".inf", "+.inf", "-.inf"}
        or re.match(r"[+\-.\d]", value)
    ):
        raise ValueError("unsupported or ambiguous YAML scalar: quote it")
    return value


def _frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("expected frontmatter enclosed by --- lines")
    lines = lines[1:lines.index("---", 1)]
    if any(ord(char) < 32 for line in lines for char in line):
        raise ValueError("unsupported control characters in frontmatter")
    fields = {}
    index = 0
    while index < len(lines):
        line = lines[index]
        index += 1
        if not line.strip():
            continue
        match = PAIR.fullmatch(line)
        if not match:
            raise ValueError("expected an unindented field: value")
        key, value = match.groups()
        if key not in FIELDS or key in fields:
            raise ValueError(f"unknown or duplicate field: {key}")
        if key == "metadata":
            if value is not None:
                raise ValueError("metadata must be an indented string mapping")
            mapping = {}
            while index < len(lines) and (not lines[index].strip() or lines[index].startswith("  ")):
                item = lines[index]
                index += 1
                if not item.strip():
                    continue
                pair = PAIR.fullmatch(item[2:])
                if not pair or pair[1] in mapping:
                    raise ValueError("invalid or duplicate metadata entry")
                mapping[pair[1]] = _scalar(pair[2])
            fields[key] = mapping
        elif value in {">", ">-"}:
            block = []
            while index < len(lines) and (not lines[index].strip() or lines[index].startswith("  ")):
                item = lines[index]
                index += 1
                if item.strip() and (item.startswith("   ") or "\t" in item):
                    raise ValueError("folded strings require exactly two spaces of indentation")
                block.append(item[2:] if item.strip() else "")
            raw = "\n".join(block).rstrip("\n")
            folded = re.sub(r"\n+", lambda m: " " if len(m[0]) == 1 else "\n" * (len(m[0]) - 1), raw)
            fields[key] = folded + ("\n" if value == ">" and raw else "")
        else:
            fields[key] = _scalar(value)
    return fields


def validate(skill):
    """Return format problems for one skill directory without writing files."""
    try:
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        fields = _frontmatter(text)
    except (OSError, ValueError) as error:
        return [str(error)]
    problems = []
    name = fields.get("name", "")
    if not 1 <= len(name) <= 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        problems.append("name must contain 1–64 lowercase ASCII letters, digits, or single hyphens between words")
    if name != skill.name:
        problems.append("name must match the skill directory")
    for key, limit in (("description", 1024), ("compatibility", 500)):
        if key == "description" or key in fields:
            value = fields.get(key, "")
            if not value.strip() or len(value) > limit:
                problems.append(f"{key} must contain 1–{limit} characters and cannot be blank")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skills", nargs="*", type=Path, help="skill directories; defaults to all skills/ children")
    args = parser.parse_args(argv)
    skills = args.skills or sorted((Path(__file__).resolve().parents[1] / "skills").glob("*"))
    if not skills:
        print("No skills found.", file=sys.stderr)
        return 1
    failed = False
    for skill in skills:
        problems = validate(skill)
        if problems:
            failed = True
            for problem in problems:
                print(f"{skill}: {problem}", file=sys.stderr)
        else:
            print(f"Valid skill: {skill}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
