---
name: dependency-mapping
description: Builds evidence-backed upstream and downstream maps for any Web API or microservice in a distributed system, including consumers, contracts, runtime behavior, failure modes, change impact, and risk-based tests. Use for service onboarding, architecture discovery, API or integration changes, refactoring, and regression planning.
---

# Distributed Service Dependency Mapping

## When to use
- A team member needs to understand a Web API or microservice and its role in a distributed system.
- Planning a feature, incident response, API/contract change, dependency addition or removal, or refactor.
- Identifying consumers, integrations, failure propagation, test seams, or change blast radius.
- Existing architecture documentation is missing, stale, or not backed by evidence.

This skill is language-, framework-, cloud-, and broker-agnostic. Adapt discovery to the repository; do not assume a particular stack, architecture pattern, deployment platform, or tool.

## Operating principles

- **Evidence before inference.** Every dependency edge and material claim needs a source. Separate static evidence, runtime observation, owner statements, and hypotheses.
- **Absence of evidence is not evidence of absence.** A code search with no match or an empty telemetry window never proves there are no consumers or dependencies.
- **Scope every conclusion.** State the services, repositories, environments, time windows, and sources inspected. Mark the map partial when access or coverage is limited.
- **Keep direction unambiguous.** "Upstream" means callers/consumers that depend on the focal service. "Downstream" means services, stores, brokers, or external systems the focal service calls or publishes to.
- **Model behavior, not just boxes.** Capture operations, contracts, data ownership, sync/async semantics, failure handling, and critical paths.
- **Do not modify application code.** Create or update architecture analysis artifacts only. A change-specific roadmap is a plan, not authorization to implement it.
- **Portable for people and agents.** Use version-controlled Markdown and Mermaid; do not require proprietary graph tools or a particular IDE. Use available code intelligence first, then repository-native search and inspection.

## Workflow

### Choose the analysis depth

Match the work to the request; do not run the deepest workflow by default:

- **Focused discovery:** Answer an onboarding or architecture question with a scoped service summary, the relevant dependency edges, evidence, and unknowns.
- **Service map:** Build a broader inventory of the focal service's interfaces, dependencies, important flows, contracts, and test coverage. This is the default when the user asks to map a service.
- **Change-impact review:** Given a specific proposed change, trace the affected interfaces, consumers, dependencies, risks, tests, and rollout considerations. Do not invent a change or treat the review as implementation authorization.

Use the repository's existing conventions and available evidence. Include diagrams, telemetry analysis, coupling metrics, and detailed test matrices only when they help answer the request. If the focal service or boundary is materially ambiguous, ask which to use; otherwise state reasonable scope assumptions and proceed.

### 1. Set the scope and discover the service

Identify the focal service from the user's request. If the repository contains multiple plausible services and the target cannot be established from context, ask which service and boundary to map. Do not silently map the whole repository as if it were one deployable service.

Inspect enough material to identify the service boundary and its purpose:

- Repository and service documentation, directory structure, project/build manifests, entry points, deployment descriptors, and configuration schemas.
- Public interfaces: HTTP routes and verbs, gRPC/protobuf services, GraphQL schemas, event/message handlers, scheduled jobs, and externally invoked functions, as applicable.
- Business use cases and main flows, traced from entry point through application logic to persistence or outbound integrations.
- Tests and contract/schema artifacts, such as OpenAPI, AsyncAPI, Protobuf, Avro, JSON Schema, consumer/provider contracts, and representative fixtures.
- Ownership, SLOs, security classifications, and operational runbooks when available.

Record the service name, repository/path, deployable boundary, languages/frameworks, entry points, environments, and discovery date. Mark any item that cannot be determined as unknown.

### 2. Build the static dependency inventory

- **Incoming interfaces:** enumerate operations, message subscriptions, callbacks, and scheduled/background entry points. Locate route/handler registration, not just controller or handler declarations.
- **Outgoing calls:** find HTTP/gRPC/GraphQL clients, SDK clients, RPC, database/cache/search access, file/object storage, identity and authorization providers, secrets/configuration sources, and external SaaS integrations.
- **Asynchronous paths:** trace publish, consume, reply, and dead-letter flows. Record broker namespace and logical queue/topic/subscription where known; distinguish a broker from its producers and consumers.
- **Internal coupling:** map service-to-service and package/module boundaries that affect the focal service. Count or characterize coupling only when the boundary and method are meaningful; imports alone are not runtime dependencies.
- **Dynamic wiring:** inspect dependency injection, service discovery, environment/config-based endpoints, plugin loading, reflection, code generation, proxies, sidecars, and deployment-time bindings.

Use the repository's actual language and framework conventions rather than relying on a fixed list of symbol names. Follow a dependency from declaration/registration to the call site and configuration source wherever possible. Classify each candidate as direct or transitive and synchronous or asynchronous. Do not mistake a package reference, shared library, test mock, or generated client for a live network dependency without corroborating evidence.

When useful and supported, report direct fan-in (known callers) and fan-out (known dependencies) for the stated service boundary. Define the node and edge types counted, which systems were in scope, and which evidence supports the counts. Count distinct external components with supported direct relationships; do not count package references, internal modules, or transitive paths as runtime service dependencies. For asynchronous paths, distinguish the publisher, broker, and subscriber and show only relationships supported by evidence. Treat counts from incomplete discovery as a known minimum, not a complete total. Afferent/efferent coupling or centrality measures are optional; do not compare incomplete graphs or use counts alone as a measure of service importance.

### 3. Add runtime evidence when safely available

Use only authorized, read-only telemetry, traces, logs, service maps, gateway/broker metrics, or deployment evidence. Do not access production systems, query sensitive data, or infer caller identities from personal data without explicit authorization.

For each source, state its environment, observed time range, query or view, known sampling/retention limits, and coverage gaps. Prefer stable service identities and operation names; avoid copying secrets, tokens, payloads, or unnecessary personal data into the report.

- **Downstream observations:** outbound calls grouped by destination and operation; include failures, latency distribution, volume, and whether calls are sync or async when the data supports it.
- **Upstream observations:** inbound requests/messages grouped by known service or consumer identity, operation, and volume. Do not infer identity from client IP or user-agent alone.
- **Cross-check evidence:** compare observed edges with code/configuration and owner knowledge. Note configured-but-not-observed dependencies separately from observed-but-not-located dependencies.
- **Bounded observation:** explicitly state the period and traffic represented. Account for rare, seasonal, failover, batch, and feature-flagged paths where relevant.

If runtime evidence is unavailable, state that consumer identity, production traffic, frequency, and runtime health are unverified. Do not label static searches as runtime confirmation.

### 4. Classify evidence and dependency edges

Keep **evidence type** separate from **relationship status**. Evidence type says where a claim came from; status says how well the evidence establishes the claim.

| Evidence type | Meaning |
|---|---|
| **Static** | Source code or project metadata shows a reference, implementation, or registration. State which; a reference alone does not establish a live integration. |
| **Configuration/deployment** | Configuration, infrastructure, or deployment evidence declares a binding or endpoint. This does not by itself prove the path is active or receiving traffic. |
| **Contract/test** | A schema, API specification, or test documents an interface or expectation. This does not by itself establish a deployed consumer or runtime call. |
| **Runtime observed** | Telemetry or operational evidence shows a relationship in a stated environment and time window. It does not prove complete coverage. |
| **Owner confirmed** | An accountable owner or attributable source confirms the relationship. Record the source and date where appropriate. |

Use these relationship statuses:

| Status | Meaning |
|---|---|
| **Corroborated** | Independent evidence sources agree on the relationship and its role. Name the sources; runtime evidence is not required if other independent sources corroborate it. |
| **Supported** | Direct evidence supports the relationship, but it is not independently corroborated or its runtime use is unverified. |
| **Inferred** | Indirect evidence suggests a relationship. Explain the reasoning and what would confirm it; do not present it as established fact. |
| **Unknown** | Available evidence cannot establish the relationship, consumer, behavior, or owner. State what is missing. |
| **Conflicted** | Sources disagree. Preserve the competing claims and identify how to resolve them. |

An edge may have multiple evidence types and one relationship status. Do not use “verified” as a catch-all for declared, deployed, and observed behavior.

Give each edge a stable ID (for example `D-01`) and record:

| Field | What to capture |
|---|---|
| From -> To | Direction, with the focal service made clear |
| Role | Caller/consumer, API provider, data store, broker, identity, configuration, external provider, or other role |
| Interface | Operation, route, topic/queue, table/schema, SDK, or logical capability |
| Protocol and mode | HTTP, gRPC, SQL, event, file, etc.; synchronous/asynchronous; push/pull |
| Data and contract | Data owned/exchanged, schema/version, compatibility expectations, and sensitivity if known |
| Evidence source | File and symbol/line, configuration key (never its secret value), contract/test, deployment resource, telemetry query/span, or owner-confirmation source; use stable evidence IDs if they improve cross-references |
| Evidence type, relationship status, and scope | Applicable labels above, environment, observation period, and limitations |
| Behavior and criticality | Volume/latency when known, timeout/retry/circuit-breaker/fallback, ordering, idempotency, consistency, SLO, and failure impact |
| Change concerns | Consumers/producers, compatibility, security, capacity, migrations, rollout, and tests to consider |

Use absolute or repository-relative file paths with line/symbol references when supported. Keep evidence concise and reproducible. If line numbers are unavailable, cite the file and symbol/config key. Never expose secret values.

### 5. Explain the service's function and critical flows

Summarize what the API or service does using evidence from routes, handlers, domain/application services, and tests. Do not invent business intent from a class name.

For each important operation or flow, show:

- Trigger and caller/consumer, if known.
- Main processing steps and data transformations.
- Dependencies touched and their order.
- Response, emitted event, or side effect.
- Authorization/identity boundary and data ownership where relevant.
- Error, retry, timeout, compensation, and partial-failure behavior.
- Relevant tests and operational signals.

When diagrams materially help answer the request, provide a Mermaid context/dependency diagram and sequence/flow diagrams for the most consequential flows. Use stable edge IDs that link to the dependency table. Include only supported edges; label inferred relationships explicitly or keep them outside the diagram. State when the diagram is partial. Prefer a small number of readable diagrams over a crowded "everything" graph.

### 6. Assess consumers, contracts, and change impact

For a service map or change-impact review, create an operation-level consumer inventory within the stated scope. For focused discovery, include only relevant consumers. Include first-party and third-party consumers only when there is evidence; include consumer identity evidence status and observation window. For unknown consumers, explain the search/telemetry limitation rather than presenting an empty list as proof.

For each exposed operation or message contract, capture:

- Method/route or message name, version, auth requirements, and owner if known.
- Request/response or message schema and compatibility rules.
- Known consumers and fields/semantics they rely on, with evidence.
- Contract, integration, or end-to-end tests that cover the boundary.
- For a specific requested change, the affected consumers, compatibility risks, and safe rollout needs.

Assess risk against the **specific proposed change**, not the interface in the abstract. Use **Low**, **Medium**, **High**, or **Unknown**, explain the evidence and assumptions, and list validation needed. Unknown consumers or unverified compatibility make a potentially breaking change **Unknown** (or **High** when a concrete impact is evidenced); they do not prove that every possible change is unsafe. Do not call a change safe merely because no consumers were found or because contract tests exist. Do not prescribe a single contract-testing framework; use the repository's existing conventions and protocol. If no change is specified, report compatibility constraints and unknowns without assigning a generic “safe to change” verdict.

### 7. Derive a risk-based test and quality plan

Map important behaviors and dependency boundaries to focused tests. Optimize for risk and diagnostic value, not raw test count.

Consider:

- **Unit tests:** domain behavior and transformations with explicit ports/adapters; no claim that mocks validate a real contract.
- **Characterization tests:** for poorly understood legacy behavior, capture current behavior at stable seams before refactoring; distinguish these tests from an approved target-state specification.
- **Contract tests:** provider/consumer expectations, schema compatibility, error semantics, auth expectations, and versioning.
- **Integration tests:** real framework wiring and dependency semantics using suitable local/test instances, containers, emulators, or isolated test environments.
- **End-to-end tests:** a small number of critical user/service flows across actual boundaries.
- **Resilience tests:** timeout, retry budget, circuit breaker, rate limit, duplicate delivery, ordering, dead-letter, partial failure, and recovery where applicable.
- **Performance/scalability tests:** representative request and dependency fan-out, payload size, concurrency, throughput, tail latency, saturation, connection pools, backpressure, and downstream quotas. Record workload assumptions and success thresholds; do not invent targets.
- **Security/data tests:** authorization boundaries, tenant isolation, sensitive data propagation, secret handling, and schema validation.

When the user requests a test plan or a matrix materially improves the analysis, produce a test matrix with scenario, dependency/contract edge ID, test layer, expected behavior, existing coverage/evidence, gap, priority, and measurable pass criteria where known. Distinguish tests that exist from tests recommended. Prioritize high-criticality edges, uncertain consumers, high fan-out, data-loss risk, and failure amplification.

### 8. Recommend actions and (when requested) produce a change roadmap

Summarize the highest-value risks and unknowns, ordered by evidence-backed impact and uncertainty. Consider:

- Unowned or undocumented interfaces and dependencies.
- Consumer visibility and contract coverage gaps.
- Single points of failure, hidden synchronous chains, excessive fan-out, and retry amplification.
- Data consistency, ownership, schema evolution, replay/idempotency, and migration concerns.
- Security/trust boundaries, identity, sensitive-data flows, and secret/configuration ownership.
- Operational visibility, SLO/alert coverage, capacity, and recovery.

When useful and supported by the evidence, report fan-in/fan-out or coupling measures with definitions, boundary, and evidence. For service-level counts, define:

- **Afferent coupling (`Ca`)**: distinct external components with supported direct incoming relationships to the focal service.
- **Efferent coupling (`Ce`)**: distinct external components with supported direct outgoing relationships from the focal service.
- **Instability (`I`)**, if useful: `Ce / (Ca + Ce)`. If both counts are zero, report it as undefined, not zero.

State that incomplete discovery makes counts lower bounds; separate different relationship kinds rather than silently combining them. Do not infer business criticality or recommend an architectural redesign from these metrics alone.

If the user requests a specific add/update/remove/change plan, add a dependency-impact roadmap with task, rationale, prerequisites, owner/decision needed, tests, rollout/rollback, and status. Mark items **Proposed** unless execution is explicitly authorized. For a dependency removal, explicitly verify traffic drain, consumers, data retention/migration, and rollback before recommending shutdown. For an addition/update, include contract, security, failure, capacity, observability, and rollout decisions. This skill never edits source code.

## Deliverables

Respond in the form best suited to the request. If the user asks for a durable map/report, or the repository's established workflow calls for one, use its existing architecture documentation convention. Otherwise provide a concise answer in the response rather than creating files by default. If no convention exists and a durable artifact is requested, a focused map per service may use:

- One focused map per service: `docs/architecture/dependencies/<service-slug>.md`.
- For several mapped services, add an index only when it improves navigation or the user requests one.
- Do not overwrite or replace existing architecture documents without checking their contents and preserving unrelated information.

For a service map, cover the applicable core topics:

1. **Summary and scope:** service purpose, boundary, entry points, environments, inspection date, sources, and coverage limitations.
2. **Dependency inventory:** relevant upstream and downstream relationships, with direction, evidence, and unknowns.
3. **Functionality and critical flows:** evidence-based operation descriptions; add Mermaid diagrams when they materially clarify the map.
4. **Contracts and change impact:** include detailed compatibility analysis when relevant to the request.
5. **Risks, recommendations, and test notes:** distinguish existing coverage from proposed validation.
6. **Evidence index:** edge IDs linked to precise repository, contract, telemetry, deployment, or owner evidence when useful.

Add these topics when they are relevant and supported:
- Detailed upstream consumer inventory and downstream dependency inventory.
- Internal/module relationships and asynchronous producer-broker-consumer paths.
- Risk-based test matrix with existing tests clearly separated from recommendations.
- Coupling metrics, only with a defined boundary, formula, evidence, and limitations.
- Change roadmap, only when requested; proposed work is not completed work.

Keep the artifact useful to a new engineer: define acronyms, explain why the service matters using evidence, and surface the next questions/links to investigate.

## Quality gates

Before reporting results, verify the applicable items below and state whether coverage is **complete for the stated scope** or **partial**:

- Every shown dependency edge has an ID, direction, evidence type and relationship status, and traceable evidence.
- Static, configuration/deployment, contract/test, runtime, and owner-provided evidence are distinguishable; relevant dates, environments, and limitations are stated.
- Any diagrams match the evidence and tables and do not imply unverified edges.
- Consumer absence is never inferred from an empty search or short telemetry window.
- Service purpose and behavior are supported by code, contracts, tests, or explicit owner evidence.
- Critical synchronous and asynchronous paths, data/contracts, failure semantics, and relevant test seams are covered or explicitly marked unknown.
- The report does not include credentials, tokens, sensitive payloads, or unnecessary personal data.
- No source code or deployment configuration was changed.
- Recommendations, proposed tests, and change-risk conclusions are not presented as completed, approved, or passing work.

## Rules

- Never invent a dependency, consumer, owner, SLA, traffic level, schema, or business purpose.
- Do not equate static references with active runtime traffic or observed traffic with complete dependency coverage.
- Do not overstate completeness, criticality, or a numeric coupling/risk score. If metrics are used, define their formula, scope, and evidence.
- Do not imply zero downtime, safe removal, or full consumer coverage from a checklist, a quiet telemetry window, or incomplete discovery.
- Do not infer a named architecture pattern solely from familiar class names. Describe observed structure and label interpretations.
- Flag reflection, dynamic configuration, service discovery, gateways, proxies, shared credentials, and generated code when they limit static discovery.
- Do not recommend removing a dependency or changing a contract solely because no usage was found.
- Do not modify source code, tests, infrastructure, production configuration, or live systems.
- Do not silently mark recommendations as approved, tasks as complete, or tests as passing.
