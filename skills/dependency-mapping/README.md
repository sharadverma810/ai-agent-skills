# Distributed Service Dependency Mapping

This skill helps map a Web API or microservice's evidence-backed upstream consumers, downstream dependencies, contracts, critical flows, and change impact. It is language-, framework-, cloud-, and broker-agnostic.

## Install

For project-level use, copy this folder to a location supported by the target agent. The shared `.agents/skills/` location is documented by both GitHub Copilot and Cursor:

```text
.agents/skills/dependency-mapping/
```

GitHub Copilot also documents `.github/skills/`, and Cursor documents `.cursor/skills/`. Supported surfaces and locations vary, so check the current [Copilot skill guidance](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) or [Cursor skill documentation](https://cursor.com/docs/skills). A custom harness must explicitly load `SKILL.md` and any referenced resources.

## Compatibility and requirements

| Attribute | Details |
| --- | --- |
| Skill identifier | `dependency-mapping` |
| Versioning | Versioned with the complete repository collection; see the [changelog](../../CHANGELOG.md) and [release policy](../../docs/RELEASING.md). |
| Agent format | Agent Skills directory with a `SKILL.md`, following the [Agent Skills specification](https://agentskills.io/specification). |
| Runtime requirements | No specific programming language, framework, cloud provider, or broker. Use repository conventions and available evidence. |
| Agent capabilities | Repository read access and code search/inspection for static analysis. Runtime evidence is optional and requires authorized, read-only access to the relevant telemetry or operational sources. |
| Output | Evidence-backed Markdown; Mermaid diagrams are optional when they clarify supported relationships. |
| Side effects | Produces analysis artifacts only when requested or required by repository conventions. It must not modify application code, tests, infrastructure, production configuration, or live systems. |

This describes intended compatibility, not a claim that the skill has been tested on every agent product.
