---
description: Index of available instruction files in this directory.
---

# Main

This file lists the instruction files available in [instructions/](.) and what each one is for.

## Instruction Catalog

- [create-status-report.agent.md](./create-status-report.agent.md) — Generates a weekly status report in Markdown with Accomplishments, Blockers, and Next Week sections (bullet points only, 20-line max, professional tone, no fluff words).
- [`./instructions/creating-instructions/SKILL.md`](./creating-instructions/SKILL.md) — Create, update, and organize tool-agnostic instructions and set up IDE entry points for Copilot, Cursor, or Claude Code.
  + Keywords: create instruction, update instruction, capture workflow, bootstrap instructions, instruction catalog
- [`./instructions/create-unit-tests.agent.md`](./create-unit-tests.agent.md) — Creates focused, maintainable unit tests with boundary, failure, and mocked-dependency coverage.
  + Keywords: unit test, unit testing, create test, test behavior, pytest
- [`./instructions/create-documentation.agent.md`](./create-documentation.agent.md) — Creates accurate, task-oriented project documentation from verified source and requirements.
  + Keywords: documentation, README, usage guide, architecture overview, docstrings
- [`./instructions/create-mock-fixtures.agent.md`](./create-mock-fixtures.agent.md) — Creates realistic, deterministic mock data and reusable fixture patterns for development and unit tests.
  + Keywords: mock fixture, mock data, fixture reuse, shared fixture, sample data
- [`./instructions/calculate-compound-interest.agent.md`](./calculate-compound-interest.agent.md) — Calculates compound interest using the command-line calculator.
  + Keywords: compound interest, compounded monthly, interest earned, final balance
- [`./instructions/use-create-jira-jql.agent.md`](./use-create-jira-jql.agent.md) — Retrieves Jira Cloud issues in active sprints or updated in the last seven days.
  + Keywords: fetch Jira issues, active sprint issues, recently updated Jira issues
- [`./instructions/validate-instructions.agent.md`](./validate-instructions.agent.md) — Validates instruction files for SRP compliance, extracts action items from project documents, and checks Markdown formatting consistency.
  + Keywords: validate instructions, SRP check, action items, markdown formatting, consistency check

When adding a new instruction file to this directory, add a corresponding entry to the list above.
