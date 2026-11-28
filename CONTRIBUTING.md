# Contributing

Thank you for helping make these skills useful, safe, and trustworthy. Issues and pull requests are welcome.

## Before you contribute

- Check the existing [skills](skills/) and open issues to avoid duplicating work.
- For a substantial new skill or behavior change, open an issue first to discuss scope and intended users.
- Never include credentials, private customer data, or confidential repository content.
- Respect the licenses and attribution requirements of any material you reference.

## Adding a skill

1. Create `skills/<lowercase-hyphenated-name>/SKILL.md`.
2. Add YAML frontmatter with a matching `name` and a concise `description` that says what the skill does and when to use it.
3. Keep the skill focused. Put supporting material in the skill's own directory and link to it with relative paths.
4. Include a skill-local `README.md` when users need installation, compatibility, or usage notes.
5. Explain the skill's scope, assumptions, validation expectations, and safety boundaries. Do not present skill text as higher priority than user or platform instructions.
6. Run the local validator:

   ```text
   python tools/validate_skills.py
   ```

7. Describe the user-visible change and validation performed in your pull request.

## Pull request expectations

- Keep changes focused and use clear, descriptive commit/PR messages.
- Update the root skill catalogue when adding or renaming a skill.
- Include evidence for behavior or compatibility claims; prefer authoritative, current sources.
- Call out limitations and any validation you could not perform.
- Be responsive to review feedback and keep the pull request up to date.

All contributions are subject to the [MIT License](LICENSE) and our [Code of Conduct](CODE_OF_CONDUCT.md).
