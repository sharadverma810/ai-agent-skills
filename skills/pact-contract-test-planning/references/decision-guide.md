# Pact Contract Test Planning — Decision Guide

## 1. Pact role mapping

| Interaction | Pact consumer | Pact provider | What the Pact checks |
|---|---|---|---|
| HTTP request/response | Application making the HTTP request | API responding to the request | Request the consumer sends and response it expects |
| Asynchronous message | Application receiving/handling the message | Application producing/publishing the message | Message content and metadata the consumer expects and the provider produces |

For asynchronous messaging, the Pact provider is commonly the event publisher and the Pact consumer is commonly the subscriber. This differs from some diagrams' informal upstream/downstream labels. Always use Pact's formal roles in the interaction record and plans.

## 2. Is Pact the right test?

| Situation | Preferred validation |
|---|---|
| Identified HTTP client depends on a provider's request/response behavior | HTTP Pact consumer test and provider verification |
| Identified message handler expects a producer's message payload/metadata | Message Pact consumer test and producer verification, if implementation support is suitable |
| Endpoint has no identified consumer | OpenAPI/provider conformance, provider integration tests and consumer discovery; do not invent a Pact consumer |
| Event schema compatibility across many producers/consumers is the primary goal | Schema/registry compatibility checks as appropriate, plus Pact where actual consumer examples add value |
| Broker routing, authentication, acknowledgement, retry, ordering, dead-letter or replay | Broker integration/resilience tests |
| Provider's internal business logic is correct | Provider unit/functional tests |
| Complete user journey across many services | A focused set of end-to-end tests |
| Latency, throughput, concurrency or capacity | Performance/load tests |

Pact and schema validation may complement one another. A schema describes permitted structures; Pact records concrete consumer expectations. Neither automatically replaces the other.

## 3. Selecting HTTP scenarios

- Begin with the consumer's actual API client/adapter, not a theoretical list of provider endpoints.
- Cover the request method/path/query/headers/body details the consumer sends.
- Cover response fields and semantics the consumer reads, maps, branches on or otherwise relies on.
- Include error responses only where the consumer has meaningful handling behavior or must distinguish outcomes.
- Use exact matching for values whose exact value matters; use type, regex, date/time, array and other supported matchers when values legitimately vary.
- Choose the loosest matcher that still catches a consumer-breaking provider change.
- Avoid testing every provider response field, arbitrary provider business rules, generated IDs, timestamps or fields the consumer ignores.
- Keep Pact tests near the client/adapter responsible for HTTP interaction construction and response interpretation. Avoid UI-level and broad end-to-end Pact tests.
- Ensure the consumer tests exercise the real API client code. Do not handcraft unrelated HTTP requests in tests that bypass the production adapter.
- For POST/PUT/PATCH, consider whether the consumer needs an acknowledgement/body that demonstrates the provider accepted the relevant fields. Pact interactions are isolated; a later GET is not automatically part of the same interaction.

## 4. Designing provider verification

- Verify against a local provider process/host in CI or on a developer machine, not a shared deployed environment.
- Set up explicit deterministic provider states for each interaction.
- Use synthetic test data and isolate state between scenarios.
- Keep actual request parsing, routing, deserialization and validation in the verification path.
- Stub downstream dependencies only where appropriate and after the request body has been extracted/validated, so malformed requests are not hidden by stubs.
- Preserve middleware and authorization behavior when those are part of the contract; document any test-specific accommodation.
- Publish verification results only after they actually run and pass; a written plan is not a verification result.

## 5. Selecting asynchronous message scenarios

- Locate the consumer message handler/deserialization boundary and the producer's serialization/message creation path.
- Define the message description/type, content and consumer-relevant metadata.
- Include only fields the consumer consumes or uses to make decisions.
- Use realistic but synthetic example content; do not embed customer payloads or credentials.
- Define deterministic provider states that cause the provider to produce the expected message.
- Verify the selected Pact implementation supports the required asynchronous message flow and metadata matching.
- Treat message serialization/content verification separately from transport semantics.
- Add broker integration tests for delivery, routing, auth, acknowledgement, duplicate delivery, ordering, retry, dead-letter, replay and backpressure when applicable.

## 6. Pact implementation and specification support

Pact implementations have different feature sets. Before choosing a package or writing an implementation plan, verify the current official feature-support matrix and language-specific documentation for:

- HTTP Pact support.
- Asynchronous message Pact support.
- Synchronous messaging support, if requested.
- Matching rules and generators needed by the scenarios.
- Provider states and state setup mechanisms.
- Supported Pact specification versions.
- Plugin requirements and compatibility, if any.
- Broker publication, verification result publication and branch/environment support.

Do not infer support for one protocol from support for another. Do not assume a Pact implementation supports the same features as another language's implementation. Record the verification date, URLs and exact limitation that affects the plan.

## 7. Broker and deployment workflow

Without a broker, contracts may be passed as versioned artifacts, but teams must coordinate publication, provider verification and compatibility decisions themselves.

With a Pact Broker, a common workflow is:

1. Consumer CI runs consumer Pact tests and publishes the pact with a reproducible consumer version and branch.
2. Provider CI retrieves relevant pacts, verifies them against a local provider instance and publishes verification results.
3. Deployment workflows record deployed application versions/environments and run the appropriate `can-i-deploy` check before deployment.
4. Teams monitor verification status and ensure the selected version selectors represent the versions actually in each target environment.

The broker does not execute the tests or replace normal CI, release approvals, security scans, integration tests or operational readiness checks. Keep broker credentials in a secret store.

## 8. Readiness questions

Before a plan is ready for review, answer:

- Who is the actual consumer and provider?
- What exact interaction is protected?
- What consumer bug or provider misunderstanding would the test catch?
- Which request/response or message fields/metadata are truly required?
- Where does the real client/handler live?
- How will provider state be created deterministically?
- Which Pact implementation/version capability is verified for this protocol?
- What separate integration/resilience tests remain necessary?
- How will contracts and verification results be exchanged?
- Can another agent execute the plan without the original conversation?

If key answers are unavailable, mark the plan `PARTIAL` or `BLOCKED` and record the missing evidence.
