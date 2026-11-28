# Validation and Report Checklist

## Validation matrix

For each row, mark applicable, not applicable, passed, failed, blocked, or not run.

| Capability | Required evidence |
|---|---|
| Incoming HTTP requests | Route/name, status/success, duration, role metadata, operation ID, and one record per request. |
| Outbound HTTP, SQL, and messaging dependencies | Target/type/status/duration and correlation to the parent operation. |
| Handled and unhandled exceptions | Count, type, stack where required, correlation, and absence of duplicates. |
| `ILogger` logs | Category, severity, message/template, scopes, structured properties, exception details, filters, and absence of duplicate paths. |
| Custom events, traces, and metrics | Names, properties/dimensions, values, aggregation, timestamps, and correlation. |
| Distributed tracing | W3C propagation and parent/child IDs across in-scope application calls. |
| Sampling | Effective rate and trace/log/exception behavior compared with the baseline. |
| Live Metrics | Evidence only if Live Metrics is currently enabled and operationally required. |
| Package graph | Consistent SDK generation in each process; no unintended 2.x remnants or Distro mixed with SDK 3.x. |
| Offline, retry, flush, and shutdown | Evidence only where the repository relies on these behaviors. |

## Baseline

Record:

- exact restore, build, test, and smoke-test commands;
- pre-existing failures and warnings separately;
- package graph and resolved versions;
- representative signal volume, shape, dimensions, and correlation;
- non-production Azure resource and authorized query environment.

Do not run synthetic telemetry against production without explicit authorization.

## Final report

The report must distinguish:

- `COMPLETED`;
- `PARTIALLY_COMPLETED`;
- `BLOCKED`;
- `NOT_REQUIRED`;
- `NOT_APPLICABLE`.

Include package and file changes, compatibility resolutions, validation outcomes, Azure evidence or limitations, secrets avoided, remaining risks, rollback guidance, and actionable follow-ups.

Never mark a runtime or Azure validation task `DONE` from source inspection alone.
