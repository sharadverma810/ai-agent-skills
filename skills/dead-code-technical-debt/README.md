# Dead Code and Technical Debt Analysis

This skill helps assess dead-code candidates and technical debt using evidence from source structure, build/test results, history, and authorized operational sources. It is analysis-only and does not remove or modify application code.

## Install

For project-level use, copy this folder to a location supported by the target agent. The shared `.agents/skills/` location is documented by both GitHub Copilot and Cursor:

```text
.agents/skills/dead-code-technical-debt/
```

GitHub Copilot also documents `.github/skills/`, and Cursor documents `.cursor/skills/`. Supported surfaces and locations vary, so check the current [Copilot skill guidance](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) or [Cursor skill documentation](https://cursor.com/docs/skills). A custom harness must explicitly load `SKILL.md` and any referenced resources.

## Compatibility and requirements

| Attribute | Details |
| --- | --- |
| Skill identifier | `dead-code-technical-debt` |
| Versioning | Versioned with the complete repository collection; see the [changelog](../../CHANGELOG.md) and [release policy](../../docs/RELEASING.md). |
| Agent format | Agent Skills directory with a `SKILL.md`, following the [Agent Skills specification](https://agentskills.io/specification). |
| Runtime requirements | Language- and framework-agnostic. Use the repository's existing build, test, and analysis tools; do not install new tools or dependencies without authorization. |
| Agent capabilities | Repository read access and code search/inspection. History, coverage, or runtime sources are optional and must be available and authorized. |
| Output | Evidence-backed findings and an incremental roadmap; durable report files are created only when requested or required by repository conventions. |
| Side effects | Read-only analysis. It must not modify application source, tests, dependencies, configuration, infrastructure, or production state. |

This describes intended compatibility, not a claim that the skill has been tested on every agent product.
