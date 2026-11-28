# Pact Contract Test Planning Skill

This Agent Skill creates evidence-backed, implementation-ready plans for consumer-driven Pact contract tests across HTTP APIs and asynchronous message integrations.

It uses service dependency maps and API/message contract inventories where available. It identifies real consumer-provider interactions, selects valuable scenarios, plans consumer tests and provider verification, checks Pact implementation capabilities, and optionally plans Pact Broker and CI/CD integration.

## Install

For project-level use, copy this directory into a location supported by the target agent. The shared `.agents/skills/` location is documented by both GitHub Copilot and Cursor:

```text
.agents/skills/pact-contract-test-planning/
```

GitHub Copilot also documents `.github/skills/`, and Cursor documents `.cursor/skills/`. Supported surfaces and locations vary, so check the current [Copilot skill guidance](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) or [Cursor skill documentation](https://cursor.com/docs/skills). Custom harnesses must explicitly load `SKILL.md` and its referenced files.

## Compatibility and requirements

| Attribute | Details |
|---|---|
| Skill identifier | `pact-contract-test-planning` |
| License | Covered by this repository's [MIT License](../../LICENSE). |
| Versioning | Versioned with the complete repository collection; see the [changelog](../../CHANGELOG.md) and [release policy](../../docs/RELEASING.md). |
| Protocols | HTTP request/response and asynchronous message interactions |
| Approach | Consumer-driven contract testing with Pact |
| Languages | Language-agnostic planning; inspect the actual consumer/provider stacks and select a supported Pact implementation |
| Preferred inputs | Dependency map, API Contract Discovery inventory, consumer/provider repositories, existing tests and CI conventions |
| Broker | Optional; discover existing Pact Broker/PactFlow or propose an artifact-sharing approach |
| Outputs | Markdown plans and machine-readable YAML inventories/indexes |
| Side effects | Planning documentation only; no source, test, schema, package, CI/CD, broker or production changes |

This skill does not implement Pact tests or prove broker transport, performance, resilience, security or end-to-end behavior. It recommends separate validation where appropriate.
This describes intended compatibility, not a claim that the skill has been tested on every agent product.

## Important Pact role distinction

For HTTP, the application making the request is the Pact consumer and the API responding is the provider. For asynchronous message contracts, the application receiving and handling the message is the consumer, while the application producing the message is the provider. Message Pact tests cover message content and metadata, not broker delivery semantics.

## Supporting references

- [Plan templates](references/plan-templates.md) — required structure for standalone implementation plans and the machine-readable plan index.
- [Decision guide](references/decision-guide.md) — protocol role mapping, scenario selection, matching, complementary test boundaries and readiness rules.
- [Authoritative guidance](references/authoritative-guidance.md) — Pact documentation references and the current support caveats to re-check at execution time.
- [Evaluation cases](references/evaluation-cases.md) — maintainer-only synthetic cases for reviewing changes to this skill; not required for routine Pact planning.

## Requirements for the agent

The agent needs repository read access and code search/inspection. Access to both consumer and provider repositories improves plan completeness. Pact Broker, telemetry and CI access are optional and must be authorized. The skill checks current Pact implementation support and does not hard-code package versions.
