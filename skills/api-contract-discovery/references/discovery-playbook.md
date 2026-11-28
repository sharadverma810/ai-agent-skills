# Discovery Playbook

Scale the work to the requested boundary. A focused operation does not require a repository-wide catalogue. Record skipped areas and why they were skipped.

## 1. Establish scope and evidence

Record:

- Repository/service boundaries, branch or revision, analysis date, and relevant workspace instructions.
- Included interaction types: inbound HTTP, webhooks/callbacks, outbound HTTP, message publish, message consume, and schemas.
- Exclusions, inaccessible repositories, generated/vendor code, environments represented, and dynamic behavior that may be missed.
- Existing architecture/dependency maps and their revision/scope, if supplied.

Use precise evidence locations: relative path plus symbol, route, schema pointer, test, configuration key, deployment resource or query reference. Include line numbers only when inspected and stable. Evidence confidence is about the specific fact: `high`, `medium`, `low` or `unknown`. Mark credible disagreement as `conflicted` and preserve both sides.

## 2. HTTP provider operations

Find route registrations using the stack's actual registration model. Follow route groups/prefixes, versioning, endpoint conventions, handler execution, middleware, filters, model binders, exception mapping and gateway/ingress rewrites when evidence is available.

For each inbound operation, record applicable details:

- Method, effective route, operation ID, API version, deprecation and relevant route constraints.
- Path/query/header/cookie parameters: location, type/format, requiredness, defaults, constraints and serialization style.
- Request body: presence, requiredness, media types, encoding, schema, binding and validation.
- Response paths: evidenced success/error status codes, body/schema/media type, response headers, empty responses, redirects, streams and file transfers.
- Security scheme and named policy/role/scope requirements; never copy credentials or token values.
- Serialization and validation: wire property names, enum/date/number formats, null/omission behavior, converters, cross-field rules and error mapping.
- Pagination, sorting, filtering, limits, idempotency, concurrency/ETags, caching or rate limiting only when evidenced.
- Conditions such as feature flags, tenant, environment, API version and configuration.

Do not infer response status from a return DTO or assume a specification describes runtime behavior. Trace explicit result paths and shared middleware; use tests as corroboration, not proof of untested behavior.

## 3. Outbound HTTP expectations

Record client-side behavior as a **consumer expectation**, not the complete remote provider contract:

- Logical provider and non-secret base-address configuration key.
- Method, route, parameters, headers, body/media type and serialization.
- Response/status handling, fields the caller uses, error mapping and relevant timeout/retry/cancellation policy.
- Generated-client/spec source and client tests, when present.

Provider-side claims require separate provider evidence. Do not label a generated client or test fake as an actual production consumer without corroboration.

## 4. Message publishers and consumers

Find producer and consumer registrations, handlers, hosted/background services, function triggers, broker bindings, infrastructure definitions, tests and schema-registry configuration where accessible.

For each publish/consume operation, identify independently:

- Service/participant, direction, broker/protocol, logical namespace, destination, subscription/group, routing/filter and environment as known.
- Message type and interaction pattern only when evidence supports the classification.
- Envelope versus payload, schema format/version, content type, field semantics and application properties versus transport headers.
- Message/correlation/causation IDs, trace context, tenant metadata and partition/routing/session keys when present.
- Acknowledgment, transaction/outbox/inbox, retries, backoff, dead-lettering, idempotency, ordering, concurrency, replay, retention and TTL only when verified.
- Request/reply destination and timeout, if applicable.

Do not infer a consumer from a destination name. Do not invert a publisher definition into a consumer definition. Forwarding, filters, bridges, dynamic routing and environment bindings can change the path. Do not claim exactly-once, ordering, retry or idempotency based only on a package or broker capability.

## 5. Schemas and specifications

Inventory OpenAPI/Swagger, AsyncAPI, JSON Schema, Avro, Protobuf, XML/XSD and other relevant local contract artifacts without upgrading or rewriting them. Record format/version, scope, referenced schemas and unresolved external references.

- Resolve local references carefully; detect cycles and preserve the original dialect/format.
- Do not download arbitrary external `$ref` targets. Record them as unresolved unless approved or available as an approved local copy.
- Compare schema declarations against binding, serialization/deserialization and validation behavior.
- Preserve required/optional, nullable/non-nullable, omitted/null/default/empty distinctions, enum values, formats, unknown-field behavior and composition/discriminator semantics.
- Mark generated examples as synthetic; do not store live customer payloads.

## 6. Compare evidence and report gaps

For each contract, compare declared, implemented, tested, configured/deployed and authorized runtime evidence separately. Useful finding labels:

- `aligned`
- `implemented-undocumented`
- `documented-not-located`
- `mismatch`
- `conditional`
- `unknown`

State the exact differing element, evidence on each side, scope and impact. `documented-not-located` does not prove dead code. `not-observed-in-window` does not prove unused. Separate consumer identity from dependency hypotheses. If a dependency map is available, link only to an existing edge with matching scope and evidence.

Report which discovery methods were used, operations and channels found, unresolved references, status counts, material risks and specific owner questions. State whether runtime evidence was unavailable, unauthorized, not requested or observed only in a bounded window.
