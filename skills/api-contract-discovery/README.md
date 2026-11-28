# API Contract Discovery

Portable Agent Skill for evidence-backed discovery of HTTP API and asynchronous messaging contracts.

## Contents

- `SKILL.md` — activation metadata, safety boundaries, workflow and completion criteria.
- `references/discovery-playbook.md` — detailed HTTP, messaging, schema and evidence extraction guidance.
- `references/inventory-format.md` — normalized inventory model and controlled values.
- `references/contract-inventory.schema.json` — structural JSON Schema for validating an inventory represented as JSON.

## Install

For project-level use, copy this folder to a location supported by the target agent. The shared `.agents/skills/` location is documented by both GitHub Copilot and Cursor:

```text
.agents/skills/api-contract-discovery/
```

GitHub Copilot also documents `.github/skills/`, and Cursor documents `.cursor/skills/`. Supported surfaces and locations vary, so check the current [Copilot skill guidance](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) or [Cursor skill documentation](https://cursor.com/docs/skills). A custom harness must explicitly load `SKILL.md` and its referenced files.

## Compatibility and requirements

| Attribute | Details |
| --- | --- |
| Skill identifier | `api-contract-discovery` |
| License | Covered by this repository's [MIT License](../../LICENSE). |
| Versioning | Versioned with the complete repository collection; see the [changelog](../../CHANGELOG.md) and [release policy](../../docs/RELEASING.md). |
| Agent format | Agent Skills directory with a `SKILL.md`, following the [Agent Skills specification](https://agentskills.io/specification). |
| Runtime requirements | No specific language, framework, cloud provider, or broker. Use existing repository conventions and available evidence. |
| Agent capabilities | Repository read access and code search/inspection for static analysis. Runtime evidence is optional and requires explicit authorization for the relevant read-only systems. |
| Output | Evidence-backed Markdown; a structured inventory and report are created only when requested or required by repository conventions. |
| Side effects | Read-only against application and operational systems by default; only requested analysis artifacts may be written. |

This describes intended compatibility, not a claim that the skill has been tested on every agent product.

## Use

Examples:

- “Discover the inbound HTTP operations, outbound client expectations, and message handlers for `orders-api`. Compare them with the specs and tests. Write a scoped inventory and gap report; do not access live systems.”
- “Inspect `GET /api/orders/{id}` and report its request, response, validation, authorization and serialization behavior with evidence.”
- “Compare the `orders` producer and `billing` consumer contracts using only the two repositories available here. Report unresolved topology as unknown.”

The skill is read-only against application and operational systems by default. It may create only the requested analysis artifacts.

## Validate

Use the official [`skills-ref` validator](https://github.com/agentskills/agentskills/tree/main/skills-ref) when available:

```text
skills-ref validate path/to/api-contract-discovery
```

The bundled JSON Schema checks inventory structure, not the truth or completeness of its contents. YAML-to-JSON conversion may require a YAML parser already available in the user's environment. Test the skill against representative repositories and agent clients before relying on it for release-critical decisions.

## References

- [Agent Skills specification](https://agentskills.io/specification)
- [OpenAPI Specification](https://spec.openapis.org/oas/)
- [AsyncAPI documentation](https://www.asyncapi.com/docs)
- [JSON Schema](https://json-schema.org/specification)
- [CloudEvents](https://cloudevents.io/)
