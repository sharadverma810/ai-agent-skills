#!/usr/bin/env python3
"""Validate basic Agent Skills repository conventions using only the standard library."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_dir.relative_to(ROOT)}: missing SKILL.md"]

    text = skill_file.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return [f"{skill_file.relative_to(ROOT)}: missing YAML frontmatter"]

    try:
        end = next(index for index in range(1, len(lines)) if lines[index].strip() == "---")
    except StopIteration:
        return [f"{skill_file.relative_to(ROOT)}: frontmatter is not closed"]

    metadata: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if not separator:
            errors.append(f"{skill_file.relative_to(ROOT)}: invalid frontmatter entry")
            continue
        metadata[key.strip()] = value.strip().strip("\"'")

    name = metadata.get("name", "")
    description = metadata.get("description", "")
    if not name:
        errors.append(f"{skill_file.relative_to(ROOT)}: missing name metadata")
    elif not NAME_PATTERN.fullmatch(name):
        errors.append(f"{skill_file.relative_to(ROOT)}: name must use lowercase letters, digits, and hyphens")
    elif name != skill_dir.name:
        errors.append(f"{skill_file.relative_to(ROOT)}: name must match directory '{skill_dir.name}'")

    if not description:
        errors.append(f"{skill_file.relative_to(ROOT)}: missing description metadata")
    elif len(description) > 1024:
        errors.append(f"{skill_file.relative_to(ROOT)}: description exceeds 1024 characters")

    return errors


def main() -> int:
    skills_root = ROOT / "skills"
    if not skills_root.is_dir():
        print("Error: missing skills/ directory", file=sys.stderr)
        return 1

    skill_dirs = sorted(path for path in skills_root.iterdir() if path.is_dir())
    if not skill_dirs:
        print("Error: add at least one skill directory under skills/", file=sys.stderr)
        return 1

    errors = [error for skill_dir in skill_dirs for error in validate_skill(skill_dir)]
    if errors:
        print("\n".join(f"Error: {error}" for error in errors), file=sys.stderr)
        return 1

    print(f"Validated {len(skill_dirs)} skill(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
