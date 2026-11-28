---
name: api-contract-discovery
description: Discover and document evidence-backed HTTP API and asynchronous messaging contracts. Compare implementation with specifications, tests, configuration and authorized runtime evidence; produce a traceable inventory and gap report. Use for API onboarding, compatibility analysis, integration planning or contract-test preparation.
---

# API Contract Discovery

## Purpose and boundaries

Discover what a bounded service or service group provides, consumes, publishes and expects across HTTP and asynchronous messaging boundaries. Report the evidence and uncertainty; do not turn assumptions into contract facts.

This skill is for discovery and documentation. It does not implement or approve API changes, create Pact tests, test security, fuzz APIs, load test, replay traffic, deploy services, or modify application code, tests, production specifications, configuration or infrastructure.

Use the repository's existing documentation conventions. For detailed extraction guidance, evidence rules, contract semantics and inventory fields, read [the discovery playbook](references/discovery-playbook.md) and [the inventory format](references/inventory-format.md).

## Safety and evidence rules

- Inspect the repository's agent instructions and working-tree state first. Preserve existing user changes.
- Keep analysis read-only except for requested discovery artifacts. Never overwrite an existing OpenAPI/AsyncAPI specification or unrelated file.
- Do not call live endpoints, publish or consume messages, query operational systems, or inspect production telemetry unless the user explicitly authorizes that specific read-only access.
- Do not fetch arbitrary external schema references automatically. Record unresolved references; follow them only with explicit authorization or an approved local copy.
- Never persist credentials, tokens, secrets, personal data or raw production payloads. Use synthetic examples and label them as synthetic.
- Cite material claims to specific evidence: repository/revision, path and symbol or schema pointer, test, configuration key, deployment resource, authorized query, or attributable owner statement.
- Keep implementation, specification, test, configuration/deployment and runtime evidence separate. Lack of a search hit or runtime observation does not prove absence.
- Mark facts that cannot be established as `unknown`; retain conflicts rather than silently selecting a source of truth.

## Workflow

1. **Bound the scope.** Identify the requested service(s), repositories, revisions, paths and interaction types. If the boundary is genuinely unclear, ask one focused question; otherwise state reasonable assumptions and proceed. Record inaccessible repositories and excluded areas.
2. **Discover evidence sources.** Inspect existing API and message specifications, schemas, route/client registrations, handlers, validators, serializers, middleware, tests, relevant configuration and deployment definitions. Use runtime evidence only when explicitly authorized. Follow the [discovery playbook](references/discovery-playbook.md).
3. **Trace contract behavior.** Trace registrations to handlers and relevant middleware/configuration. Record provider operations separately from outbound client expectations; record message publishers separately from consumers. Preserve wire-level distinctions such as required/optional, nullable, omitted, defaulted and empty.
4. **Compare sources.** Identify alignment, implementation without documentation, declarations not located in scope, concrete mismatches, conditional behavior and unknowns. Do not infer consumers, delivery guarantees, status codes, security requirements or compatibility from names or library choice alone.
5. **Produce requested artifacts.** For durable discovery, create or update a scope-appropriate inventory and concise report using existing repository conventions. The inventory is the canonical analysis output; reports summarize it and link to evidence. Do not produce empty placeholder documents or duplicate full schemas across files. If the task is focused or the workspace is read-only, return a focused report in the response instead.
6. **Validate and report coverage.** Check unique contract/evidence IDs, internal references, YAML syntax using already available tools, and consistency between inventory and summary. Do not install dependencies just for validation. State coverage and limitations honestly.

## Inventory and report requirements

Use the structure and controlled status values in [the inventory format](references/inventory-format.md). Each contract should have:

- A stable ID, service/participant role, direction, protocol or interaction kind.
- Separate implementation, specification, test and runtime statuses where applicable.
- Evidence IDs for material facts, plus explicit unknowns and limitations.
- Wire-level request/response or message details when supported by evidence.

Every report must start with one status and repeat it in its conclusion:

- `COMPLETE_FOR_SCOPE` — declared scope was examined without known material access gaps; this is not a claim that every runtime path is known.
- `PARTIAL` — relevant repositories, code paths, specifications, environments or evidence sources were not accessible or examined.
- `BLOCKED` — the target boundary or required access prevents meaningful discovery.
- `NOT_APPLICABLE` — no HTTP or asynchronous messaging contract is in the declared scope.

Include counts where feasible: repositories/services in scope and inspected, provider HTTP operations, outbound HTTP expectations, webhooks, message publishers/consumers, schemas and unresolved references, plus mismatches and evidence-confidence distribution. Explain how operations were found and where dynamic registration may have limited coverage.

## Completion checklist

- Scope, repository revisions, exclusions and limitations are stated.
- Provider operations, client expectations, publishers and consumers are not conflated.
- Specifications are compared with implementation evidence where applicable.
- Tests and runtime observations are described only for the behaviors, environments and time windows they cover.
- Unknowns and conflicting evidence remain visible and traceable.
- The inventory parses and its IDs/references are consistent, if an inventory was created.
- No application or live system was changed and no sensitive data was persisted.
