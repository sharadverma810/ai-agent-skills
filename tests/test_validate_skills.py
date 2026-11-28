from __future__ import annotations

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from tools.validate_skills import ROOT, main, validate_repository


class ValidateSkillsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        (self.root / "skills").mkdir()

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def create_skill(
        self,
        directory_name: str = "sample-skill",
        frontmatter: str | None = None,
        body: str = "",
        readme: str | None = None,
    ) -> Path:
        skill_dir = self.root / "skills" / directory_name
        skill_dir.mkdir(parents=True, exist_ok=True)
        if frontmatter is None:
            frontmatter = (
                f"name: {directory_name}\n"
                "description: A sample skill. Use it when testing repository validation.\n"
            )
        (skill_dir / "SKILL.md").write_text(
            f"---\n{frontmatter}---\n\n{body}", encoding="utf-8"
        )
        if readme is not None:
            (skill_dir / "README.md").write_text(readme, encoding="utf-8")
        return skill_dir

    def test_valid_skill_and_host_specific_metadata_pass(self) -> None:
        self.create_skill(
            frontmatter=(
                "name: sample-skill\n"
                "description: A valid skill description.\n"
                "compatibility: Requires a local .NET SDK.\n"
                "metadata:\n"
                "  author: community\n"
                "  version: \"1.0\"\n"
                "allowed-tools: Read Search\n"
                "paths:\n"
                "  - '**/*.cs'\n"
            )
        )

        self.assertEqual(validate_repository(self.root), [])

    def test_missing_skills_directory_and_empty_skills_are_reported(self) -> None:
        missing_root = self.root / "missing"
        missing_root.mkdir()
        self.assertTrue(any("missing skills directory" in error for error in validate_repository(missing_root)))
        self.assertTrue(any("at least one skill" in error for error in validate_repository(self.root)))

    def test_skill_directory_requires_skill_markdown(self) -> None:
        (self.root / "skills" / "empty-skill").mkdir()

        errors = validate_repository(self.root)

        self.assertTrue(any("empty-skill: missing SKILL.md" in error for error in errors))

    def test_skill_directory_name_is_validated_even_without_skill_markdown(self) -> None:
        (self.root / "skills" / "Bad Name").mkdir()

        errors = validate_repository(self.root)

        self.assertTrue(any("directory name must be" in error for error in errors))

    def test_missing_unclosed_and_malformed_frontmatter_are_reported(self) -> None:
        cases = (
            ("no-frontmatter", None, "must start"),
            ("unclosed-frontmatter", "name: unclosed-frontmatter\n", "closing"),
            ("malformed-frontmatter", "name: [\n", "invalid YAML"),
            ("non-mapping-frontmatter", "- item\n", "must be a mapping"),
        )
        for directory_name, frontmatter, expected in cases:
            with self.subTest(directory_name=directory_name):
                skill_dir = self.root / "skills" / directory_name
                skill_dir.mkdir()
                if frontmatter is None:
                    content = "A body without frontmatter."
                elif directory_name == "unclosed-frontmatter":
                    content = f"---\n{frontmatter}"
                else:
                    content = f"---\n{frontmatter}---\n"
                (skill_dir / "SKILL.md").write_text(content, encoding="utf-8")

                errors = validate_repository(self.root)

                self.assertTrue(any(expected in error for error in errors), errors)
                for other_dir in tuple((self.root / "skills").iterdir()):
                    if other_dir != skill_dir:
                        for item in other_dir.iterdir():
                            item.unlink()
                        other_dir.rmdir()

    def test_required_metadata_and_duplicate_yaml_keys_are_validated(self) -> None:
        self.create_skill(
            frontmatter="name: sample-skill\nname: another-name\ndescription: Duplicate.\n"
        )

        errors = validate_repository(self.root)

        self.assertTrue(any("invalid YAML frontmatter" in error for error in errors))

        for item in (self.root / "skills" / "sample-skill").iterdir():
            item.unlink()
        (self.root / "skills" / "sample-skill").rmdir()
        self.create_skill(frontmatter="name: sample-skill\n")

        errors = validate_repository(self.root)

        self.assertTrue(any("required 'description'" in error for error in errors))

    def test_name_constraints_folder_match_and_duplicates_are_validated(self) -> None:
        self.create_skill(
            directory_name="invalid-name",
            frontmatter="name: Wrong--Name\ndescription: Invalid name.\n"
        )
        self.create_skill()
        self.create_skill(
            directory_name="other-skill",
            frontmatter="name: sample-skill\ndescription: Duplicate name.\n",
        )

        errors = validate_repository(self.root)

        self.assertTrue(any("lowercase alphanumeric" in error for error in errors))
        self.assertTrue(any("must match directory" in error for error in errors))
        self.assertTrue(any("duplicate skill name" in error for error in errors))

    def test_invalid_optional_metadata_types_and_limits_are_reported(self) -> None:
        self.create_skill(
            frontmatter=(
                "name: sample-skill\n"
                "description: Valid description.\n"
                "compatibility:\n"
                "  - python\n"
                "metadata:\n"
                "  version: 1\n"
                "allowed-tools: [Read]\n"
            )
        )

        errors = validate_repository(self.root)

        self.assertTrue(any("optional 'compatibility'" in error for error in errors))
        self.assertTrue(any("values in 'metadata' must be strings" in error for error in errors))
        self.assertTrue(any("optional 'allowed-tools' must be a string" in error for error in errors))

    def test_name_and_description_character_limits_are_enforced(self) -> None:
        long_name = "a" * 65
        self.create_skill(
            directory_name=long_name,
            frontmatter=f"name: {long_name}\ndescription: Too long.\n",
        )
        self.create_skill(
            directory_name="long-description",
            frontmatter=(
                "name: long-description\n"
                f"description: {'d' * 1025}\n"
            ),
        )
        self.create_skill(
            directory_name="long-compatibility",
            frontmatter=(
                "name: long-compatibility\n"
                "description: Valid.\n"
                f"compatibility: {'c' * 501}\n"
            ),
        )

        errors = validate_repository(self.root)

        self.assertTrue(any("1-64 lowercase alphanumeric" in error for error in errors))
        self.assertTrue(any("description exceeds 1024 characters" in error for error in errors))
        self.assertTrue(any("compatibility" in error and "500 characters" in error for error in errors))

    def test_unicode_lowercase_skill_names_are_supported(self) -> None:
        self.create_skill(
            directory_name="analítica",
            frontmatter="name: analítica\ndescription: A localized skill.\n",
        )

        self.assertEqual(validate_repository(self.root), [])

    def test_missing_local_link_is_actionable(self) -> None:
        self.create_skill(body="See [the reference](references/not-there.md).\n")

        errors = validate_repository(self.root)

        self.assertTrue(any("local link target does not exist" in error for error in errors))
        self.assertTrue(any("SKILL.md" in error for error in errors))

    def test_relative_reference_image_and_code_examples_are_handled(self) -> None:
        skill_dir = self.create_skill(
            body=(
                "See [the guide][guide] and ` [not a link](missing-inline.md) `.\n\n"
                "```markdown\n[not a link](missing-code.md)\n```\n\n"
                "![diagram](assets/diagram.svg)\n\n"
                "[guide]: references/guide.md\n"
            ),
            readme="[instructions](SKILL.md)\n",
        )
        (skill_dir / "references").mkdir()
        (skill_dir / "references" / "guide.md").write_text("Guide.\n", encoding="utf-8")
        (skill_dir / "assets").mkdir()
        (skill_dir / "assets" / "diagram.svg").write_text("<svg />\n", encoding="utf-8")

        self.assertEqual(validate_repository(self.root), [])

    def test_external_anchor_and_root_relative_links_are_handled(self) -> None:
        self.create_skill(
            body=(
                "See [the repository guide](/CONTRIBUTING.md), "
                "[an anchor](#details), and [the standard](https://agentskills.io/specification).\n"
            )
        )
        (self.root / "CONTRIBUTING.md").write_text("Contribution guidance.\n", encoding="utf-8")

        self.assertEqual(validate_repository(self.root), [])

    def test_untrusted_path_cannot_escape_repository(self) -> None:
        self.create_skill(body="See [outside](../../../outside.md).\n")

        errors = validate_repository(self.root)

        self.assertTrue(any("escapes the repository" in error for error in errors))

    def test_main_returns_nonzero_for_invalid_repository(self) -> None:
        (self.root / "skills" / "empty-skill").mkdir()
        output = io.StringIO()

        with contextlib.redirect_stderr(output):
            result = main(self.root)

        self.assertEqual(result, 1)
        self.assertIn("missing SKILL.md", output.getvalue())

    def test_current_repository_skills_validate(self) -> None:
        self.assertEqual(validate_repository(ROOT), [])


if __name__ == "__main__":
    unittest.main()
