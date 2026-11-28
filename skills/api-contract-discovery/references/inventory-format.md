# Contract Inventory Format

The inventory is a normalized analysis record, not a replacement for OpenAPI, AsyncAPI, JSON Schema, Avro, Protobuf or another wire-schema authority. The bundled `contract-inventory.schema.json` checks basic structure; it cannot validate evidence truth or completeness.

## Top-level structure

```yaml
inventory_schema_version: "1.0"

analysis:
  generated_at: "2026-11-28T12:00:00Z"
  status: "PARTIAL"
  repositories:
    - name: "orders-api"
      revision: "<commit-sha>"
  scope:
    service_ids: ["orders-api"]
    included: ["inbound-http", "outbound-http", "message-publish", "message-consume"]
    excluded: ["production-runtime-telemetry"]
  limitations:
    - "The billing consumer repository was not accessible."

services:
  - service_id: "orders-api"
    display_name: "Orders API"
    repository: "orders-api"
    service_path: "src/Orders.Api"
    language: "C#"
    framework: ".NET"
    role: ["http-provider", "message-producer"]
    evidence_ids: ["E-0001"]

schemas:
  - schema_id: "SCHEMA-ORDER-001"
    name: "OrderResponse"
    format: "source-model"
    version: null
    source:
      repository: "orders-api"
      path: "src/Orders.Api/Contracts/OrderResponse.cs"
      symbol: "OrderResponse"
    resolution_status: "located"
    evidence_ids: ["E-0002"]

contracts:
  - contract_id: "REST:orders-api:GET:/api/orders/{id}:v1"
    kind: "rest-operation"
    direction: "inbound"
    service_id: "orders-api"
    provider: "orders-api"
    consumer: null
    name: "Get order"
    rest:
      method: "GET"
      route: "/api/orders/{id}"
      parameters:
        - name: "id"
          location: "path"
          type: "integer"
          required: true
          nullable: false
          constraints: []
          evidence_ids: ["E-0003"]
      request_body:
        required: false
        media_types: []
        schema_id: null
      responses:
        - status: "200"
          media_type: "application/json"
          schema_id: "SCHEMA-ORDER-001"
          evidence_ids: ["E-0004"]
    status:
      implementation_status: "located"
      specification_status: "partial"
      test_status: "partially-covered"
      runtime_status: "not-authorized"
      evidence_confidence: "high"
    evidence_ids: ["E-0003", "E-0004"]
    unknowns:
      - "Gateway path rewrite was not available for inspection."

  - contract_id: "MSG:orders-api:publish:service-bus:orders:OrderCreated"
    kind: "message-operation"
    direction: "publish"
    service_id: "orders-api"
    producer: "orders-api"
    consumers: []
    name: "OrderCreated"
    messaging:
      broker: "Azure Service Bus"
      destination:
        type: "topic"
        name: "orders"
      schema_id: null
      delivery:
        retry: "unknown"
        ordering: "unknown"
        idempotency: "unknown"
    status:
      implementation_status: "located"
      specification_status: "missing"
      test_status: "not-assessed"
      runtime_status: "not-assessed"
      evidence_confidence: "medium"
    evidence_ids: ["E-0010"]
    unknowns:
      - "Consumer identities and subscription filters were not established."

evidence:
  - evidence_id: "E-0001"
    type: "implementation"
    repository: "orders-api"
    revision: "<commit-sha>"
    location:
      path: "src/Orders.Api/Program.cs"
      symbol: "MapOrderEndpoints"
    supports: "The order routes are registered in this revision."
    limitations: []
  - evidence_id: "E-0002"
    type: "implementation"
    repository: "orders-api"
    revision: "<commit-sha>"
    location:
      path: "src/Orders.Api/Contracts/OrderResponse.cs"
      symbol: "OrderResponse"
    supports: "The response model used by the operation is defined."
    limitations: []
  - evidence_id: "E-0003"
    type: "implementation"
    repository: "orders-api"
    revision: "<commit-sha>"
    location:
      path: "src/Orders.Api/OrdersEndpoints.cs"
      symbol: "GetOrder"
    supports: "The route parameter is bound as a required integer."
    limitations: []
  - evidence_id: "E-0004"
    type: "test"
    repository: "orders-api"
    revision: "<commit-sha>"
    location:
      path: "tests/Orders.Api.Tests/GetOrderTests.cs"
      symbol: "GetOrder_ReturnsOrder"
    supports: "The test asserts a successful JSON response."
    limitations:
      - "This test does not establish all runtime response behavior."
  - evidence_id: "E-0010"
    type: "implementation"
    repository: "orders-api"
    revision: "<commit-sha>"
    location:
      path: "src/Orders.Api/Messaging/OrderPublisher.cs"
      symbol: "PublishOrderCreated"
    supports: "The service publishes OrderCreated messages."
    limitations:
      - "Broker delivery behavior was not established."
```

Replace every illustrative value with verified evidence. Remove inapplicable optional details; do not leave empty placeholder contracts.

## Contract kinds and direction

Use these `kind` values consistently:

- `rest-operation` — an HTTP operation provided by the service.
- `webhook-operation` — an inbound HTTP webhook or callback.
- `http-client-expectation` — an outbound HTTP interaction; this is the caller's expectation, not the provider's complete contract.
- `message-operation` — an asynchronous publish or consume operation.

Use `inbound`/`outbound` for HTTP interactions and `publish`/`consume` for message interactions. Keep producer, broker/destination and consumer roles distinct.

## Status values

- `implementation_status`: `located`, `partial`, `conditional`, `not-located`, `unknown`.
- `specification_status`: `aligned`, `partial`, `missing`, `stale-or-conflicting`, `not-assessed`.
- `test_status`: `covered`, `partially-covered`, `not-found`, `not-assessed`.
- `runtime_status`: `observed`, `not-observed-in-window`, `unavailable`, `not-authorized`, `not-assessed`.
- `evidence_confidence`: `high`, `medium`, `low`, `unknown`.
- `resolution_status` for schemas: `located`, `partial`, `unresolved`, `not-applicable`.

These are separate dimensions. For example, `runtime_status: not-observed-in-window` does not negate `implementation_status: located`.

## Identity, evidence and authoring

- Use deterministic IDs independent of source line numbers: `REST:<service>:<method>:<route>:<version>`, `WEBHOOK:<service>:<operation>:<version>`, `HTTP-CLIENT:<service>:<method>:<route>:<provider>`, and `MSG:<service>:<direction>:<broker>:<destination>:<message>`.
- Normalize routes consistently. Preserve the actual parameter names in the detailed route. If IDs collide, add a stable operation ID or explicit discriminator.
- Give each evidence item a unique ID such as `E-0001`; contracts and fields should refer to evidence IDs instead of duplicating citations.
- Record repository revision and precise path/symbol/schema pointer. For runtime evidence, include authorized environment and time window. Explain limits.
- Use `null` for genuinely absent/not-applicable data and `unknown` for unresolved facts. Do not use empty strings or guessed defaults.
- Quote IDs, routes, timestamps and ambiguous YAML scalars. Keep secrets and raw customer data out of the inventory.
- Preserve stable IDs when updating a prior inventory; document superseded or renamed IDs.
