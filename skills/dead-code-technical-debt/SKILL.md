---
name: dead-code-technical-debt
description: Performs evidence-led, language-agnostic, read-only analysis of dead-code candidates and technical debt. Maps reachability roots, behavioral hotspots, temporal and structural coupling, seams, and produces prioritized remediation and validation roadmaps without changing application code.
license: MIT
metadata:
  author: Copilot
  category: code-health
  related: dependency-mapping
---

# Dead Code and Technical Debt Analysis

> “A candidate is not proof. The purpose is to reduce the cost and risk of future change by making hidden liabilities visible and safe to address.”

## Purpose

Help engineers, architects, QA, and AI agents determine:

1. Which code appears unused or unreachable, and how much reachability evidence exists.
2. Where maintainability, delivery, reliability, or operational cost is accumulating.
3. Which findings deserve attention first and why.
4. How to reduce risk incrementally with characterization tests, seams, rollout, and rollback.

This skill is analysis-only. It never deletes or edits code, changes tests or dependencies, runs migrations, modifies infrastructure, or accesses live systems without explicit authorization. A recommendation is not authorization to implement it.

Use the repository's dependency-mapping skill for broader distributed service maps. For exhaustive test-coverage analysis or exploitability review, use an appropriate specialist workflow if available. This skill may identify maintenance follow-ups but must not claim security clearance.

## Operating principles

- **Absence of evidence is not evidence of absence.** A missed search, missing test, stale commit, or short runtime window does not prove dead code.
- **Map roots before pruning.** Public APIs, reflection, DI, conventions, serialization, plugins, generated code, configuration, and external consumers can hide reachability.
- **Separate dead code from debt.** Reachability is distinct from maintainability cost. One does not prove the other.
- **Triangulate evidence.** Prefer static structure, history, tests, runtime/operational data, and owner evidence when available. State when no source exists.
- **Behavior beats structure alone.** Churn, complexity, temporal coupling, defects, and change amplification are stronger together than any single metric.
- **Observation is not interpretation.** Separate directly evidenced facts, likely impacts, root-cause hypotheses, and unknowns.
- **No blame or false precision.** Report aggregate knowledge risks, not individual performance. Do not invent scores, costs, owners, failures, or test results.
- **Preserve behavior until explicitly approved.** Recommend characterization and incremental validation instead of broad rewrites.

## Safety and prerequisites

1. Preserve the existing working tree and repository state; do not reset, clean, checkout, stash, or revert unrelated work.
2. Inspect repository guidance and build/test scripts before running commands.
3. Run only installed, inspected, read-only, non-destructive tools and repository-provided scripts.
4. Do not install tools or dependencies, contact production, use live credentials, or process sensitive payloads unless explicitly authorized.
5. Do not copy secrets, tokens, connection strings, customer data, personal data, or raw operational records into reports.
6. If critical scope or evidence is unavailable, report `PARTIALLY_COMPLETED` or `BLOCKED` rather than guessing.

## Workflow

### 1. Establish scope and baseline

Record:

- Repository name/path, branch, commit/revision, analysis date, and working-tree caveat.
- Deployable units, packages, modules, directories, and generated-code boundaries.
- Languages, frameworks, build/test systems, and tools actually executed.
- Git, coverage, runtime, incident, pipeline, and owner-evidence windows.
- Exclusions, permissions, unavailable data, and confidence limitations.

If multiple unrelated deployables are present and the target is materially ambiguous, ask a concise scope question. Otherwise state a bounded scope and proceed.

Create or update the following artifacts only when the user requests a durable report or repository conventions require them:

- `docs/analysis/dead-code-technical-debt/<scope-slug>/PROGRESS.md`
- `report.md`
- `findings.json`
- `evidence-index.md`

Follow existing repository analysis conventions when present. Never overwrite unrelated report history blindly. For focused discovery without a durable-artifact request or repository requirement, provide the scoped findings in the response and do not create files by default.

### 2. Map execution roots and reachability

Before declaring candidates, inventory:

- Process entry points and startup/bootstrap code.
- Routes, controllers, RPC/GraphQL handlers, CLI commands, UI callbacks, jobs, timers, and message consumers.
- DI/container registrations, middleware, filters, plugins, lifecycle hooks, and convention-based discovery.
- Reflection, dynamic loading, decorators/attributes, generated registration, scripting, and source generators.
- Public and exported APIs, SDK/package surfaces, database jobs, migrations, seeders, templates, and operational scripts.
- Serialization, ORM mappings, persisted names, routing keys, event names, configuration keys, feature flags, and file/path conventions.
- Platform, tenant, environment, permission, schedule, and backward-compatibility conditions.
- Test discovery, fixtures, test-only helpers, and stale or unselected tests.

For each root family record `INSPECTED`, `PARTIALLY_INSPECTED`, `NOT_INSPECTED`, or `NOT_APPLICABLE`. Public or external surfaces may not be declared dead solely because there are no in-repository callers.

### 3. Discover and classify dead-code candidates

Use language-aware evidence first: compiler/build diagnostics, LSP/symbol indexes, call graphs, framework registries, static analyzers, and dependency graphs. Plain text search is only a discovery lead.

Consider private/internal members, unreachable branches, obsolete implementations, duplicate paths, unused dependencies/configuration/routes/scripts/tests, compatibility layers, migrations, and generated artifacts.

Use exactly these classifications:

| Classification | Meaning | Typical next step |
|---|---|---|
| `OBSERVED_USED` | Direct call, registration, execution, test, or runtime evidence proves use in scope. | Do not classify as dead. |
| `CONDITIONALLY_REACHABLE` | A flag, environment, tenant, platform, schedule, permission, or version controls reachability. | Confirm owner and supported conditions. |
| `PUBLIC_OR_EXTERNAL_SURFACE` | Consumers, packages, plugins, clients, scripts, contracts, or systems may exist outside scope. | Obtain consumer/contract evidence. |
| `STATIC_UNREFERENCED_CANDIDATE` | No static reference was found, but dynamic/generated/runtime/external use remains possible. | Gather evidence; removal is not approved. |
| `HIGH_CONFIDENCE_UNREACHABLE_IN_SCOPE` | Complete inspected reachability found no path and relevant roots were checked under stated closed-world assumptions. | Owner review and targeted validation. |
| `UNKNOWN` | Evidence is insufficient, incomplete, or conflicting. | Identify exactly what evidence is missing. |

Never infer dead code solely from zero coverage, stale commits, no local callers, failed text search, a short telemetry window, or an unverified analyzer warning.

Before a high-confidence classification, explicitly check reflection, DI, conventions, source generation, framework-managed discovery, serialization, feature flags, platform variants, public packages, external repositories, old clients, migrations, and replay/rollback paths.

For every candidate record:

- Stable ID such as `DC-001`.
- Symbol/resource type, repository-relative location, and line range.
- Classification and separate confidence: `HIGH`, `MEDIUM`, or `LOW`.
- Static evidence, tools, search scope, and roots checked.
- Dynamic/external risks and test, coverage, runtime, or history evidence.
- Removal impact, missing evidence, next validation, and one recommendation:
  `DO_NOT_REMOVE`, `INVESTIGATE`, or `OWNER_REVIEW_BEFORE_REMOVAL`.

Triage and group repetitive low-value findings; do not dump raw analyzer output.

### 4. Identify evidenced technical debt

Use these primary categories:

- Architecture and structural: cycles, boundary violations, unstable coupling, hidden shared state, unclear ownership.
- Design and code: brittle conditions, duplicated rules, leaky abstractions, shotgun surgery, excessive responsibility.
- Changeability and modularity: cross-module change amplification, hidden coupling, unclear extension points.
- Testability and feedback: missing characterization at seams, flaky or slow suites, difficult reproduction.
- Dependency and build: unsupported packages, conflicts, toolchain drift, costly upgrades, unreliable pipelines.
- API, contract, and data: unsafe migrations, implicit contracts, duplicated sources of truth, unclear ownership.
- Reliability and performance: unbounded work, inefficient paths, resource leakage, bottlenecks, or failure propagation only when supported by evidence.
- Observability and operations: weak diagnostics, alert noise, manual recovery, deployment/rollback difficulty.
- Documentation and knowledge: misleading docs or demonstrable knowledge concentration.

For each debt item:

1. Record direct observations with paths, symbols, commands, commit ranges, or approved data references.
2. State why the observation constrains change or operations.
3. State known and unknown impact dimensions.
4. Separate root-cause hypotheses from proven causes.
5. Suggest the smallest coherent remediation and required validation.

Optionally classify intent and judgment using the Technical Debt Quadrant:

|  | Reckless | Prudent |
|---|---|---|
| **Deliberate** | Risky shortcut taken knowingly | Documented shortcut with scheduled paydown |
| **Inadvertent** | Debt from lack of knowledge or practice | Debt revealed by new understanding |

This classification is a hypothesis unless owner or decision evidence supports it.

Do not call long methods, duplication, old dependencies, complexity, or style differences debt without explaining the incurred cost and context.

### 5. Add behavioral and structural evidence

When authorized and available, analyze a declared history window:

- Change frequency/churn by file or module.
- Co-change/temporal coupling.
- Change amplification across components.
- Intersection of churn with complexity, coupling, defects, or business/operational impact.
- Aggregate knowledge concentration or bus-factor risk, without blaming individuals.
- Change trends over comparable periods.

High churn is interest, not proof of principal. Temporal coupling is a hypothesis of hidden coupling until static or owner evidence confirms it.

When module boundaries exist, optionally inspect:

- Dependency cycles and strongly connected components.
- Intended layer/domain boundary violations.
- Afferent coupling `Ca`, efferent coupling `Ce`, and instability `I = Ce / (Ca + Ce)`.
- Cross-boundary duplication and change coupling.
- Trend or module metrics over repeated measurements.

Do not claim formal modularity or code-quality scores unless the complete formula and data are available.

For runtime, incident, pipeline, or defect evidence, state environment, sampling, retention, selection bias, and time window. Never correlate alone to prove causation.

### 6. Prioritize safely

Assess priority and confidence separately.

Priority dimensions:

- Impact/blast radius.
- Likelihood/exposure.
- Trend, only with comparable time-series evidence.
- Evidence confidence.
- Remediation cost/risk.
- Reversibility, rollout, and rollback.

Use `HIGH`, `MEDIUM`, or `LOW` for priority and confidence, with a one-sentence rationale. Use `NEEDS_EVIDENCE` instead of inventing priority.

Group findings into:

1. Quick, low-risk cleanup candidates.
2. Characterization-first changes.
3. Behavioral or architectural debt requiring design/owner decisions.
4. Evidence-gathering tasks.
5. Out-of-scope risks routed to specialist skills.
6. Accept/defer candidates with a revisit trigger.

Do not rank solely by code volume, age, complexity score, tool severity, or contributor activity.

### 7. Build an incremental roadmap

For each action record:

- Action ID and related finding IDs.
- Goal and bounded scope.
- Preconditions, evidence gaps, dependencies, and owner decisions.
- A safe seam: object, link, configuration, or preprocessing seam.
- Characterization test needs before modification.
- Unit, integration, contract, end-to-end, performance, operational, or specialist validation.
- Compatibility and behavior risks.
- Rollout, observability, and rollback considerations.
- Status `PROPOSED`.

For removal:

1. Verify ownership, external consumers, configuration, dynamic invocation, and runtime/feature-flag use.
2. Confirm traffic drain and compatibility where relevant.
3. Characterize retained behavior at a stable seam.
4. Define acceptance criteria and rollback.
5. Recommend incremental observation or rollout without claiming execution.

For refactoring:

1. Identify seams and pinch points.
2. Protect important behavior with characterization tests.
3. Prefer sprout/wrap/extract/branch-by-abstraction/strangler patterns when appropriate.
4. Preserve public contracts and data semantics unless explicitly changed.

## Deliverables

### Human-readable report

Create `report.md` with:

1. Executive summary.
2. Repository, scope, revision, working-tree, and status.
3. Method, tools, and evidence windows.
4. Reachability-root inventory and unknowns.
5. Dead-code candidate register.
6. Technical-debt register.
7. Behavioral hotspots, temporal coupling, and structural findings.
8. Prioritized remediation roadmap.
9. Validation plan.
10. Unknowns, evidence index, and completion status.

### Machine-readable findings

Create deterministic `findings.json` with `schemaVersion`, repository analysis metadata, reachability data, candidate arrays, debt arrays, hotspots, roadmap, and evidence references. Use stable IDs, repository-relative paths, numeric or `null` line numbers, valid JSON, and explicit unknown arrays. Every `evidenceIds` entry must exist in the evidence array.

Do not invent schema values or include secrets and raw sensitive records.

### Evidence index

Create `evidence-index.md` using stable IDs such as `EV-001`. For each evidence item record:

- Evidence type: `CODE`, `CONFIGURATION`, `STATIC_ANALYSIS`, `BUILD`, `TEST`, `COVERAGE`, `HISTORY`, `RUNTIME`, `INCIDENT`, `PIPELINE`, or `OWNER_INPUT`.
- Source path/symbol/line range, command, commit range, or approved data reference.
- Revision and environment/window scope.
- What the evidence directly shows.
- What it does not prove and any known limitations.

## Quality gates

Before completion confirm:

- [ ] Repository, revision, scope, exclusions, and working-tree state are recorded.
- [ ] Reachability roots and dynamic mechanisms were considered before unreachable classifications.
- [ ] Public, external, generated, configured, framework-managed, scheduled, and plugin surfaces were considered.
- [ ] Dead-code candidates and technical-debt items remain separate.
- [ ] Every material finding has stable IDs and reproducible evidence.
- [ ] Observation, interpretation, impact, and root-cause hypothesis are distinct.
- [ ] Coverage, runtime, and history evidence has declared scope and is not treated as proof of non-use.
- [ ] Priority and confidence are separate and justified.
- [ ] Hotspots declare methods/windows and do not blame individuals.
- [ ] Roadmap work is incremental, characterization-aware, and marked `PROPOSED`.
- [ ] Reports contain no secrets or unnecessary personal/sensitive data.
- [ ] No application source, tests, dependencies, build/deployment configuration, infrastructure, or production state was modified.
- [ ] Human-readable and machine-readable deliverables agree.
- [ ] JSON is syntactically valid when a parser was available.

Set one overall status:

- `COMPLETED`: requested scope was analyzed and deliverables are complete.
- `PARTIALLY_COMPLETED`: meaningful findings exist, but material evidence or scope gaps remain.
- `BLOCKED`: a critical access, scope, or safety issue prevented meaningful analysis.
- `NOT_APPLICABLE`: the target does not fit this analysis.

Completion does not mean candidates were deleted, debt was repaid, tests passed, or safety was guaranteed.

## Non-negotiable rules

- Never delete or edit candidate code.
- Never label a symbol dead from no search hits, stale commits, zero coverage, or limited traffic alone.
- Never present a static-unreferenced candidate as safe to remove while unverified indirect or external use remains.
- Never confuse a preference or style difference with evidenced debt.
- Never invent dependencies, owners, incidents, costs, usage, history, or test results.
- Never imply that unavailable tools or data were used.
- Never rank or evaluate individual contributors.
- Never claim a security, performance, or reliability assurance beyond the evidence.
- Never modify source, tests, dependencies, configuration, infrastructure, or production state.
- Never treat the report as approval for implementation.

## Conceptual references

The skill incorporates established concepts from behavioral code analysis, sustainable architecture, enterprise patterns, and legacy refactoring literature:

- Adam Tornhill — behavioral hotspots and temporal coupling.
- Carola Lilienthal — structural and architectural debt.
- Martin Fowler — enterprise patterns and technical-debt intent.
- Michael Feathers — seams and characterization tests.
