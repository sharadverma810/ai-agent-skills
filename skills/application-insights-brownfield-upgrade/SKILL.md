---
name: application-insights-brownfield-upgrade
description: Assess and safely upgrade existing supported .NET C# application hosts using Application Insights .NET SDK 2.x to the compatible 3.x SDK path, preserving the classic Application Insights programming model where possible. Do not replace the application with the Azure Monitor OpenTelemetry Distro.
---

# Application Insights Brownfield Upgrade (.NET / C#)

## 1. Purpose

Use this skill for an **existing supported C# application host** that already sends telemetry to Azure Application Insights through the classic `Microsoft.ApplicationInsights.*` SDK, especially SDK 2.x.

Primary scope is ASP.NET Core Web APIs, but ASP.NET Core Worker Services and classic ASP.NET applications may be assessed and routed to the appropriate implementation path. Do not assume support based only on the target framework; verify the exact SDK packages and Microsoft migration guidance.

The objective is to determine whether an upgrade is appropriate and, when safe, move the application to the current supported **Application Insights .NET SDK 3.x** path while preserving existing behavior and the classic Application Insights API surface wherever it remains supported.

This is a brownfield compatibility and observability-preservation task, not a greenfield instrumentation setup.

### Required outcome

1. Perform a complete repository and telemetry implementation assessment before editing files.
2. Decide whether an upgrade is needed, recommended, blocked, or not applicable, and explain the evidence.
3. Establish a baseline and write a test/validation plan before implementation.
4. Write an ordered implementation plan with trackable task IDs and live status updates.
5. Implement only changes supported by the assessment and migration evidence.
6. Build, test, and validate telemetry as far as the available environment permits.
7. Produce a final report describing all additions, changes, removals, test results, limitations, and remaining actions.

## 2. Scope and non-goals

### In scope

- Supported ASP.NET Core Web APIs and Worker Services.
- Classic ASP.NET applications using `System.Web` and `ApplicationInsights.config`, after compatibility assessment.
- Target frameworks that are supported by the selected Application Insights .NET SDK 3.x stable package set.
- C# source code and the full solution/project dependency graph that contributes to the API process.
- Classic Application Insights SDK packages and APIs, including `TelemetryClient`, `TelemetryConfiguration`, `AddApplicationInsightsTelemetry`, `ILogger`, custom telemetry, sampling, and configuration.
- NuGet PackageReference and Central Package Management (CPM) configurations.
- Regression validation of requests, dependencies, exceptions, traces/logs, custom events, metrics, correlation, sampling, role metadata, and ingestion.

### Explicitly out of scope

- Replacing the SDK with `Azure.Monitor.OpenTelemetry.AspNetCore` or adding `UseAzureMonitor()`.
- A general-purpose OpenTelemetry Distro migration.
- Re-architecting application logging, changing business behavior, redesigning distributed tracing, or upgrading unrelated frameworks/packages.
- Making production deployments, changing Azure resource settings, rotating credentials, or changing workspace retention.
- Treating a successful build as proof that telemetry reaches the intended Application Insights resource.

### Instrumentation-path rule

For this skill, the target is **Application Insights .NET SDK 3.x**, which uses OpenTelemetry and the Azure Monitor exporter internally while retaining most classic Application Insights APIs. It is not the Microsoft Azure Monitor OpenTelemetry Distro.

- Keep the ASP.NET Core registration model based on `AddApplicationInsightsTelemetry(...)` when that is what the application already uses and it remains supported.
- Do not add `builder.Services.AddOpenTelemetry().UseAzureMonitor()`.
- Do not add `Azure.Monitor.OpenTelemetry.AspNetCore` as part of this skill.
- Do not initialize the Distro alongside Application Insights SDK 3.x.
- Do not assume that every classic API or extension point is compatible with 3.x. Prove compatibility from the repository and official migration references.
- Do not mix Application Insights 2.x and 3.x packages in the same application process. Upgrade all applicable Application Insights packages together.

If the application already uses the Azure Monitor OpenTelemetry Distro, stop this skill's migration workflow and report that the repository is on a different instrumentation path. Do not attempt an automatic conversion.

## Quick decision

1. **No Application Insights SDK?** Stop; this skill does not instrument a new application.
2. **Already consistently on supported SDK 3.x?** Perform no redundant migration; assess validation gaps and report.
3. **SDK 2.x in a supported modern ASP.NET Core host?** Assess, validate, plan, then upgrade to the classic-compatible SDK 3.x shim.
4. **Distro or mixed Distro/SDK instrumentation?** Stop and report the out-of-scope instrumentation path.
5. **Classic ASP.NET `System.Web`?** Continue assessment, but route package and configuration changes to the classic-host migration guidance; do not apply ASP.NET Core examples blindly.
6. **Required 2.x behavior cannot be verified on 3.x?** Mark the migration `BLOCKED`; do not silently drop the behavior or switch to the Distro.

## 3. Important date and support-policy clarification

Do not state that Microsoft retires the **.NET Application Insights SDK 2.x packages on March 31, 2027** unless a current, authoritative Microsoft notice explicitly says so.

The supplied Message Center URL about March 31, 2027 currently describes retirement of **Application Insights API keys used to query Application Insights data** and recommends transition to Microsoft Entra ID for querying. That is a query-authentication change; it is not, by itself, a .NET SDK 2.x package-retirement announcement.

The supplied Microsoft SDK support-guidance page gives a general update policy for GA and preview SDKs. It does not establish the specific March 31, 2027 retirement date for .NET SDK 2.x.

When executing this skill:

1. Re-check the current Microsoft Application Insights SDK support guidance and official .NET migration documentation.
2. Re-check the current NuGet stable versions and release dates for the exact packages used by the repository.
3. Distinguish **formal retirement**, **out-of-support status**, **security/advisory requirement**, **recommended upgrade**, and **technical compatibility requirement**.
4. Record the source URL, access date, exact statement, and applicable product/package in the assessment.
5. Treat the query API-key/Entra ID retirement as a separate Azure operational work item when it is relevant. Do not implement it as part of an SDK package upgrade unless explicitly requested.

Do not record a package version as the target merely because it appeared in this skill or another prior assessment. Resolve target package versions during execution and record the current evidence.

## 4. Safety rules for the agent

1. **Read first; edit later.** Do not modify source, project, package, or configuration files during assessment.
2. Inspect `git status` before starting. Never overwrite, discard, stash, reset, or reformat unrelated user changes.
3. Do not commit, push, create a pull request, deploy, or change Azure resources unless separately requested.
4. Do not print, copy into reports, or expose connection strings, instrumentation keys, tokens, secrets, customer data, or production telemetry payloads. Redact secrets in evidence.
5. Do not remove a package merely because its name appears in a generic removal list. Prove which APIs/features it provides in this repository and identify the replacement/validation first.
6. Do not silently alter sampling, log levels, filters, telemetry dimensions, correlation, exception semantics, or data volume.
7. Do not claim “no breaking changes” merely because compilation succeeds. SDK 2.x to 3.x is a major-version migration with documented breaking changes.
8. If a required feature has no verified replacement, stop before making that change. Mark the task `BLOCKED` and explain the decision needed.
9. Do not install preview packages for a production-oriented migration unless the user explicitly requests that path and accepts the risk.
10. Do not run production traffic tests or emit synthetic telemetry to a production resource without explicit authorization.
11. Preserve unrelated dependencies and code. Keep the diff focused on Application Insights migration and necessary compatibility updates.
12. Update the progress tracker after every meaningful task transition, including failures and blockers.

## 5. Execution workflow

Run the phases in order. Do not skip the assessment, baseline, or validation-plan phases.

### Phase 0 — Initialize the work and preserve repository state

1. Identify the repository root, active branch, current commit, solution files, and working-tree state.
2. Record the local date/time, agent/harness name if known, and available .NET SDK information.
3. Identify whether the working tree contains pre-existing modifications. Record the affected paths without copying their contents unnecessarily.
4. Do not change the user's branch or working tree state.
5. Create the following documentation directory unless the repository has a clear existing observability/migration documentation convention:

   `docs/observability/application-insights-brownfield-upgrade/`

6. Create these initial files before implementation:
   - `00-assessment.md`
   - `01-validation-plan.md`
   - `02-implementation-plan.md`
   - `03-progress.md`
   - `04-final-report.md` (initially marked `NOT_STARTED`; complete it at the end)
7. Mark the first task in `03-progress.md` as `IN_PROGRESS` and record the timestamp.

If the repository is read-only or the agent cannot create files, keep equivalent structured artifacts in its task output and clearly report that it could not persist them in the repository.

### Phase 1 — Repository and telemetry assessment (read-only)

#### 1.1 Identify project boundaries

Inspect:

- `*.sln`, `*.slnx`, `*.csproj`, `global.json`.
- `Directory.Build.props`, `Directory.Build.targets`, `Directory.Packages.props`.
- `NuGet.config` / `nuget.config`, `packages.lock.json`, `packages.config` where present.
- `appsettings*.json`, environment-specific settings, `Program.cs`, hosting extensions, startup extensions, and deployment configuration.
- API projects and any referenced/shared projects loaded into the same process.

Confirm each in-scope project's target framework and hosting model. Verify that the framework is compatible with the selected stable SDK 3.x packages. If the repository is not a supported application host, explain the mismatch and stop or route to an appropriate skill.

For a classic ASP.NET `System.Web` application, include web.config transformations, modules/handlers, `ApplicationInsights.config`, HTTP modules, and deployment/runtime behavior in the assessment. Do not assume ASP.NET Core registration or configuration APIs are available.

#### 1.2 Inventory all Application Insights and OpenTelemetry packages

Inspect direct and transitive packages. Use the repository's available .NET CLI commands, for example:

```bash
dotnet --info
dotnet list <api-project.csproj> package --include-transitive
```

Check CPM and imported props/targets; do not rely on `.csproj` files alone.

Search all projects contributing to the API host for at least:

- `Microsoft.ApplicationInsights`
- `Microsoft.ApplicationInsights.AspNetCore`
- `Microsoft.ApplicationInsights.WorkerService`
- `Microsoft.ApplicationInsights.DependencyCollector`
- `Microsoft.ApplicationInsights.WindowsServer`
- `Microsoft.ApplicationInsights.WindowsServer.TelemetryChannel`
- `Microsoft.ApplicationInsights.EventCounterCollector`
- `Microsoft.ApplicationInsights.PerfCounterCollector`
- `Microsoft.Extensions.Logging.ApplicationInsights`
- `Microsoft.ApplicationInsights.NLogTarget`
- `Microsoft.ApplicationInsights.Web`
- Third-party packages such as `Serilog.Sinks.ApplicationInsights` and other Application Insights sinks/adapters.
- `Azure.Monitor.OpenTelemetry.AspNetCore`, `Azure.Monitor.OpenTelemetry.Exporter`, `OpenTelemetry.*`, and other instrumentation packages.

Record package ID, resolved version, source of the version (direct, CPM, transitive, floating), which project/process uses it, and whether it has a supported 3.x counterpart.

Use available package-graph tooling to determine why each transitive dependency exists. Do not force dependency versions to make the graph appear clean.

#### 1.3 Detect the active instrumentation path

Search source and configuration for:

- `AddApplicationInsightsTelemetry`
- `AddApplicationInsightsTelemetryWorkerService`
- `TelemetryClient`
- `TelemetryConfiguration`
- `UseAzureMonitor`
- `AddOpenTelemetry`
- `TracerProvider`, `MeterProvider`, `LoggerProvider`
- `APPLICATIONINSIGHTS_CONNECTION_STRING`
- `ApplicationInsights:ConnectionString`
- Instrumentation key configuration and XML `applicationinsights.config`

Classify the process as one of:

- **Classic Application Insights SDK 2.x** — likely in-scope for assessment/migration.
- **Application Insights SDK 3.x** — do not repeat the 2.x-to-3.x migration; assess version currency and validation gaps.
- **Azure Monitor OpenTelemetry Distro** — out of scope; do not add or migrate instrumentation automatically.
- **Mixed/ambiguous instrumentation** — stop package edits until duplicate providers, duplicate collection, and initialization ownership are understood.
- **No Application Insights SDK** — this is not an upgrade task; report no SDK upgrade is applicable.

Do not infer the active path from one package alone. Cross-check code registration, configuration, and runtime hosting.

#### 1.4 Inventory classic Application Insights APIs and behavior

Search C# and configuration files for the following. Include usages in shared libraries, extension methods, tests, and dependency injection registrations.

**Initialization and configuration**

- `AddApplicationInsightsTelemetry`
- `TelemetryConfiguration.Active`
- `TelemetryConfiguration.CreateDefault`
- `new TelemetryClient()` and all `TelemetryClient` constructors
- `InstrumentationKey`, `ConnectionString`, `APPLICATIONINSIGHTS_CONNECTION_STRING`
- Multiple registrations, custom `IServiceCollection` extensions, static initialization, or service-provider creation during startup

**Telemetry APIs**

- `TrackRequest`, `TrackDependency`, `TrackException`, `TrackTrace`, `TrackEvent`, `TrackMetric`, `TrackAvailability`, `TrackPageView`
- `GetMetric`, `MetricIdentifier`, `MetricConfiguration`, `MetricAggregationScope`
- `StartOperation`, `StopOperation`, `Track(ITelemetry)`
- All overloads that pass custom metric dictionaries

**Extensibility and channels**

- `ITelemetryInitializer`, `TelemetryInitializer`
- `ITelemetryProcessor`, `TelemetryProcessorChainBuilder`
- `ITelemetryModule`, `TelemetryModule`
- `ITelemetryChannel`, `TelemetryChannel`, custom channel implementations
- `TelemetrySinks`, `DefaultTelemetrySink`
- Custom enrichers, filters, processors, correlation handlers, and telemetry tests/mocks

**Options and collection behavior**

- `EnableAdaptiveSampling`, `SamplingTelemetryProcessor`, `AdaptiveSamplingTelemetryProcessor`
- `RequestCollectionOptions`, `DependencyCollectionOptions`
- `EnableQuickPulseMetricStream`, Live Metrics configuration
- `EnableDebugLogger`, developer mode, offline storage, flush behavior
- Request/exception/dependency tracking options and filters

**Logging integrations**

- `ILogger`, `ILogger<T>`, logging provider registrations, category/level filters
- `Microsoft.Extensions.Logging.ApplicationInsights`
- Serilog/NLog/log4net sinks and configuration
- Duplicate log routes (for example, both an Application Insights sink and SDK 3.x automatic `ILogger` collection)
- Structured logging properties, scopes, exception objects, and custom dimensions

#### 1.5 Inspect configuration and secret delivery

Identify where configuration is sourced from without revealing secret values:

- environment variables;
- Azure App Service application settings;
- Key Vault references;
- Azure App Configuration;
- deployment templates/pipelines;
- appsettings files and user secrets (development only).

Record whether a full connection string is supplied at runtime and its source. SDK 3.x requires connection-string configuration; do not silently synthesize a connection string from an instrumentation key or guess a regional ingestion endpoint. Do not hard-code credentials.

#### 1.6 Check external dependencies and vendor compatibility

For every third-party sink or library that references Application Insights 2.x:

1. Identify its exact installed version and dependency constraints.
2. Check the vendor's official release notes/package documentation for SDK 3.x compatibility.
3. Check whether it creates a second telemetry pipeline or duplicates `ILogger` events.
4. Record whether an update/replacement is available and whether its behavior matches the existing one.

If compatibility cannot be verified, do not remove or replace it automatically. Mark the migration as blocked or requiring an explicit design decision.

#### 1.7 Determine upgrade status

Use current authoritative support information, not assumptions or a date copied from an unrelated retirement notice.

Choose one status and justify it:

- `NOT_REQUIRED`: The process already uses a supported, current SDK and the repository has no unmet compatibility/security requirement.
- `RECOMMENDED`: The process uses SDK 2.x and the supported SDK 3.x GA path is available, but the verified support policy does not establish an immediate mandatory retirement.
- `REQUIRED`: An authoritative support notice, security advisory, package end-of-support statement, or verified policy establishes that the current version is unsupported or must be updated.
- `BLOCKED`: A required telemetry feature or dependency has no verified 3.x replacement, or the instrumentation path is mixed/ambiguous.
- `NOT_APPLICABLE`: The API does not use the classic Application Insights SDK.

State clearly whether the reason is a formal retirement, support-policy update, security requirement, or modernization recommendation.

### Phase 2 — Baseline and validation plan (must precede implementation)

Before modifying packages or source code, run and record baseline checks where possible:

1. `dotnet restore`.
2. `dotnet build` for the API project and relevant solution configuration.
3. `dotnet test` for relevant unit/integration test projects.
4. Existing API smoke tests or a small repeatable request set in a non-production environment.
5. Existing telemetry queries or dashboard screenshots/exports, if authorized and available.
6. Current package graph and warnings.

Do not classify baseline failures as migration regressions. Record pre-existing failures separately.

Create `01-validation-plan.md` with a test matrix. Each row must include: test ID, telemetry signal, existing behavior/baseline, test method, expected result, evidence required, environment, owner/status, and pass/fail/blocker criteria.

#### Required telemetry validation matrix

At minimum, assess applicability and define validation for:

| Signal / capability | Validation requirement |
|---|---|
| Inbound HTTP requests | Request count, name/route, result code, success/failure, duration, role name/instance, operation ID. |
| Unhandled exceptions | Exception count, type, message/stack availability, correlation to the failed request, no duplicate exception records. |
| `ILogger` logs | Trace count, severity mapping, category, message template/structured properties, scopes/custom dimensions, exception details, configured filters. |
| Custom `TrackTrace` / `TrackEvent` | Event/trace names, properties, dimensions, timestamps, operation correlation. |
| Custom metrics | Metric name/value/dimensions, aggregation, valid OTel instrument naming, expected ingestion behavior. |
| Outbound HTTP dependencies | Target/dependency name, duration, result/status, success, trace correlation. |
| SQL dependencies | Dependency collection, target/type, duration, result, correlation; redact query parameters or sensitive SQL data. |
| Other dependencies | Validate only the technologies actually used, such as Redis, messaging, Cosmos DB, or third-party clients. |
| Distributed trace | Confirm parent/child operation IDs across API and downstream calls where the application already propagates context. |
| Sampling | Compare effective rates and correlated request/dependency/log behavior with the baseline; no unapproved sampling change. |
| Role/environment metadata | Cloud role name, role instance, deployment/environment labels and custom dimensions remain correct. |
| Live Metrics | Validate only if currently enabled and operationally required. |
| Offline/retry/flush behavior | Validate only where currently relied on; document exporter/batching behavior and shutdown behavior. |
| Volume/duplication | Compare requests, dependencies, traces, exceptions, events and metrics against baseline; investigate missing or duplicated telemetry. |

For capabilities absent from the repository, mark `NOT_APPLICABLE` and explain why. Do not add new features simply to make every row pass.

#### Baseline and post-upgrade evidence

Where the team has authorized access, capture the same test workload and comparable time windows before and after. Avoid claiming exact numerical equality where sampling, traffic mix, batching, or ingestion latency differs. Compare signal presence, representative payload shape, correlation, dimensions, severity, and unexpected volume shifts.

Useful Azure Monitor / Application Insights KQL examples (adjust table/column names to the actual workspace schema and never include secrets):

```kusto
requests
| where timestamp > ago(30m)
| summarize RequestCount=count(), Failed=countif(success == false)
    by bin(timestamp, 5m), cloud_RoleName
| order by timestamp asc
```

```kusto
traces
| where timestamp > ago(30m)
| summarize TraceCount=count(), ErrorOrCritical=countif(severityLevel >= 3)
    by bin(timestamp, 5m), cloud_RoleName, severityLevel
| order by timestamp asc
```

```kusto
exceptions
| where timestamp > ago(30m)
| summarize ExceptionCount=count()
    by bin(timestamp, 5m), cloud_RoleName, type
| order by timestamp asc
```

```kusto
dependencies
| where timestamp > ago(30m)
| summarize DependencyCount=count(), Failed=countif(success == false)
    by bin(timestamp, 5m), cloud_RoleName, type, target
| order by timestamp asc
```

For one known test operation, inspect its end-to-end correlation:

```kusto
union withsource=tableName requests, dependencies, traces, exceptions
| where timestamp > ago(2h)
| where operation_Id == "<known-test-operation-id>"
| project timestamp, tableName, name, message, target, resultCode,
          success, severityLevel, operation_Id, operation_ParentId
| order by timestamp asc
```

If a workspace uses a different schema or table, adapt the query and record the adaptation. Never invent operation IDs or claim results without executing the query.

#### Validation limitations

A local build or unit test cannot prove Azure ingestion. If Azure credentials, network access, a non-production resource, or query permissions are unavailable, mark cloud validation `BLOCKED_EXTERNAL_ACCESS` or `NOT_RUN` and provide the exact manual steps needed. Do not claim telemetry was verified in Azure.

### Phase 3 — Implementation planning and decision gate

Create `02-implementation-plan.md` only after the assessment and validation plan are complete.

Each task must have:

- a stable task ID (for example `PKG-01`, `CFG-01`, `API-01`, `LOG-01`, `TEST-01`);
- description and affected paths;
- reason/evidence;
- prerequisite tasks;
- expected behavior preserved;
- risk level (`LOW`, `MEDIUM`, `HIGH`);
- validation/evidence needed;
- status (`NOT_STARTED`, `IN_PROGRESS`, `DONE`, `BLOCKED`, `NOT_APPLICABLE`);
- last-updated timestamp;
- completion evidence or blocker details.

Do not begin implementation until:

1. The active instrumentation path is known.
2. All in-process Application Insights package references (direct and transitive) are understood.
3. Required and optional telemetry behavior has a validation plan.
4. Every known breaking change has a proposed resolution or is explicitly marked as a blocker.
5. The baseline has been recorded or the reason it cannot be captured is documented.

If the migration requires behavior changes, replacement of custom processors/initializers, changes to sampling semantics, loss of a telemetry feature, or a third-party sink change that cannot be verified, mark the affected tasks `BLOCKED`. Do not guess or silently proceed. An agent may continue with independent low-risk tasks only when doing so cannot leave the process with a mixed 2.x/3.x dependency graph or partially initialized telemetry pipeline.

### Phase 4 — Implement the SDK 3.x migration

Implement only the tasks approved by the assessment and implementation plan.

#### 4.1 Resolve the target stable package version

1. Query the current NuGet Gallery or NuGet v3 package metadata and official Microsoft release notes.
2. Select the latest stable GA version compatible with every in-scope target framework and hosting model.
3. Do not select `-preview`, `-beta`, `-rc`, or floating wildcard versions for a production upgrade unless explicitly authorized.
4. Record package ID, selected version, date checked, release status, target frameworks, and source URL.
5. Use one consistent SDK 3.x version for applicable Microsoft Application Insights packages in the same process. Respect compatible dependency constraints and centrally managed versions.

Load `references/breaking-changes.md` for a repository-specific API and package review. Load `references/validation-and-report.md` for the detailed validation matrix and completion evidence. Do not copy a package version or replacement into code without verifying NuGet metadata and the official migration guidance at execution time.

#### 4.2 Update package references safely

- Update the existing ASP.NET Core Application Insights package to the verified stable 3.x version.
- Update any other in-process Microsoft Application Insights packages that are part of the same process to compatible 3.x versions together.
- Check the complete transitive dependency graph after the update.
- Do not leave a mixture of Application Insights 2.x and 3.x package versions in one application process.
- Remove an incompatible 2.x package only after documenting the code/configuration that uses it, its supported replacement (if any), and a validation case.
- Do not remove unrelated packages or make unrelated framework upgrades.
- Update `Directory.Packages.props`, project files, lock files and generated restore artifacts using the repository's established package-management workflow.

Some 2.x packages do not have 3.x counterparts. The official migration guidance identifies packages/features that are integrated into the 3.x ASP.NET Core/WorkerService packages, discontinued, or replaced through OpenTelemetry APIs. Verify each one individually. In particular, do not treat a discontinued collector as safely replaced unless its existing function is understood and the required telemetry is validated.

#### 4.3 Preserve the existing SDK registration model

For an ASP.NET Core API using the classic SDK, retain the `AddApplicationInsightsTelemetry(...)` registration approach where compatible. Do not add `UseAzureMonitor()` or the Azure Monitor OpenTelemetry Distro.

Example shape only (do not overwrite repository-specific options blindly):

```csharp
builder.Services.AddApplicationInsightsTelemetry(options =>
{
    // Read the connection string from the application's existing
    // configuration/secret provider. Do not hard-code it here.
    options.ConnectionString =
        builder.Configuration["ApplicationInsights:ConnectionString"];
});
```

If the application already binds configuration through appsettings/environment variables/Key Vault/App Configuration, preserve that approach and avoid adding a second source or duplicate registration. Confirm the connection string is non-empty at runtime without writing its value to logs. SDK 3.x requires a connection string.

Do not move registration code, change dependency injection lifetimes, or introduce a second telemetry provider unless the assessment proves it is necessary.

#### 4.4 Resolve documented breaking changes explicitly

Review the current official breaking-change and migration guides. At minimum, search for and assess the following known 2.x-to-3.x changes:

| 2.x usage / feature | 3.x concern and required agent action |
|---|---|
| `TelemetryClient()` parameterless constructor | Removed. Use an explicitly configured `TelemetryConfiguration` and `TelemetryClient(config)` where a manually created client is necessary. Prefer the existing DI-managed client where appropriate. |
| `TelemetryConfiguration.Active` | Removed. Replace only after understanding the application's initialization/lifetime behavior. |
| `InstrumentationKey` property / key-only configuration | Use a configured `ConnectionString`. Do not guess ingestion endpoint or credentials. |
| `TrackPageView` | Removed in .NET SDK 3.x. Determine whether the API actually uses it and choose an explicitly approved semantic replacement; do not silently change page-view semantics. |
| `TrackEvent`, `TrackException`, `TrackAvailability` overloads with custom metric dictionaries | Metrics overloads removed. Track metric values separately and preserve dimensions/meaning through a reviewed change. |
| `GetMetric` overloads with `MetricConfiguration` or `MetricAggregationScope` | Removed/simplified. Review aggregation and naming semantics before updating. |
| Metric names/namespaces containing spaces or unsupported characters | SDK 3.x uses OpenTelemetry instrument name syntax. Inventory static and dynamic names; plan compatibility-safe renames and consumer/dashboard updates before changing them. |
| `TelemetryInitializers` / `ITelemetryInitializer` | Removed from the SDK public extension model. Map each initializer's behavior to resource/global properties or an OpenTelemetry processor only when required and tested. |
| `TelemetryProcessors` / `ITelemetryProcessor` / processor chain | Classic pipeline is removed. Map filtering/enrichment behavior to an appropriate OpenTelemetry processor or supported SDK option; preserve ordering and semantics. |
| `ITelemetryChannel` / `TelemetryChannel` / custom channel | Classic channel abstraction removed. Review custom buffering, sending, retry, offline storage, flush, and test assumptions. Use supported exporter/test mechanisms only after validating behavior. |
| `EnableAdaptiveSampling` and classic sampling processors | Removed/replaced by `SamplingRatio` or `TracesPerSecond`; sampling semantics are not identical. Preserve the agreed rate/exception/log behavior and test volume. |
| `RequestCollectionOptions` / `DependencyCollectionOptions` | Removed in 3.x. Confirm whether the old settings were relying on behavior now provided internally by OpenTelemetry; document any unsupported legacy correlation requirements. |
| `Microsoft.Extensions.Logging.ApplicationInsights` | No 3.x package is provided. The ASP.NET Core/WorkerService SDK 3.x packages automatically collect `ILogger` logs; remove the old adapter only after validating log severity, filters, scopes, structured fields, exceptions, and duplication. |
| Dependency/event/performance counter packages | Some 2.x packages are discontinued, integrated into SDK 3.x, or have no direct replacement. Map exact existing usage and test it. |
| Third-party Application Insights sinks | Vendor compatibility is package/version-specific. Do not assume compatibility; update, replace, or block based on official vendor evidence. |

Do not copy code samples from a generic migration guide without adapting them to the repository's actual DI, options, configuration, and logging setup.

#### 4.5 Preserve logging behavior

Treat logs as a first-class migration requirement.

- Inventory all logger providers, filters, minimum levels, category filters, structured properties, scopes, exception handling, enrichers, and sinks.
- Determine whether logs are currently emitted through `Microsoft.Extensions.Logging.ApplicationInsights`, a Serilog/NLog sink, `TelemetryClient.TrackTrace`, or multiple paths.
- Confirm the SDK 3.x ASP.NET Core package's automatic `ILogger` collection does not duplicate logs already sent by a third-party sink.
- Keep the required severity mapping, message text/template, exception stack, correlation identifiers, environment/role context, and useful structured properties.
- Do not lower or raise log levels to make a test pass.
- Understand that trace-based log sampling can cause logs associated with a sampled-out trace to be filtered. Inspect `EnableTraceBasedLogsSampler` and effective sampling behavior if relevant.
- Verify the actual ingestion behavior; a log visible in local console output is not proof it reached Application Insights.

#### 4.6 Preserve correlation and dependency tracking

- Validate W3C trace-context propagation for inbound requests and outbound HTTP/SQL calls.
- Do not introduce duplicate HTTP/SQL instrumentation.
- If an existing custom `Activity`, `DiagnosticSource`, or OpenTelemetry provider exists, establish ownership and avoid duplicate spans.
- Preserve custom parent/child span relationships and tags where possible.
- If the API publishes/consumes messaging or accesses Cosmos DB, Redis, or other dependencies, test only those integrations actually present and used by the service.

### Phase 5 — Build, test, and post-upgrade validation

After each implementation task, update `03-progress.md` with status, timestamp, files changed, commands/tests run, and outcome.

Run at least:

```bash
dotnet restore <solution-or-project>
dotnet build <solution-or-project> --no-restore
dotnet test <solution-or-project> --no-build
```

Use the actual solution, configurations, target framework, and repository scripts. If a command is not applicable, record why. Do not hide warnings; compare new warnings with baseline and investigate package downgrade, binding, dependency, analyzer, and obsolete API warnings.

Then execute the validation plan:

1. Run unit and integration tests.
2. Run non-production API smoke tests for representative success and failure routes.
3. Generate test-only trace, event, metric, exception, and structured log records only where authorized.
4. Validate request/dependency/exception/log correlation.
5. Validate severity, dimensions, role metadata, environment, sampling, and duplicate collection.
6. Query the intended Application Insights resource using authorized access and the same KQL/workload where possible.
7. Compare pre- and post-upgrade signal presence and normalized volume. Explain differences caused by SDK semantics, sampling, or traffic rather than hiding them.
8. Inspect self-diagnostics/exporter errors where available.
9. Confirm no 2.x Application Insights package remains in the API process dependency graph and no Azure Monitor OTel Distro was accidentally introduced.
10. Confirm no telemetry credentials or sensitive payloads were added to source code, reports, logs, or test fixtures.

Do not declare the upgrade complete while a required test is failing or a required telemetry signal is unverified. Distinguish code/build validation from live Azure ingestion validation.

### Phase 6 — Final report and closure

Complete `04-final-report.md` and set outstanding task statuses in `03-progress.md`.

The final report must include:

1. **Executive result** — `COMPLETED`, `PARTIALLY_COMPLETED`, `BLOCKED`, `NOT_REQUIRED`, or `NOT_APPLICABLE`.
2. **Repository identity** — API project path, target framework, branch/commit, agent/harness, date.
3. **Initial assessment** — active instrumentation path, package versions, upgrade decision, support-policy evidence, and whether the March 31, 2027 notice applied.
4. **Before/after package inventory** — direct/transitive package changes and resolved versions.
5. **Code/configuration changes** — additions, updates, removals, and why each was needed.
6. **Compatibility map** — each detected 2.x API/extension point and its resolution: retained, updated, replaced, not used, or blocked.
7. **Logging results** — logger providers, severity, scopes/properties, exceptions, correlation, duplication and sampling results.
8. **Telemetry validation matrix** — status/evidence for requests, dependencies, exceptions, traces/logs, events, metrics, sampling, role metadata, and any applicable service-specific spans.
9. **Automated test results** — exact commands and pass/fail counts; identify baseline failures separately.
10. **Azure validation results** — resource/environment used, time window, queries and findings, or an explicit statement that cloud validation could not be performed.
11. **Risk and limitations** — known semantic changes, unsupported features, unverified third-party compatibility, blocked tasks, and operational follow-ups.
12. **Files changed** — paths and concise explanation; do not dump secrets or customer data.
13. **Rollback guidance** — restore package/configuration/source changes using version control and the team's release process; note any external Azure changes (the skill should not make such changes).
14. **Next steps** — only actionable remaining tasks with owner/status if known.

Never mark a task `DONE` based only on code inspection when the task required a runtime or Azure validation. Use `BLOCKED` or `NOT_RUN` with a clear reason when evidence is unavailable.

## 6. Progress tracker format

Maintain `03-progress.md` as the single source of truth for live status. Update it after every task starts, completes, fails, or becomes blocked. Keep both the plan and tracker consistent.

Use this structure:

```markdown
# Application Insights Upgrade — Progress

- Overall status: IN_PROGRESS
- Last updated: <ISO-8601 timestamp with timezone>
- Repository: <repo name/path>
- API project: <project path>
- Branch/commit: <branch> / <short SHA>
- Agent/harness: <name or Unknown>

| Task ID | Phase | Task | Status | Risk | Last updated | Evidence / blocker |
|---|---|---|---|---|---|---|
| ASSESS-01 | Assessment | Identify project and instrumentation path | NOT_STARTED | LOW | <timestamp> | |
| ASSESS-02 | Assessment | Inventory packages and classic API usage | NOT_STARTED | MEDIUM | <timestamp> | |
| BASE-01 | Baseline | Record restore/build/test baseline | NOT_STARTED | LOW | <timestamp> | |
| VAL-01 | Validation | Create telemetry regression plan | NOT_STARTED | MEDIUM | <timestamp> | |
| PLAN-01 | Planning | Resolve breaking-change decisions | NOT_STARTED | HIGH | <timestamp> | |
| PKG-01 | Implementation | Update compatible package graph | NOT_STARTED | HIGH | <timestamp> | |
| CODE-01 | Implementation | Apply reviewed code/config changes | NOT_STARTED | HIGH | <timestamp> | |
| TEST-01 | Validation | Build and automated test suite | NOT_STARTED | MEDIUM | <timestamp> | |
| TELEMETRY-01 | Validation | Verify runtime and Azure telemetry | NOT_STARTED | HIGH | <timestamp> | |
| REPORT-01 | Closure | Complete final evidence report | NOT_STARTED | LOW | <timestamp> | |
```

Add or split tasks to match actual repository findings. Do not delete task history; add a note if a task is superseded. Use timestamps in ISO 8601 with timezone. If the harness supports live progress messages, send concise updates at meaningful milestones as well as updating this file.

## 7. Decision rules

- If the API is already on the latest supported SDK 3.x GA, do not perform a redundant major-version migration. Assess validation gaps and recommend only necessary follow-ups.
- If the API uses SDK 2.x and SDK 3.x is a stable compatible target, an upgrade may be recommended, but do not label it a mandatory March 2027 retirement unless Microsoft says so explicitly.
- If the API uses Distro or mixed SDK/Distro instrumentation, stop and report the out-of-scope instrumentation path.
- If SDK 3.x requires removal of a package with no equivalent behavior and that behavior matters to the service, mark the migration blocked pending a design decision.
- If a third-party sink has no confirmed SDK 3.x compatibility, do not assume it works and do not silently delete it.
- If only code/build tests can run, report a partial result. Do not claim full logs or Azure ingestion are validated.
- Prefer the smallest set of changes that safely achieves the agreed upgrade.

## 8. Authoritative references

Re-check these sources at execution time; documentation and NuGet versions can change.

For repository-focused implementation details, use:

- `references/breaking-changes.md`
- `references/validation-and-report.md`

### Microsoft support and migration references

- Application Insights SDK support guidance: https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/app-insights/telemetry/sdk-support-guidance
- Microsoft migration guide (classic SDK to OTel-based implementations): https://learn.microsoft.com/en-us/azure/azure-monitor/app/migrate-to-opentelemetry
- Application Insights .NET SDK 2.x to 3.x migration guidance: https://github.com/microsoft/ApplicationInsights-dotnet/blob/main/MigrationGuidance.md
- Application Insights .NET SDK 2.x to 3.x breaking changes: https://github.com/microsoft/ApplicationInsights-dotnet/blob/main/BreakingChanges.md
- Application Insights .NET SDK repository and release notes: https://github.com/microsoft/ApplicationInsights-dotnet

### Package references

- `Microsoft.ApplicationInsights.AspNetCore` on NuGet: https://www.nuget.org/packages/Microsoft.ApplicationInsights.AspNetCore
- `Microsoft.ApplicationInsights` on NuGet: https://www.nuget.org/packages/Microsoft.ApplicationInsights
- `Microsoft.ApplicationInsights.WorkerService` on NuGet: https://www.nuget.org/packages/Microsoft.ApplicationInsights.WorkerService

### Supplied Azure Message Center references

- Application Insights Azure updates: https://msmessagecenter.com/services/azure/application-insights/
- Entra ID transition for querying Application Insights (March 31, 2027): https://msmessagecenter.com/AZtransition-to-azure-ad-to-query-data-from-azure-monitor-application-insights-by-31-march-2026/

The Message Center Entra ID notice concerns query API-key retirement. Keep that work separate from the .NET SDK package migration unless the repository assessment establishes an explicit connection.

## 9. Definition of done

The task can be marked `COMPLETED` only when all of the following are true:

- Repository assessment, baseline, validation plan, and implementation plan are recorded.
- Target SDK version was verified as stable GA and compatible with every in-scope target framework at execution time.
- Application Insights packages in the API process are consistent and no unsupported 2.x dependency remains.
- No Azure Monitor OpenTelemetry Distro was added and the process has one clearly understood Application Insights initialization path.
- Detected breaking changes have reviewed resolutions; no required feature was silently dropped.
- Existing request, dependency, exception, logs, custom telemetry, correlation, role metadata and sampling behavior passed the applicable validation plan.
- Build and automated test results are recorded, with pre-existing failures separated from new failures.
- Azure ingestion was verified in a non-production environment, or the final result is explicitly `PARTIALLY_COMPLETED` because cloud validation was unavailable.
- Progress tracker and final report are complete and consistent.
- Diff is focused, user changes are preserved, and no secrets were exposed.
