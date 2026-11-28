# Authoritative Guidance for Pact Contract Test Planning

**Last checked:** 2026-11-28

Re-check the linked documentation when the skill is executed. Pact implementation capabilities, version support and documentation can change. This file records the authoritative sources that inform the planning rules; it is not a compatibility guarantee for any specific application or package version.
An access/check date is not the same as an upstream publication date. Record the page's own update date when available; the feature-support page currently identifies an October 28, 2024 update, so confirm relevant features against implementation- and version-specific documentation as well.

## Pact concepts and consumer-driven scope

- Pact documentation introduction: <https://docs.pact.io/>
- Consumer test guidance and best practices: <https://docs.pact.io/consumer>
- Provider verification guidance: <https://docs.pact.io/provider>
- Pact feature support matrix: <https://docs.pact.io/roadmap/feature_support>

Planning implications:

- Consumer Pact tests should express the actual expectations of the consumer's API client or message handler.
- Contracts should be as permissive as possible while still detecting consumer-breaking changes.
- Pact is not a replacement for provider functional tests.
- Provider verification should run against a local provider process in development or CI; downstream dependencies may be stubbed carefully without bypassing request parsing and validation.
- Stub external dependencies when appropriate; a lightweight local database is also reasonable when it provides useful verification. Preserve request parsing, extraction and validation in the provider verification path.
- Pact implementations differ in protocol and feature support. Verify the selected language implementation rather than assuming feature parity.
- Treat the feature-support matrix as a cross-implementation overview, not proof that a particular installed package version supports a feature.

## HTTP Pact workflow

- How Pact works: <https://docs.pact.io/getting_started/how_pact_works>
- Consumer tests: <https://docs.pact.io/consumer>
- Provider verification: <https://docs.pact.io/provider>

Planning implications:

- The application making the HTTP request is the Pact consumer.
- The application responding to the HTTP request is the Pact provider.
- Consumer tests should exercise the consumer's real API client/adapter boundary.
- Provider verification replays consumer interactions against the provider and verifies the actual response against the pact expectations.

## Asynchronous message Pact workflow

- Pact messaging concepts: <https://docs.pact.io/getting_started/how_pact_works>
- Pact .NET messaging pacts: <https://docs.pact.io/implementation_guides/net/docs/messaging-pacts>
- Pact verifier message verification: <https://docs.pact.io/implementation_guides/cli/pact-verifier>
- Pact feature support matrix: <https://docs.pact.io/roadmap/feature_support>

Planning implications:

- For asynchronous message pacts, the consumer defines the message it expects to receive, including content and metadata; the producer is verified to produce a message meeting that expectation.
- In Pact terminology, the message receiver/handler is the consumer and the message producer/publisher is the provider.
- Message pacts validate message content and metadata. They do not by themselves validate real broker transport, delivery, ordering, acknowledgements, retries, dead-lettering or replay.
- As of this check, the official feature matrix lists asynchronous messaging support for Pact .NET and does not list synchronous messaging support for Pact .NET. Re-check this matrix when selecting an implementation and do not assume the same capabilities in other languages.
- Pact .NET messaging guidance recommends distinct participant names for request/response and messaging pacts when one deployable application participates in both kinds. Confirm current implementation conventions and document mappings to the actual deployable service.

## Pact Broker and delivery workflow

- Pact Broker: <https://docs.pact.io/pact_broker>
- Pact Broker overview: <https://docs.pact.io/pact_broker/overview>
- `can-i-deploy`: <https://docs.pact.io/pact_broker/can_i_deploy>
- Broker setup checklist: <https://docs.pact.io/pact_broker/set_up_checklist>

Planning implications:

- A broker shares pacts and provider verification results between independently built applications.
- CI workflows should publish consumer pact versions, verify pacts in provider builds and publish verification results.
- Deployment workflows can use the Pact Matrix and `can-i-deploy` with the intended environment/application versions.
- Check deployability before the target deployment and record the deployment only after it succeeds; verify environment and version conventions in the team's actual Broker workflow.
- A broker is optional for creating and verifying local pacts. Without one, teams must design their own artifact sharing and compatibility coordination process.
- Broker credentials must be stored in approved secret storage and must not appear in planning artifacts.

## API and event specifications

- OpenAPI Specification: <https://spec.openapis.org/oas/latest.html>
- AsyncAPI Specification: <https://www.asyncapi.com/docs/reference/specification/latest>

Planning implications:

- OpenAPI and AsyncAPI are useful sources for interface and schema discovery.
- They are not automatically consumer-driven Pact contracts. A Pact plan must still be tied to a real consumer-provider interaction and the consumer's actual expectations.
