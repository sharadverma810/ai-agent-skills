# Application Insights Brownfield Upgrade Skill

This folder contains a platform-neutral Agent Skill for reviewing and upgrading supported C# application hosts from the classic Application Insights SDK 2.x to the Application Insights .NET SDK 3.x path, without switching to the Azure Monitor OpenTelemetry Distro.

## Install in an agent workspace

For a shared project-level location documented by both GitHub Copilot and Cursor, copy this folder to:

```text
.agents/skills/application-insights-brownfield-upgrade/
```

The resulting structure should be:

```text
.agents/
└── skills/
    └── application-insights-brownfield-upgrade/
        ├── SKILL.md
        ├── README.md
        └── references/
            ├── breaking-changes.md
            └── validation-and-report.md
```

Alternative project-level locations:

- GitHub Copilot: `.github/skills/application-insights-brownfield-upgrade/`
- Cursor: `.cursor/skills/application-insights-brownfield-upgrade/`

Supported product surfaces and skill locations can differ. Check the current [GitHub Copilot skill guidance](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) and [Cursor skill documentation](https://cursor.com/docs/skills) for the agent surface you use.

After installation, ask the agent to use `application-insights-brownfield-upgrade` against the API repository. The agent must still have repository access and the required terminal/build/test and (for cloud telemetry verification) Azure Monitor permissions.

A plain GitHub App or custom agent runner that does not implement Agent Skills will not discover this file automatically. Its integration must load `SKILL.md` into the agent's task context and allow the agent to create/update the progress and report files described by the skill.

## Scope

The skill primarily targets supported ASP.NET Core Web APIs and Worker Services, with separate assessment rules for classic ASP.NET `System.Web` hosts. It explicitly does not add `Azure.Monitor.OpenTelemetry.AspNetCore` or `UseAzureMonitor()`.

The workflow is assessment-first: it records the repository state, establishes a baseline, writes a telemetry validation matrix and implementation plan, tracks progress, and produces a final evidence-based report. It requires the agent to stop on unresolved feature or dependency compatibility rather than silently dropping telemetry behavior.

## Compatibility and requirements

| Attribute | Details |
| --- | --- |
| Skill identifier | `application-insights-brownfield-upgrade` |
| Versioning | Versioned as part of the complete repository collection; there is no separate per-skill version. See the [changelog](../../CHANGELOG.md) and [release policy](../../docs/RELEASING.md). |
| Primary use case | Assess and, when supported, upgrade an existing application's classic Application Insights .NET SDK 2.x instrumentation to the compatible SDK 3.x path. |
| Application types | Primarily ASP.NET Core Web APIs and Worker Services. Classic ASP.NET `System.Web` is assessment-only until its separate compatibility path is verified. |
| Language and runtime | C# and .NET. Verify the application's target framework and exact package compatibility against current Microsoft and NuGet guidance at execution time; this skill does not promise a fixed target-framework range. |
| Instrumentation path | Does not migrate to or add the Azure Monitor OpenTelemetry Distro. Existing Distro or mixed instrumentation is out of scope and must be reported rather than converted automatically. |
| Agent format | Agent Skills directory with a `SKILL.md`; required frontmatter fields are `name` and `description`, as defined by the [Agent Skills specification](https://agentskills.io/specification). |
| Agent capabilities | Repository read/write access, terminal access, .NET SDK and NuGet feed access, and the ability to run relevant builds and tests. Azure Monitor access is needed only for authorized live-ingestion validation. |
| Tool compatibility | Intended for tools that implement Agent Skills. GitHub Copilot and Cursor document Agent Skills support, but supported surfaces and install locations vary; custom harnesses must explicitly load `SKILL.md` and referenced files. |
| External access | Current Microsoft migration/support guidance and NuGet metadata are needed when executing an upgrade. Azure access is optional and only needed for authorized cloud validation. |

This table describes the intended scope, not a claim that the skill has been tested on every compatible agent product or application framework.
