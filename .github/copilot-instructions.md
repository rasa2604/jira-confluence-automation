# Copilot Instructions

This repository root contains several independent, self-contained sample/scratch projects (e.g. `calculator/`, `jira_dashboard/`, `status_report_automation/`, `work/`), each with its own code and dependencies. Treat each top-level project folder as isolated — don't assume shared conventions across them unless a change explicitly spans multiple folders.

The primary tracked initiative is the **Weekly Status Report Generator**, specified in [project_spec.md](../project_spec.md) and broken down in [backlog.md](../backlog.md).

For reusable, format-specific generation rules (e.g. how to generate a weekly status report), see the instruction files indexed in [instructions/main.agent.md](../instructions/main.agent.md). Follow the matching instruction file exactly when a task corresponds to one of its entries.

## Session Rules

- Important! Always follow the instructions in `./instructions/main.agent.md` file.
- It contains links to other files with instructions.
- Load it once at the beginning of a session. Reload it only when context records a compaction and the instruction is no longer present in the active context.
- When reading any instruction file, always read it **completely from first to last line** — never partial reads, never stop in the middle. If a file is long, use a single large-range read rather than multiple small reads.
- If an instruction or skill has already been loaded, and a new request requires reloading them, only reload them if the content has been updated.
- Most often, the skill specifies that you should use scripts in the CLI, so don't load the source files of the skill scripts into the context unless you plan to edit or debug them. Save your tokens.
