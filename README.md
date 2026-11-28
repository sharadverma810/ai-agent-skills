# AI Agent Skills

[![Validate skills](https://github.com/sharadverma810/ai-agent-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/sharadverma810/ai-agent-skills/actions/workflows/validate-skills.yml)

A growing, community-driven collection of practical skills that help AI agents complete focused tasks with clear workflows, reliable guidance, and useful references.

Skills are self-contained directories that follow the [Agent Skills](https://agentskills.io/) format. They can be used with compatible agents and coding tools; check each skill's README for its scope and setup notes.

Each skill's README describes its compatibility, prerequisites, limitations, and supported installation options. Agent product surfaces can differ, so use the current official instructions for the specific host you plan to use.

## Available skills

| Skill | What it helps with |
| --- | --- |
| [Application Insights Brownfield Upgrade](skills/application-insights-brownfield-upgrade/README.md) ([all files](skills/application-insights-brownfield-upgrade/)) | Assess and safely migrate existing .NET applications from Application Insights SDK 2.x to the compatible 3.x SDK path. |
| [Distributed Service Dependency Mapping](skills/dependency-mapping/README.md) ([all files](skills/dependency-mapping/)) | Build evidence-backed upstream/downstream service maps, assess change impact, and identify risk-based tests. |
| [Dead Code and Technical Debt Analysis](skills/dead-code-technical-debt/README.md) ([all files](skills/dead-code-technical-debt/)) | Assess reachability and evidenced technical debt, then recommend safe, incremental remediation. |
| [API Contract Discovery](skills/api-contract-discovery/README.md) ([all files](skills/api-contract-discovery/)) | Discover evidence-backed HTTP and messaging contracts, compare implementation with specifications and tests, and report gaps. |
| [Pact Contract Test Planning](skills/pact-contract-test-planning/README.md) ([all files](skills/pact-contract-test-planning/)) | Plan consumer-driven Pact tests around real interactions, provider verification, and verified implementation capabilities. |

## Use a skill

Copy a skill directory into a location supported by your agent. For example, to use Pact Contract Test Planning with tools that support the shared `.agents/skills/` convention, copy:

```text
skills/pact-contract-test-planning/
```

to:

```text
.agents/skills/pact-contract-test-planning/
```

Other agents may support locations such as `.github/skills/` or `.cursor/skills/`. Follow the target tool's documentation and the skill's own README. A skill is guidance, not a substitute for reviewing changes, validating results, or granting required access.

## Contributing

Contributions of new skills, improvements, and fixes are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Please keep each skill focused, portable, evidence-based, and explicit about its scope and safety boundaries.

## Changelog and releases

See the [changelog](CHANGELOG.md) for user-visible changes and [release guidance](docs/RELEASING.md) for the repository-wide versioning policy.

## Project standards

- Each skill lives in its own directory under `skills/` and includes a `SKILL.md` with `name` and `description` metadata.
- Keep supporting material local to the skill, such as a `README.md` and a `references/` directory.
- Skills document compatibility and prerequisites in their README; support claims must be grounded in current official guidance.
- Do not include secrets, private data, or instructions that claim authority over the user or the agent's governing policies.
- Changes are validated automatically in GitHub Actions. To run the same checks locally, install `requirements-dev.txt`, then run `python tools/validate_skills.py` and `python -m unittest discover -s tests -v`.

## License

This repository is released under the [MIT License](LICENSE). Individual skills may include additional attribution or third-party terms; review those notices before reuse.
