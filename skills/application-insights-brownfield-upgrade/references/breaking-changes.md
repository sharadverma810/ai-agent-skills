# Application Insights SDK 2.x to 3.x Breaking-Change Checklist

Re-check the official migration and breaking-change guides before applying each item. This checklist is for discovery and decision-making, not a list of unconditional changes.

## Package and hosting

| 2.x usage or package | 3.x action |
|---|---|
| `Microsoft.ApplicationInsights` / ASP.NET Core / WorkerService packages | Upgrade applicable packages together to a verified stable 3.x set; do not mix generations. |
| `Microsoft.ApplicationInsights.DependencyCollector`, `WindowsServer`, telemetry channel, performance/event counters | Verify whether each package is no longer needed, is integrated, or is discontinued. Remove only after behavior and validation are understood. |
| `Microsoft.Extensions.Logging.ApplicationInsights` | Remove only after confirming SDK 3.x automatically collects and preserves the repository's required `ILogger` behavior. |
| Third-party Serilog/NLog/log4net/Application Insights adapters | Check the vendor's current SDK 3.x compatibility; block if it cannot be confirmed. |
| Classic ASP.NET `System.Web` and `ApplicationInsights.config` | Use classic-host migration guidance. Do not assume ASP.NET Core DI, `Program.cs`, or `AddApplicationInsightsTelemetry` APIs are applicable. |

## APIs and behavior

| 2.x usage | 3.x concern |
|---|---|
| `TelemetryConfiguration.Active` / parameterless `TelemetryClient` | Replace only after reviewing lifetime and initialization behavior; prefer DI-managed clients. |
| Instrumentation-key-only configuration | Supply a full connection string from the existing secure configuration mechanism. |
| `TrackPageView` | It may be removed. Determine whether the API actually needs server-side page-view semantics before choosing an approved replacement. |
| `TrackEvent` / `TrackException` / `TrackAvailability` overloads containing metric dictionaries | Track numeric values separately through the supported metric API. Preserve dimensions and intended aggregation. |
| `GetMetric` and custom metric aggregation configuration | Review OTel instrument naming and aggregation semantics; update dashboards and tests deliberately. |
| `ITelemetryInitializer` / `ITelemetryProcessor` / processor chain | Map behavior to resource attributes or a supported OpenTelemetry processor only after reviewing ordering and semantics. |
| `ITelemetryChannel` / custom channel | Review flush, retry, buffering, offline storage, and test assumptions. Use supported exporter/test mechanisms. |
| `EnableAdaptiveSampling` / classic adaptive sampling processors | `TracesPerSecond` or `SamplingRatio` is not necessarily semantically identical. Preserve the agreed behavior and test volume. |
| `RequestCollectionOptions` / `DependencyCollectionOptions` | Confirm whether existing behavior is now built into OpenTelemetry instrumentation or is no longer supported. |
| `ILogger.BeginScope` | Verify scopes, structured fields, severity, exceptions, filters, and duplicate collection after SDK 3.x initialization. |
| Custom `TrackMetric` names | Verify OTel instrument-name constraints and consumer/dashboard compatibility before renaming. |

Do not create an OpenTelemetry Distro registration or call `UseAzureMonitor()` as part of this migration.
