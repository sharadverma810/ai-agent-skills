# Contributing

Thank you for helping make these skills useful, safe, and trustworthy. Issues and pull requests are welcome.

## Before you contribute

- Check the existing [skills](skills/) and open issues to avoid duplicating work.
- For a substantial new skill or behavior change, open an issue first to discuss scope and intended users.
- Never include credentials, private customer data, or confidential repository content.
- Respect the licenses and attribution requirements of any material you reference.

## Adding a skill

1. Create `skills/<lowercase-hyphenated-name>/SKILL.md`.
2. Follow the [Agent Skills specification](https://agentskills.io/specification): include YAML frontmatter with a matching `name` and a concise `description` that says what the skill does and when to use it. Keep tool-specific metadata documented and do not imply that every agent supports it.
3. Keep the skill focused. Put supporting material in the skill's own directory and use relative links. Add `references/` when detailed, optional guidance benefits from progressive loading.
4. Include a skill-local `README.md` when users need installation, compatibility, prerequisites, limitations, or usage notes. State supported agent products and install locations conservatively, with links to current official guidance where useful.
5. Explain the skill's scope, assumptions, validation expectations, and safety boundaries. Do not present skill text as higher priority than user or platform instructions.
6. Do not add a custom top-level `version` field to `SKILL.md`. Skills follow repository release tags; see [release guidance](docs/RELEASING.md).
7. Add a changelog entry for a user-visible change. Internal maintenance changes with no meaningful user impact may be omitted; follow [CHANGELOG.md](CHANGELOG.md).
8. Use Python 3.10 or later, install development dependencies, and run both checks:

   ```text
   python -m pip install -r requirements-dev.txt
   python tools/validate_skills.py
   python -m unittest discover -s tests -v
   ```

   The validator checks CommonMark links and images in each skill's `SKILL.md` and optional `README.md`. External URLs and anchor-only links are skipped; links inside code spans, fenced code, and raw HTML are outside its scope.

9. Describe the user-visible change and exact validation performed in your pull request. Call out any checks you could not run.

## Pull request expectations

- Keep changes focused and use clear, descriptive commit/PR messages.
- Update the root skill catalogue when adding or renaming a skill.
- Include evidence for behavior or compatibility claims; prefer authoritative, current sources.
- State the affected skill, compatibility impact, changelog decision, and validation commands/results.
- Call out limitations and any validation you could not perform.
- Be responsive to review feedback and keep the pull request up to date.

Maintainers review contributions before merging. See [release guidance](docs/RELEASING.md) for the changelog and repository tag/release process.

All contributions are subject to the [MIT License](LICENSE) and our [Code of Conduct](CODE_OF_CONDUCT.md).
