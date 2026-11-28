# Releases and versioning

This repository versions the **complete skill collection**. A release tag pins the repository state, including every skill and its supporting files. Individual skills do not have separate version numbers.

## Version format

Use semantic version tags in the form `vMAJOR.MINOR.PATCH` (for example, `v1.0.0`):

- **MAJOR** for incompatible repository-wide changes, removal or renaming of a published skill path, or a breaking change to packaging conventions.
- **MINOR** for a new skill, a substantial backwards-compatible skill capability, or meaningful new repository tooling.
- **PATCH** for corrections, reference updates, documentation fixes, and non-breaking validator improvements.

The initial public repository state has no formal version tag. The maintainer chooses when the collection is ready for its first release; the initial commit must not be treated as a release retroactively.

Do not add a custom top-level `version` key to `SKILL.md` frontmatter. It is not a standard Agent Skills field. If per-skill versioning becomes necessary, propose and document a separate convention before adding it. Until then, repository tags are the supported way to pin a known collection state.

## Changelog

Add user-visible changes under `Unreleased` in [CHANGELOG.md](../CHANGELOG.md). Before a release:

1. Review the `Unreleased` entries and remove anything that was not included.
2. Move the included entries under a heading such as `## [v1.2.0] - YYYY-MM-DD`, using the actual release date.
3. Add a fresh `## Unreleased` section at the top.
4. Ensure the notes describe user-visible changes rather than claiming checks or compatibility that were not verified.

Do not invent historical entries or release dates. Pull requests should update the changelog when they make a user-visible change; a documentation-only or internal maintenance change may be omitted when it has no meaningful user impact.

## Creating a GitHub Release

Only release a reviewed commit that has been integrated into the default branch through the maintainer's normal review process.

1. Confirm the working tree is clean and the repository validator and unit tests pass on the release commit.
2. Choose the next semantic version and update the changelog as described above.
3. Create an annotated tag at the reviewed commit:

   ```sh
   git tag -a v1.2.0 -m "Release v1.2.0"
   ```

4. Push the tag:

   ```sh
   git push origin v1.2.0
   ```

5. Create a GitHub Release for that tag using the web interface or GitHub CLI, and use the corresponding changelog section for its notes:

   ```sh
   gh release create v1.2.0 --title "v1.2.0" --notes-file release-notes.md
   ```

   `release-notes.md` should contain only the notes for that release. Do not include secrets or claim that unrun validation passed.

Do not move or reuse a published release tag. Correct mistakes with a new release version and explain the correction in the changelog.

GitHub Copilot's `gh skill install` supports selecting a repository tag or commit SHA when installing a skill; consult the [current GitHub skill installation guide](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) for current command behavior.
