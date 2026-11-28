#!/usr/bin/env python3
"""Validate Agent Skills metadata and local Markdown references.

CommonMark links and images in skill SKILL.md and README.md files are checked.
External links and anchor-only links are skipped; code spans, fenced code, and
raw HTML links are not interpreted as Markdown references.
"""

from __future__ import annotations

import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = MarkdownIt("commonmark")


class UniqueKeyLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects ambiguous duplicate mapping keys."""


def _construct_unique_mapping(
    loader: UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False
) -> dict[object, object]:
    loader.flatten_mapping(node)
    mapping: dict[object, object] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            duplicate = key in mapping
        except TypeError as error:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                "mapping keys must be hashable",
                key_node.start_mark,
            ) from error
        if duplicate:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_unique_mapping
)


def _relative_path(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def _parse_frontmatter(skill_file: Path, root: Path) -> tuple[dict[object, object] | None, list[str]]:
    file_name = _relative_path(skill_file, root)
    try:
        text = skill_file.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        return None, [f"{file_name}: cannot read UTF-8 content: {error}"]

    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, [f"{file_name}: YAML frontmatter must start on the first line with ---"]

    try:
        closing_line = next(
            index for index in range(1, len(lines)) if lines[index].strip() == "---"
        )
    except StopIteration:
        return None, [f"{file_name}: YAML frontmatter is missing its closing --- delimiter"]

    try:
        metadata = yaml.load(
            "\n".join(lines[1:closing_line]), Loader=UniqueKeyLoader
        )
    except yaml.YAMLError as error:
        return None, [f"{file_name}: invalid YAML frontmatter: {error}"]

    if not isinstance(metadata, dict):
        return None, [f"{file_name}: YAML frontmatter must be a mapping"]
    if any(not isinstance(key, str) for key in metadata):
        return None, [f"{file_name}: frontmatter keys must be strings"]
    return metadata, []


def _is_valid_skill_name(name: str) -> bool:
    if (
        not 1 <= len(name) <= 64
        or name.startswith("-")
        or name.endswith("-")
        or "--" in name
    ):
        return False
    return all(
        character == "-"
        or (character.isalnum() and character.lower() == character)
        for character in name
    )


def _validate_metadata(skill_file: Path, skill_dir: Path, root: Path) -> tuple[str | None, list[str]]:
    metadata, errors = _parse_frontmatter(skill_file, root)
    if metadata is None:
        return None, errors

    file_name = _relative_path(skill_file, root)
    name = metadata.get("name")
    description = metadata.get("description")

    if not isinstance(name, str) or not name.strip():
        errors.append(f"{file_name}: missing or invalid required 'name' string")
        name = None
    elif not _is_valid_skill_name(name):
        errors.append(
            f"{file_name}: name must be 1-64 lowercase alphanumeric characters separated by single hyphens"
        )
    elif name != skill_dir.name:
        errors.append(
            f"{file_name}: name '{name}' must match directory '{skill_dir.name}'"
        )

    if not isinstance(description, str) or not description.strip():
        errors.append(f"{file_name}: missing or invalid required 'description' string")
    elif len(description) > 1024:
        errors.append(f"{file_name}: description exceeds 1024 characters")

    license_value = metadata.get("license")
    if "license" in metadata and (
        not isinstance(license_value, str) or not license_value.strip()
    ):
        errors.append(f"{file_name}: optional 'license' must be a non-empty string")

    compatibility = metadata.get("compatibility")
    if "compatibility" in metadata and (
        not isinstance(compatibility, str)
        or not compatibility.strip()
        or len(compatibility) > 500
    ):
        errors.append(
            f"{file_name}: optional 'compatibility' must be a non-empty string of at most 500 characters"
        )

    skill_metadata = metadata.get("metadata")
    if "metadata" in metadata:
        if not isinstance(skill_metadata, dict):
            errors.append(f"{file_name}: optional 'metadata' must be a string-to-string mapping")
        elif any(
            not isinstance(key, str) or not isinstance(value, str)
            for key, value in skill_metadata.items()
        ):
            errors.append(f"{file_name}: values in 'metadata' must be strings")

    allowed_tools = metadata.get("allowed-tools")
    if "allowed-tools" in metadata and not isinstance(allowed_tools, str):
        errors.append(f"{file_name}: optional 'allowed-tools' must be a string")

    return name if isinstance(name, str) else None, errors


def _markdown_targets(markdown_file: Path) -> tuple[list[str], list[str]]:
    try:
        text = markdown_file.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        return [], [f"{markdown_file}: cannot read UTF-8 content: {error}"]

    targets: list[str] = []
    for block in MARKDOWN.parse(text):
        for token in block.children or []:
            if token.type == "link_open":
                target = token.attrGet("href")
            elif token.type == "image":
                target = token.attrGet("src")
            else:
                continue
            if target:
                targets.append(target)
    return targets, []


def _validate_markdown_links(markdown_file: Path, root: Path) -> list[str]:
    file_name = _relative_path(markdown_file, root)
    targets, errors = _markdown_targets(markdown_file)
    for target in targets:
        try:
            parsed = urlsplit(target)
        except ValueError as error:
            errors.append(f"{file_name}: invalid Markdown link target {target!r}: {error}")
            continue

        if parsed.scheme or parsed.netloc or target.startswith("//"):
            continue
        if not parsed.path:
            continue

        target_path = unquote(parsed.path)
        if len(target_path) >= 3 and target_path[1] == ":" and target_path[2] in "\\/":
            errors.append(
                f"{file_name}: use a repository-relative Markdown link, not a Windows path: {target!r}"
            )
            continue

        if target_path.startswith("/"):
            resolved = (root / target_path.lstrip("/")).resolve()
        else:
            resolved = (markdown_file.parent / target_path).resolve()

        try:
            resolved.relative_to(root.resolve())
        except ValueError:
            errors.append(f"{file_name}: local link escapes the repository: {target!r}")
            continue

        if not resolved.exists():
            errors.append(f"{file_name}: local link target does not exist: {target!r}")

    return errors


def validate_repository(root: Path = ROOT) -> list[str]:
    root = root.resolve()
    skills_root = root / "skills"
    if not skills_root.is_dir():
        return ["skills/: missing skills directory"]

    skill_dirs = sorted(path for path in skills_root.iterdir() if path.is_dir())
    if not skill_dirs:
        return ["skills/: add at least one skill directory"]

    errors: list[str] = []
    declared_names: dict[str, str] = {}
    for skill_dir in skill_dirs:
        if not _is_valid_skill_name(skill_dir.name):
            errors.append(
                f"{_relative_path(skill_dir, root)}: directory name must be 1-64 lowercase alphanumeric characters separated by single hyphens"
            )
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{_relative_path(skill_dir, root)}: missing SKILL.md")
            continue

        name, metadata_errors = _validate_metadata(skill_file, skill_dir, root)
        errors.extend(metadata_errors)
        if name:
            previous = declared_names.get(name)
            current = _relative_path(skill_file, root)
            if previous:
                errors.append(
                    f"{current}: duplicate skill name '{name}' (also declared in {previous})"
                )
            else:
                declared_names[name] = current

        for markdown_file in (skill_file, skill_dir / "README.md"):
            if markdown_file.is_file():
                errors.extend(_validate_markdown_links(markdown_file, root))

    return errors


def main(root: Path = ROOT) -> int:
    errors = validate_repository(root)
    if errors:
        print("\n".join(f"Error: {error}" for error in errors), file=sys.stderr)
        return 1

    skills_root = root / "skills"
    skill_count = sum(path.is_dir() for path in skills_root.iterdir())
    print(f"Validated {skill_count} skill(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
