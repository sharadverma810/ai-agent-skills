# Application Insights Brownfield Upgrade Skill

This folder contains a platform-neutral Agent Skill for reviewing and upgrading supported C# application hosts from the classic Application Insights SDK 2.x to the Application Insights .NET SDK 3.x path, without switching to the Azure Monitor OpenTelemetry Distro.

## Install in an agent workspace

For a shared project-level location supported by both GitHub Copilot Agent Skills and Cursor Agent Skills, copy this folder to:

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

After installation, ask the agent to use `application-insights-brownfield-upgrade` against the API repository. The agent must still have repository access and the required terminal/build/test and (for cloud telemetry verification) Azure Monitor permissions.

A plain GitHub App or custom agent runner that does not implement Agent Skills will not discover this file automatically. Its integration must load `SKILL.md` into the agent's task context and allow the agent to create/update the progress and report files described by the skill.

## Scope

The skill primarily targets supported ASP.NET Core Web APIs and Worker Services, with separate assessment rules for classic ASP.NET `System.Web` hosts. It explicitly does not add `Azure.Monitor.OpenTelemetry.AspNetCore` or `UseAzureMonitor()`.

The workflow is assessment-first: it records the repository state, establishes a baseline, writes a telemetry validation matrix and implementation plan, tracks progress, and produces a final evidence-based report. It requires the agent to stop on unresolved feature or dependency compatibility rather than silently dropping telemetry behavior.
