---
name: pact-contract-test-planning
description: Produces evidence-backed, implementation-ready plans for consumer-driven Pact HTTP and asynchronous message contract tests. Maps real consumer-provider interactions, selects valuable scenarios, defines matchers and provider states, checks implementation compatibility, and plans verification and CI/CD without modifying application code.
---

# Pact Contract Test Planning

## 1. Purpose

Use this skill to turn known service dependencies and API/message contracts into a practical, risk-based plan for consumer-driven contract testing with Pact.

The skill identifies which real consumer-provider interactions deserve Pact coverage, what each consumer actually relies on, how consumer tests and provider verification should be organized, what prerequisites and test data are needed, and how contract results can be shared and used in delivery workflows.

This skill is **analysis and planning only**. It creates documentation and machine-readable planning artifacts. It does not implement Pact tests, modify application code or test projects, install packages, publish contracts, change CI/CD pipelines, access production systems, or deploy services. A plan is not authorization to execute it.

## 2. When to use

- A team wants to introduce Pact contract testing across REST APIs or asynchronous message integrations.
- A developer or QA engineer needs a concrete plan for consumer tests and provider verification.
- A service has multiple consumers and the team needs to understand which interactions should be protected.
- A provider change may affect existing consumers and contract coverage needs to be assessed.
- A team wants to introduce or improve Pact Broker and deployment compatibility checks.
- An AI agent must create independent, technically detailed work plans that another agent or engineer can execute later.

## 3. Scope and boundaries

### In scope

- HTTP request/response interactions.
- Asynchronous message interactions, including message payload and metadata expectations.
- Consumer and provider repository discovery, where access is available.
- Contract selection based on actual consumer behavior and evidenced dependencies.
- Consumer test planning, provider verification planning, provider states, matchers, fixtures and test isolation.
- Pact implementation and feature compatibility research at execution time.
- Pact Broker, artifact-sharing and CI/CD integration planning.
- Complementary integration, schema, resilience and end-to-end test recommendations where Pact is not the right tool.

### Out of scope

- Generating or editing actual Pact test source code.
- Creating `.json` Pact files or claiming that a contract has been generated.
- Installing or upgrading Pact libraries, plugins, SDKs, test frameworks or broker software.
- Publishing pacts or verification results to a broker.
- Changing pipelines, deployment configuration, service code, schemas, infrastructure or runtime settings.
- Proving full provider functional correctness, business rules, broker delivery guarantees, performance, security posture or end-to-end behavior through Pact alone.
- Treating OpenAPI, AsyncAPI, JSON Schema or an event schema as a Pact contract. These artifacts describe interfaces/schemas; Pact contracts capture concrete consumer expectations and interactions.

### Operating principles

1. **Consumer needs first.** Plan contracts around interactions a real consumer performs and the behavior it depends on, not every endpoint or every schema field.
2. **Evidence before assumptions.** Identify consumers and providers from code, dependency maps, contracts, deployment/configuration evidence, runtime observations or attributable owner confirmation. Label the source and confidence.
3. **Do not invent consumers.** If a consumer is unknown, mark it unknown. Do not generate a Pact relationship from a guessed service name, IP address, package reference or generic architecture diagram.
4. **Pact is not a substitute for all testing.** Separate consumer-driven interaction checks from provider functional tests, schema conformance, broker integration, resilience, performance and end-to-end tests.
5. **Keep contracts minimal and useful.** Include only request/response fields, message content and metadata whose change could break the consumer. Avoid brittle assertions on provider implementation details.
6. **Keep HTTP and messaging roles precise.** Pact terminology differs from a service dependency map for asynchronous messaging; explain the role mapping in every plan.
7. **Verify implementation support.** Pact implementations differ in supported protocols, matching features and specification versions. Check current official guidance for the selected language/framework and record the date and source.
8. **Portable and harness-neutral.** Do not assume a particular IDE, agent, language, CI platform, broker or repository topology. Discover what is present.
9. **Plans must stand alone.** A separate agent must be able to execute a plan using its recorded repository, revision, prerequisites, steps, commands and acceptance criteria without the original chat.
10. **No unapproved changes.** Recommendations remain proposed. Do not modify application code or test infrastructure in this skill.

## 4. Pact terminology and role rules

Use Pact's consumer/provider terminology, not informal upstream/downstream labels alone.

### HTTP request/response interactions

- **Consumer:** the application making the HTTP request and interpreting the response.
- **Provider:** the application exposing the HTTP API and returning the response.

The consumer test exercises the consumer's API client/adapter against a Pact mock provider. Provider verification replays the request interactions against a locally running provider instance and compares the actual response with the consumer's expected response.

### Asynchronous message interactions

For an asynchronous message Pact:

- **Consumer:** the application that receives and handles the message. It defines the message content and metadata it expects.
- **Provider:** the application that produces/publishes the message. It is verified to produce a message matching the consumer's expectation.

This is intentionally different from some service dependency diagrams where the event publisher is described as upstream and the subscriber as downstream. Do not reverse Pact roles based on the direction of the broker flow.

Pact message tests focus on the message content and metadata. They do **not** prove that a real broker delivers, orders, retries, acknowledges, redelivers or dead-letters messages correctly. Those behaviors need separate broker/integration/resilience tests.

### Name participants consistently

Discover the team's existing Pact participant naming convention before proposing names. Keep names stable across builds and repositories. If an implementation or tooling convention requires distinct identities for HTTP and messaging interactions belonging to the same deployable service, define separate Pacticipant names and document their mapping to the real service. Do not silently create inconsistent aliases.

## 5. Inputs and prerequisites

### Preferred inputs

Use these artifacts when available:

- Distributed service dependency map, including edge IDs, consumers, providers, evidence and confidence.
- API Contract Discovery output, including service identifiers, contract IDs, endpoint/message inventories, schema references, gaps and evidence index.
- Consumer and provider repository locations and target branches/commits.
- Existing API clients, message handlers, tests, fixtures, schemas, OpenAPI/AsyncAPI documents and CI workflows.
- Existing Pact files, Pact Broker configuration, participant names, branch/environment naming rules and deployment records, where accessible.
- Team conventions for test frameworks, package management, build commands, versioning, ownership and secrets management.

### Missing inputs

The skill must remain useful if one or more preferred artifacts are missing.

- If dependency mapping is missing, perform bounded, read-only discovery in the available repositories; identify inaccessible consumer/provider repositories and mark the map partial.
- If API Contract Discovery output is missing, inspect the available source/specifications sufficiently to define candidate interactions, but do not claim a complete contract inventory. Recommend running `api-contract-discovery` when that skill is available.
- If consumer repositories are inaccessible, do not invent consumer-side test locations or implementation details. Produce a provider-side planning section only where evidence supports it and record the consumer-side blocker.
- If provider source is inaccessible, produce a consumer-side plan only where evidence supports it and record provider verification as blocked or not assessed.
- If only OpenAPI/AsyncAPI files exist, treat them as specification evidence, not proof that an active consumer exists.
- If runtime telemetry is unavailable, state that runtime usage and consumer identity are unverified.

Record input artifact paths, revisions/commits, dates and limitations. Treat stale maps and inventories as leads that must be reconciled with current source.

## 6. Workflow

Run the phases in order. Scale depth to the request, but do not skip consumer/provider identification or Pact implementation compatibility checks.

### Phase 0 — Initialize and protect repository state

1. Identify the task scope, target services and intended outcome: introduction, focused interaction plan, change-impact review, or CI/CD adoption plan.
2. Identify repositories, branches, commits, solution/project boundaries and working-tree state where accessible.
3. Inspect existing team guidance and test conventions before proposing paths or commands.
4. Record current date, agent/harness if known, languages/frameworks and tools actually available.
5. Use read-only access. Do not switch branches, stash/reset changes, commit, push, create PRs, install packages or edit source/test/pipeline files.
6. If durable outputs are requested or required by repository convention, create only the planning documentation described below. Preserve existing documents and unrelated work.

### Phase 1 — Establish the integration graph and evidence

For every candidate pair, identify:

- Real consumer application and provider application.
- Protocol: HTTP request/response or asynchronous message.
- Contract/interface: operation ID + method/route, or message/event name + destination/channel where known.
- Consumer code path: API client/adapter or message handler that implements the interaction.
- Provider code path: endpoint/handler or message producer that implements the behavior.
- Contract/schema sources and known versions.
- Dependency-map edge ID and API-contract ID, when available.
- Evidence type, confidence, source revision and environment/time window for runtime observations.

Use evidence sources in this order where applicable: concrete call/client/handler code; route or message registration and implementation; versioned API/message contracts; tests/fixtures; configuration/deployment topology; runtime traces/telemetry; attributable owner confirmation. No single source automatically proves the full relationship.

Use the following confidence labels:

| Label | Meaning |
|---|---|
| `CONFIRMED` | Direct implementation evidence plus independent corroboration, or an explicit owner-confirmed relationship with traceable source. State exactly what is confirmed. |
| `SUPPORTED` | Direct source, test or contract evidence supports the relationship, but independent corroboration is missing. |
| `INFERRED` | Indirect evidence suggests a relationship; further confirmation is required before a Pact plan is treated as implementation-ready. |
| `UNKNOWN` | Evidence is insufficient or sources conflict. State what is missing. |

Do not upgrade confidence merely because a name appears in a diagram or an endpoint appears in OpenAPI. Distinguish configured, declared, source-observed and runtime-observed relationships.

### Phase 2 — Validate contract inputs and identify gaps

For each interaction, check that the available contract information is sufficient to plan a meaningful Pact test.

For HTTP, inspect as relevant:

- Method, path and path parameter constraints.
- Query parameters, required headers and content negotiation.
- Request body structure, validation and serialization behavior.
- Response status, headers and consumer-used response fields.
- Error responses the consumer actually handles.
- Authentication/authorization expectations without capturing secrets or real tokens.
- API versioning, pagination, content type, date/time formats and nullability.

For asynchronous messages, inspect as relevant:

- Message name/type, event or command semantics and schema version.
- Payload structure and fields the handler actually reads or branches on.
- Metadata required by the consumer (for example content type, event type, correlation identifiers or agreed message attributes).
- Consumer handler/deserialization behavior and producer serialization/publishing path.
- Schema evolution, optional fields, unknown fields and compatibility conventions.
- Relevant provider preconditions needed to generate a representative message.

Compare implementation, existing OpenAPI/AsyncAPI/JSON Schema/Avro/Protobuf artifacts, fixtures and tests. Record differences as `IMPLEMENTED_UNDOCUMENTED`, `DOCUMENTED_NOT_FOUND`, `CONFLICTING`, `CONDITIONAL` or `UNKNOWN`. Do not resolve discrepancies by silently rewriting the source contract. Identify the owner decision or additional evidence needed.

If contract details are insufficient, create a gap with a clear next step rather than inventing a request, response, payload, header or provider state.

### Phase 3 — Select valuable Pact interactions

Create Pact candidates only for real inter-application interactions where a consumer has expectations that need independent verification against a provider.

For each candidate, ask:

1. Is there an identified consumer and provider with a concrete interaction?
2. Is the interaction owned by a consumer API client/adapter or message handler that can be tested in isolation?
3. What consumer defect or provider misunderstanding would this test catch?
4. Which exact parts of the request, response, message content or metadata does the consumer rely on?
5. Is this expectation already protected adequately by a maintained Pact contract?
6. Is the selected Pact implementation able to express and verify the required interaction?
7. Would a different test (schema conformance, component/integration, broker, resilience or end-to-end test) be a better fit?

Prioritize based on business/operational criticality, evidence of real use, change frequency or known volatility when measured, data integrity, failure impact, consumer count and compatibility risk. State the basis. Do not calculate a false-precision numeric score.

Do not generate one Pact interaction for every endpoint, every possible status code, every DTO field or every message schema permutation. Create scenarios only when they protect a real consumer expectation.

Do not plan a Pact solely because:

- An endpoint is publicly listed in OpenAPI but no consumer is known.
- A message schema exists but no receiving consumer is identified.
- A provider has internal functions that are not inter-application boundaries.
- A UI flow or end-to-end test calls multiple services; target the consumer API adapter/handler boundary instead.
- A behavior is a provider-only business rule that belongs in provider unit/functional tests.
- The desired test is actually about broker routing, retries, ordering, dead-lettering, throughput or infrastructure.

If no Pact candidates are justified, report that clearly and recommend the appropriate alternative validation rather than forcing Pact adoption.

### Phase 4 — Verify Pact implementation and platform compatibility

Before recommending libraries or code structure, inspect the actual consumer and provider stacks independently.

For every pair, record:

- Language, runtime/framework and test framework.
- Current Pact library and version, if any.
- Required protocol and features: HTTP, asynchronous messages, matching rules, provider states, plugins, specification version, broker publishing/retrieval, verification result publishing.
- Current official Pact implementation feature matrix and language-specific documentation.
- Compatibility with the project's target runtime, test runner, package manager and CI environment.
- Any differences between consumer and provider implementation capabilities.

Use current official Pact documentation, not assumptions from familiarity or prior projects. Record source URL, access date, page update date when available, and the relevant capability statement in `references-used.md` or the plan's evidence section. A cross-implementation feature matrix is an overview, not proof that the project's installed package version supports a feature; check the selected implementation's version-specific documentation or release notes as well.

If the selected implementation does not support a required protocol or feature, mark it `BLOCKED` or propose an alternative implementation/test approach for owner review. Do not silently substitute a different protocol, contract type or tool.

For .NET/C#, evaluate PactNet against the current official documentation and feature-support matrix at planning time. Do not hard-code a PactNet package version in this skill. In particular, verify asynchronous message support, specification compatibility and any limitations relevant to the project. Do not assume every Pact implementation supports synchronous messaging, plugins or every specification feature. Treat old or undated documentation as uncertainty to resolve, not as evidence of current package compatibility.

### Phase 5 — Design HTTP Pact scenarios

For each selected HTTP consumer-provider integration:

#### Consumer-side plan

- Locate the consumer's API client/adapter and the code paths that invoke it.
- Exercise the real client/adapter against Pact's mock provider; do not mock away the HTTP boundary whose request construction and response interpretation the contract is meant to check.
- Keep Pact tests close to the boundary responsible for HTTP interaction construction and response interpretation.
- Specify a human-readable interaction description that captures consumer intent.
- Define only required method, path, query, headers and request body expectations.
- Define response status, relevant headers and only the response fields/semantics the consumer uses.
- Select matchers field by field. Use exact matching where exact values matter to the consumer; use type/regex/date/array matchers where values legitimately vary and only the constraint matters.
- Identify consumer error-handling branches that require a contract scenario (for example a specific 404/409/429/5xx behavior) based on actual client behavior.
- Identify deterministic test fixtures and isolation requirements.
- Identify the generated Pact artifact path and publication step as proposals, not executed actions. Check the selected implementation's file-generation and aggregation behavior before proposing cleanup: do not require a blanket deletion of Pact files before every run. If cleanup is needed, scope it to known generated outputs and account for parallel tests and shared directories.

Avoid brittle contracts that assert irrelevant provider fields or implementation details. Prefer the loosest matching that still detects a consumer-breaking change. Do not use Pact as a broad substitute for consumer functional tests or UI tests.

#### Provider verification plan

- Identify the provider application and local test host/startup path.
- Define provider states as deterministic preconditions for each interaction. State setup must be repeatable, isolated and cleaned up.
- Identify the provider state handler/setup mechanism supported by the selected Pact implementation.
- Map every consumer `given` state in scope to the corresponding provider-state setup and document how state is reset or isolated between verifications.
- Run verification against a locally running provider instance in CI or a local test process, not a shared deployed environment.
- Stub external dependencies only where appropriate; a lightweight local database may be used when it gives useful verification without undue cost. If a data layer is stubbed, do not bypass the layer that parses, extracts or validates the request under test.
- Preserve real routing, middleware, serialization, authorization behavior where it is part of the contract. Document any deliberate test-mode substitution.
- Identify how verification results will be published/shared, if a broker or result store is used.

Do not propose provider states that depend on production data, real customer identifiers, external network availability or non-deterministic state.

### Phase 6 — Design asynchronous message Pact scenarios

Treat each consumer-provider message relationship explicitly.

#### Consumer message plan (receiver/handler)

- Identify the receiving application, message handler and deserialization boundary.
- Define the message description/type and metadata the consumer requires.
- Define payload expectations based on fields the consumer actually reads, transforms or uses for branching.
- Identify message-handler behavior covered by the test and deterministic test fixtures.
- Identify how the Pact implementation supplies the message to the handler or adapter.
- Keep transport/broker dependencies out of a message Pact unless the selected Pact implementation explicitly supports and requires a documented plugin for a different interaction type.

#### Provider message plan (producer/publisher)

- Identify the code path that creates and serializes the message.
- Define provider states that deterministically create the source condition required to emit the message.
- Specify expected message content and metadata, with appropriate matching rules.
- Identify how the selected Pact implementation invokes or obtains the produced message for verification.
- Identify how production serialization and metadata generation are included in the verification path.

#### Separate broker/integration validation

Create a separate integration/resilience test recommendation for transport semantics that Pact message tests do not establish, where relevant:

- Actual broker connectivity and authentication.
- Queue/topic/subscription/routing configuration.
- Delivery, acknowledgement and settlement behavior.
- At-least-once delivery, duplicate handling and idempotency.
- Ordering, sessions, partitions or consumer groups.
- Retry policies, poison messages, dead-letter queues and replay.
- Backpressure, concurrency, lock/lease renewal and throughput.
- Trace/correlation propagation and operational monitoring.

Do not represent those as Pact assertions when they are not part of the message content/metadata contract.

### Phase 7 — Define the test portfolio and avoid duplication

For every candidate, identify the correct test layer:

| Test layer | Purpose | Pact role |
|---|---|---|
| Consumer unit/adapter test | Verify consumer request construction or message handling assumptions | Primary location for consumer Pact tests |
| Provider Pact verification | Verify provider behavior satisfies published consumer interactions | Primary provider-side Pact check |
| Provider unit/functional test | Verify provider business rules and internal behavior | Complementary; not replaced by Pact |
| Schema/specification validation | Verify OpenAPI/AsyncAPI/JSON Schema or event schema conformance | Complementary; not a consumer Pact by itself |
| Broker integration test | Verify real transport, routing, settlement and delivery semantics | Separate from message Pact |
| End-to-end test | Verify a small number of critical deployed flows | Complementary; keep count focused |
| Performance/resilience/security test | Verify non-functional and operational properties | Separate specialized validation |

Identify existing test coverage before recommending new tests. Reuse suitable fixtures and test infrastructure. Avoid duplicating the same behavior across Pact, integration and end-to-end suites without a clear distinct failure mode.

### Phase 8 — Plan Pact Broker and CI/CD adoption (optional)

First inspect whether the organization already has a Pact Broker, PactFlow or another contract publication mechanism. Do not assume a broker is available or authorized.

Provide one of two strategies:

**A. No broker / early adoption**

- Generate pact files through consumer tests.
- Share versioned build artifacts through an approved artifact mechanism.
- Trigger or schedule provider verification against the exact artifact.
- Store verification evidence with consumer/provider versions.
- Document that deployment compatibility coordination and discoverability require additional tooling/process; do not claim this is equivalent to a broker's matrix and webhooks.

**B. Pact Broker-based workflow**

- Publish consumer pacts with a reproducible consumer application version and branch.
- Trigger or schedule provider verification when relevant pacts change.
- Publish provider verification results with the provider version/branch.
- Record deployments/releases into named environments where supported.
- Add a `can-i-deploy` check before deployment, targeting the actual environment and relevant application version selectors.
- Document branch, environment, version, webhook, pending/WIP pact and failure-handling conventions as applicable.
- Keep broker URLs/tokens in approved secret storage; never write secret values into plans.

A broker improves contract sharing, verification visibility and deployment compatibility decisions. It is optional for local contract generation and verification, but coordination becomes more manual without it. Do not describe `can-i-deploy` as a replacement for all release gates, integration tests, operational checks or human approval.

### Phase 9 — Generate independent implementation plans

Generate plans only for the interactions and workstreams justified by evidence. Plans must be self-contained and executable later by a different AI agent.

A typical interaction may produce:

1. Consumer implementation plan.
2. Provider verification plan.
3. Broker/CI integration plan, if needed.
4. Separate broker integration/resilience test plan for asynchronous transport, if needed.

Do not create empty plans for inaccessible repositories or unsupported interactions. Record the blocker in the index and create a plan only for the side that can be responsibly specified.

Each plan must include:

- Unique plan ID and interaction/contract IDs.
- Human-readable objective and scope.
- Consumer and provider names, roles, repository URLs/paths and pinned source revisions when known.
- Protocol and interaction type (HTTP or asynchronous message).
- Evidence IDs, source locations, dependency-edge IDs and contract-inventory references.
- Prerequisites, assumptions, unknowns and decisions required.
- Exact implementation project/test project paths only when discovered; otherwise mark `TO_BE_DISCOVERED`.
- Suggested test class/file location only when supported by repository conventions; otherwise label it as a proposed location.
- Pact library and feature compatibility evidence, not guessed package versions.
- Detailed task sequence with IDs, dependencies, owner/side, status and validation evidence.
- Consumer interactions/matchers or message content/metadata expectations.
- Provider states and deterministic test data requirements.
- Commands only when discovered from project/CI files or verified for the selected tool; otherwise mark them as examples requiring confirmation.
- CI publication/verification/deployment compatibility steps, if in scope.
- Acceptance criteria, cleanup and safe rollback/revert guidance for future implementation.
- Explicit statement that no code or tests have been implemented during planning.

A second agent must not need the original conversation to understand the task. It must be able to resolve all referenced evidence and know which details remain unknown.

### Phase 10 — Quality review and final report

Before completing, check all relevant quality gates in Section 10. Update the plan index so every plan is marked `READY_FOR_REVIEW`, `PARTIAL`, `BLOCKED` or `NOT_RECOMMENDED`.

Summarize:

- Number of candidate interactions discovered, selected, excluded and unresolved.
- Consumer/provider repository access and evidence quality.
- HTTP and asynchronous message coverage separately.
- Pact implementation capabilities verified and unavailable features.
- Planned consumer tests, provider verifications and separate integration tests.
- Broker/CI/CD adoption recommendation and assumptions.
- Main risks, blockers, owner decisions and next steps.
- Explicit confirmation that only planning artifacts were created and no Pact test implementation was performed.

## 7. Recommended output structure

Use the supporting guidance in `references/decision-guide.md` when selecting scenarios and `references/plan-templates.md` when creating plan artifacts. The current authoritative sources and their planning implications are listed in `references/authoritative-guidance.md`; re-check them at execution time.

Use existing repository conventions where present. If durable output is requested or required by the repository, use a structure similar to:

```text
docs/
└── contract-testing/
    ├── README.md
    ├── 00-scope-and-evidence.md
    ├── 01-consumer-provider-matrix.yaml
    ├── 02-interaction-catalog.yaml
    ├── 03-plan-index.yaml
    ├── plans/
    │   ├── http/
    │   │   ├── <consumer>-to-<provider>-consumer-plan.md
    │   │   └── <consumer>-to-<provider>-provider-plan.md
    │   ├── messages/
    │   │   ├── <consumer>-consumes-from-<producer>-consumer-plan.md
    │   │   └── <producer>-message-provider-plan.md
    │   ├── broker-and-ci/
    │   │   └── pact-publication-and-deployment-gates.md
    │   └── complementary-tests/
    │       └── broker-integration-and-resilience.md
    └── references-used.md
```

Use only files relevant to the scope. Do not create an empty directory tree just to match this example. Do not overwrite existing files without reading and preserving their useful content.

### Consumer-provider matrix

Use the fields and YAML example in `references/plan-templates.md`. Include evidence, confidence, Pact candidacy, priority rationale and related plan IDs; use explicit `null` or empty lists for unknown values rather than inventing facts.

## 8. Progress and plan status conventions

If multiple plans are generated, maintain one plan index as the source of truth. Use these statuses:

- `NOT_STARTED` — plan not yet drafted.
- `IN_PROGRESS` — agent is drafting/reviewing the plan.
- `READY_FOR_REVIEW` — evidence-backed plan is complete and awaits human review.
- `PARTIAL` — some plan sections are supported, but missing access/evidence prevents full readiness.
- `BLOCKED` — required capability, owner decision, evidence or repository access is unavailable.
- `NOT_RECOMMENDED` — Pact is not suitable for this interaction; a different test type is recommended.

Do not use `DONE`, `PASSED` or `IMPLEMENTED` for planning tasks. No test has passed merely because a plan was written.

## 9. Safety, privacy and change controls

- Inspect working-tree state before creating planning files; preserve user changes.
- Read-only inspection is the default. Create only the explicitly requested planning artifacts.
- Never edit application source, test source, OpenAPI/AsyncAPI schemas, message schemas, package manifests, lock files, CI/CD pipelines, deployment descriptors or infrastructure.
- Never install packages, run a broker, publish Pact files, trigger CI, or modify broker state as part of this skill.
- Never invoke production endpoints or publish real customer messages to discover contracts.
- Do not include access tokens, API keys, broker credentials, connection strings, customer payloads or personal data in examples, fixtures or plans.
- Use synthetic identifiers and sanitized sample data. Use placeholders for secret configuration references.
- Do not create provider states that require production data or irreversible side effects.
- Do not assume a consumer can be changed by the provider team or vice versa. Preserve repository and team ownership boundaries.
- Do not label a contract as backward compatible or safe to deploy without supporting compatibility and verification evidence.
- Do not invent package versions, project paths, commands, test names, ownership, runtime observations or successful results.
- If the agent lacks access to a repository, broker, runtime telemetry or build tool, state the limitation and produce only the supported partial plan.

## 10. Quality gates

A plan is `READY_FOR_REVIEW` only when all applicable criteria are satisfied:

- Consumer and provider roles are correctly identified for the protocol.
- Every interaction is tied to traceable dependency and/or source evidence; confidence and unknowns are explicit.
- Consumer-side source behavior justifies the selected request, response, message or metadata expectations.
- Pact scenarios are minimal and protect real consumer breakage, not provider-only logic or theoretical permutations.
- HTTP and message interactions are not conflated.
- Message Pact validation is distinguished from real broker transport, delivery, ordering and retry behavior.
- The selected Pact implementation's protocol and feature support was checked against current official documentation and the selected project stack.
- Consumer Pact tests exercise the real client/adapter or message-handler boundary; provider setup, fixtures and dependency isolation are technically plausible and evidence-backed.
- Every provider state referenced by a consumer interaction maps to a concrete, deterministic provider setup mechanism.
- Existing tests and planned tests are distinguished; no duplicated coverage is proposed without rationale.
- Commands, package versions, project paths and CI steps are verified or explicitly marked as requiring confirmation.
- Pact artifact generation and cleanup behavior is based on the selected implementation; no blanket or unsafe cleanup is prescribed.
- Broker use is grounded in existing infrastructure or presented as an optional recommendation; secrets are not included.
- Each generated plan is independently executable by a different agent.
- Acceptance criteria describe observable test outcomes, not vague completion statements.
- Where feasible, acceptance checks show that changing a consumer-required value fails verification while adding an unused provider response field does not; these are planned checks, not claims of execution.
- No source code, tests, schemas, package files, CI/CD, broker or production systems were modified.
- The report clearly states that the work is planning only.

If one or more criteria are not met, use `PARTIAL` or `BLOCKED`, explain why, and list the evidence or decision needed to proceed.

## 11. Decision rules

- If a real consumer-provider relationship cannot be established, do not create a definitive Pact plan. Record the candidate as `NEEDS_EVIDENCE`.
- If an endpoint has no identified consumer, recommend specification/provider conformance or other suitable tests rather than inventing a Pact consumer.
- If a message receiver is the consumer and publisher is the provider, preserve that Pact role mapping even if a dependency diagram describes direction differently.
- If the desired assurance concerns broker delivery or infrastructure behavior, recommend broker integration/resilience tests separately.
- If Pact implementation support is missing for the required language/protocol/feature, mark the plan `BLOCKED` or recommend an alternative after review.
- If the consumer or provider repository is inaccessible, produce only the supported side's plan and identify the remaining dependency.
- If existing pacts already cover the interaction, assess freshness, consumer usage and provider verification status before recommending duplicate tests.
- Do not require Pact-file deletion before every run. Determine the selected implementation's artifact generation, aggregation and parallel-test behavior; if cleanup is necessary, limit it to confirmed generated outputs.
- Stub provider dependencies only as appropriate. A lightweight local database may be used when useful; when stubbing a data layer, retain request parsing, extraction and validation in the verification path.
- For a Broker workflow, run `can-i-deploy` before the target deployment and record a deployment only after it succeeds; treat these as proposed steps until verified against team conventions.
- If no Pact interaction is justified, say so. A useful analysis may conclude that Pact is not appropriate.
- Prefer the smallest useful contract portfolio that protects real consumer expectations and enables independent delivery.

## 12. Authoritative references

The source list and planning implications are maintained in `references/authoritative-guidance.md`. Re-check the relevant Pact implementation, Broker and specification documentation at execution time; a recorded access date is not evidence that the upstream page or package documentation is current.
