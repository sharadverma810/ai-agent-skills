# Pact Contract Test Planning — Output Templates

Use these templates as structures, not as a requirement to create every file. Create only artifacts relevant to the analyzed scope. Preserve repository conventions and existing documents.

## 1. Plan index (`03-plan-index.yaml`)

```yaml
schema: pact-contract-planning-index/v1
analysis:
  id: "<analysis-id>"
  created_at: "<ISO-8601 with timezone>"
  created_by: "<agent or human, if known>"
  scope: "<services, repositories, protocols>"
  status: "PARTIAL | READY_FOR_REVIEW"
  source_revisions:
    - repository: "<repository URL or local path>"
      branch: "<branch or unknown>"
      commit: "<commit SHA or unknown>"
inputs:
  dependency_map: "<path, revision, or null>"
  contract_inventory: "<path, revision, or null>"
plans:
  - plan_id: "PCT-HTTP-001-CONSUMER"
    path: "plans/http/<consumer>-to-<provider>-consumer-plan.md"
    protocol: "http"
    interaction_id: "INT-HTTP-001"
    contract_id: "<source contract ID or null>"
    dependency_edge_id: "<edge ID or null>"
    consumer: "<Pact consumer participant>"
    provider: "<Pact provider participant>"
    side: "consumer"
    status: "READY_FOR_REVIEW"
    confidence: "CONFIRMED | SUPPORTED | INFERRED | UNKNOWN"
    blockers: []
  - plan_id: "PCT-HTTP-001-PROVIDER"
    path: "plans/http/<consumer>-to-<provider>-provider-plan.md"
    protocol: "http"
    interaction_id: "INT-HTTP-001"
    contract_id: "<source contract ID or null>"
    dependency_edge_id: "<edge ID or null>"
    consumer: "<Pact consumer participant>"
    provider: "<Pact provider participant>"
    side: "provider"
    status: "PARTIAL"
    confidence: "SUPPORTED"
    blockers:
      - "Provider repository access not available"
```

Use valid YAML. Replace placeholders with evidence-backed values. Do not retain illustrative IDs as if they were discovered facts.

## 2. Consumer-provider interaction record

Recommended fields for `01-consumer-provider-matrix.yaml` or `02-interaction-catalog.yaml`:

```yaml
interaction_id: "<stable ID>"
protocol: "http | async-message"
consumer:
  participant_name: "<stable Pact participant name>"
  service_id: "<actual service ID>"
  repository: "<URL/path or unknown>"
  role_description: "Makes HTTP request | Receives and handles message"
provider:
  participant_name: "<stable Pact participant name>"
  service_id: "<actual service ID>"
  repository: "<URL/path or unknown>"
  role_description: "Responds to HTTP request | Produces message"
interface:
  contract_id: "<source contract ID or null>"
  dependency_edge_id: "<source edge ID or null>"
  operation_id: "<HTTP operation ID or null>"
  method: "<HTTP method or null>"
  route: "<route or null>"
  message_type: "<message/event type or null>"
  destination: "<topic/queue/channel or null>"
evidence:
  confidence: "CONFIRMED | SUPPORTED | INFERRED | UNKNOWN"
  consumer_sources: []
  provider_sources: []
  contract_sources: []
  runtime_scope: "<environment and time window, or unverified>"
pact_decision:
  candidate: "YES | NO | NEEDS_EVIDENCE"
  rationale: "<specific consumer breakage this interaction could detect>"
  priority: "HIGH | MEDIUM | LOW | UNKNOWN"
  alternative_test_type: "<null or schema/integration/resilience/etc.>"
plans: []
```

For HTTP, consumer is the request initiator. For asynchronous messages, consumer is the receiver/handler and provider is the producer. Do not fill fields that do not apply to the protocol; use `null` or omit them consistently.

## 3. Standalone implementation plan

Each consumer or provider plan must be independently understandable. Use this structure:

```markdown
# <Plan title>

## Status and provenance
- Plan ID:
- Status: READY_FOR_REVIEW | PARTIAL | BLOCKED
- Created at:
- Created by:
- Source repository and revision:
- Related interaction/contract/dependency IDs:

## Objective
Describe the precise consumer-provider interaction and what the test must protect.

## Scope and non-goals
Include the repository side this plan covers. State that the plan does not implement code.

## Roles and protocol
Identify Pact consumer/provider correctly. For async messaging, consumer = message receiver; provider = message producer.

## Evidence and current behavior
List source paths, symbols, contract references, test evidence and confidence. Include revision/line evidence where available.

## Prerequisites and decisions
List runtime/framework, test framework, selected Pact implementation and verified capability, required fixtures, provider states, secrets/configuration placeholders, ownership decisions, and blockers.

## Existing tests and gaps
Separate current tests from proposed tests. Explain duplicate-coverage risks.

## Interaction/scenario catalogue
For every selected scenario, specify consumer intent, request/response or message content/metadata, field-level matchers, deterministic provider state and its concrete setup/reset mechanism, expected behavior and the failure it would detect.

## Proposed implementation locations
Use discovered project paths where possible. Otherwise write `TO_BE_DISCOVERED` and explain how the implementing agent should locate the correct test project/adapter/handler.

## Implementation tasks
| Task ID | Side | Task | Depends on | Status | Evidence/acceptance |
|---|---|---|---|---|---|
| PCT-01 | Consumer/Provider | <task> | <IDs or none> | NOT_STARTED | <criterion> |

## Local validation
List verified commands only. Mark unverified command examples clearly. Include deterministic test-state expectations and artifact handling. Verify the selected Pact implementation's file-generation/aggregation behavior before proposing cleanup; never prescribe broad or unscoped deletion.

## CI/CD and contract publication
Describe the proposed artifact or broker flow. Do not include credentials.

## Acceptance criteria
Use observable pass/fail criteria. Where feasible, verify that changing a consumer-required value causes contract verification to fail and adding an unused provider response field does not. Distinguish planned checks from executed results.

## Risks, unknowns and rollback
Explain implementation risks and how future code changes can be reverted safely.

## Explicit execution boundary
This is a plan only. No source code, tests, packages, schemas, pipelines, broker records or deployed services were changed during planning.
```

## 4. Task status values

- `NOT_STARTED`
- `IN_PROGRESS`
- `READY_FOR_REVIEW`
- `PARTIAL`
- `BLOCKED`
- `NOT_RECOMMENDED`

Do not mark planned tasks as `DONE`, `PASSED` or `IMPLEMENTED`.
