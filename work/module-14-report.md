# Module 14 Completion Report

## Backlog Contents

```markdown
# Implementation Backlog: Weekly Status Report Generator

Source: [project_spec.md](./project_spec.md)

Phasing notes (per clarifying answers):
- Core Features start with the **report template/renderer** (built against mock data) so output structure is validated before wiring real Jira data.
- Mock/sample Jira data fixtures are included to unblock local development before real Jira credentials/access are available.
- Testing phase is **unit tests only** (no integration/e2e tests against a live Jira instance in this pass).
- Sensible **default thresholds** for On Track/At Risk/Delayed are implemented now as configurable values; final calibration with real sprint data remains a follow-up with the PM (see Section 13 of the spec).
- Documentation covers README/setup, a PM usage guide, and an architecture overview (no standalone config-reference doc; config values are covered inline in the README/architecture doc).
- MVP cutline: build all sections/outputs described in the spec (no additional de-scoping beyond what Section 5 already excludes).

## MCP and custom workflow assessment

- **MCP**: A currently configured MCP server directly covers the task's required operation.
- **custom skill**: No currently configured MCP server covers the required operation; project-specific code, tests, documentation, or decisions are needed. This label does not require creating a new skill when normal development tools or existing instructions suffice.
- The workspace [MCP configuration](./.vscode/mcp.json) includes `echo-windows`, a sample echo server that does not cover this backlog, and the official Atlassian MCP server.
- Atlassian MCP can assist with Jira Cloud searches after authorization; its connection and site access have not yet been verified, and it does not replace the standalone Jira client. Filesystem MCP is not configured; ordinary workspace file tools are not MCP servers.
- Pylance MCP can assist Python analysis and diagnostics, but does not implement application behavior or replace the required unit-test suite.
- Existing project instructions for [unit tests](./instructions/create-unit-tests.agent.md), [fixtures](./instructions/create-mock-fixtures.agent.md), and [documentation](./instructions/create-documentation.agent.md) may guide custom work.

---

## Phase 1: Setup

- [ ] Initialize project structure (package/module layout, e.g. `src/`, `tests/`, `templates/`, `reports/`, `data/`, `charts/`) (custom skill) ([GitHub Issue #1](https://github.com/rasa2604/jira-confluence-automation/issues/1))
- [ ] Set up dependency management (`requirements.txt` or `pyproject.toml`) with: `requests`, `python-dotenv`, `matplotlib`, a templating engine (e.g. `Jinja2`), a Markdown/HTML conversion lib, `pytest` (custom skill) ([GitHub Issue #2](https://github.com/rasa2604/jira-confluence-automation/issues/2))
- [ ] Create `.env.example` documenting required values: `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_PROJECT_KEY` (custom skill) ([GitHub Issue #3](https://github.com/rasa2604/jira-confluence-automation/issues/3))
- [ ] Add/update `.gitignore` to exclude `.env`, virtual environment folders, `__pycache__`, and other local artifacts (custom skill) ([GitHub Issue #4](https://github.com/rasa2604/jira-confluence-automation/issues/4))
- [ ] Create a central config module that loads `.env` values and exposes configurable settings: project key, report period, At Risk/Delayed thresholds (so nothing is hardcoded per Section 11) (custom skill) ([GitHub Issue #5](https://github.com/rasa2604/jira-confluence-automation/issues/5))
- [ ] Establish logging and error-handling conventions to be reused across modules (e.g. consistent exception types, actionable error messages) (custom skill) ([GitHub Issue #6](https://github.com/rasa2604/jira-confluence-automation/issues/6))
- [ ] Scaffold empty modules for the 6 suggested components: Jira client, metrics/status engine, chart generator, report renderer, archive writer, CLI entry point (custom skill) ([GitHub Issue #7](https://github.com/rasa2604/jira-confluence-automation/issues/7))

## Phase 2: Core Features

### 2.1 Mock data (unblock development without live Jira access)
- [ ] Create sample/mock Jira issue + sprint fixture data mirroring the real Jira Cloud REST v3 / Agile API response shape (key, summary, status, assignee, status category, story points, flagged/blocked indicator, sprint, due date, issue type, timestamps) (custom skill)
- [ ] Create sample active-sprint metadata (name, start/end dates, committed vs. completed story points) and a couple of historical sprints for later trend use (custom skill)

### 2.2 Report template & renderer (built first, against mock data)
- [ ] Design the Markdown/HTML template covering the 6 required sections in order: Executive Summary, Sprint Progress, Completed This Week, In Progress, Planned for Next Week, Blockers/Impediments/Risks (custom skill)
- [ ] Implement report renderer that fills the template from a single computed data model (so Markdown and HTML outputs stay in sync per Section 7) (custom skill)
- [ ] Implement audience-appropriate summarization for "Completed This Week" (feature/outcome level, not raw ticket lists) (custom skill)
- [ ] Implement Executive Summary generation (1–2 sentence overall status + RAG/On Track-At Risk-Delayed label) (custom skill)
- [ ] Implement Blockers section rendering (flagged/blocked issues with owner and age) (custom skill)
- [ ] Render outputs to `reports/status_report_YYYY-MM-DD.md` and an equivalent HTML email body (custom skill)

### 2.3 Chart generator
- [ ] Implement burndown chart generation (completed vs. ideal burndown over the sprint) using `matplotlib`, output as a static PNG (custom skill)
- [ ] Wire chart image embedding into both the Markdown and HTML report outputs (custom skill)

### 2.4 Metrics / status engine
- [ ] Implement sprint completion % calculation (completed story points ÷ committed story points) (custom skill)
- [ ] Implement overdue item detection (past due date, not done) (custom skill)
- [ ] Implement blocked/flagged item detection (`status = "Blocked"` OR Flagged indicator) (custom skill)
- [ ] Implement On Track / At Risk / Delayed classification combining completion % vs. time elapsed, overdue count, blocked/flagged count, and proximity to milestones/due dates (custom skill)
- [ ] Define sensible default configurable thresholds for the classification (clearly marked as defaults pending PM calibration per Section 13) (custom skill)

### 2.5 Archive writer
- [ ] Implement saving of each generated report (Markdown + HTML) to the local `reports/` archive, one file per week (custom skill)
- [ ] Implement persistence of underlying sprint metrics snapshot (committed/completed points, sprint dates, computed status) to a lightweight local store (JSON/CSV/SQLite), keyed by week, to support future trend comparisons (custom skill)

### 2.6 Jira client module
- [ ] Implement Basic Auth (email + API token) HTTPS client for Jira Cloud REST API v3 (custom skill)
- [ ] Implement issue fetch via JQL for the configured project key, scoped to the current/active sprint plus recently updated issues (custom skill)
- [ ] Implement Agile API calls to fetch active sprint metadata and historical sprint data for the project board (custom skill)
- [ ] Implement assignee/team discovery from all assignees on the project board (no hardcoded roster) (custom skill)

### 2.7 CLI entry point
- [ ] Implement `generate_report.py` CLI that orchestrates: fetch data (or mock) → compute metrics/status → generate chart → render report → archive output (custom skill)
- [ ] Ensure CLI clearly marks output as a **draft** for PM review/edit before distribution (no auto-send, per Section 8) (custom skill)
- [ ] Print the generated file path(s) and a concise run summary to the console (custom skill)

## Phase 3: Integration

- [ ] Resolve the actual "Story Points" custom field ID for `EPMCDMETST` via Jira's `/field` API and wire it into config (Section 3 / Section 13 open item) (custom skill)
- [ ] Implement report period computation (Monday–Friday of the current week relative to the run date) and thread it through JQL queries and template date formatting (custom skill)
- [ ] Replace mock data fixtures with live Jira Client output across the metrics engine, chart generator, and report renderer end-to-end (custom skill)
- [ ] Verify the burndown chart consumes live committed/completed story point data from the Jira Client rather than mock data (custom skill)
- [ ] Implement clear, actionable error handling for Jira API failures (auth/401, network errors, rate limiting/429) so the tool fails loudly instead of producing a partial/misleading report (Section 11) (custom skill)
- [ ] Confirm thresholds, project key, and report period are fully externalized/configurable so the tool can be reused for future sprints/projects without code changes (Section 11) (custom skill)
- [ ] Run a manual dry run of the full CLI flow against real (or sandbox) Jira data to confirm end-to-end wiring before handing off for testing (custom skill)

## Phase 4: Testing (unit tests)

- [ ] Set up `pytest` configuration and shared mock Jira API response fixtures for use across test modules (custom skill)
- [ ] Unit test metrics engine: completion % calculation, including edge cases (0 committed points, over-100% completion) (custom skill)
- [ ] Unit test On Track/At Risk/Delayed classification boundary conditions against the configured thresholds (custom skill)
- [ ] Unit test blocker/flag detection logic (`status = "Blocked"` OR Flagged indicator, including issues matching neither/both conditions) (custom skill)
- [ ] Unit test overdue item detection against due dates (custom skill)
- [ ] Unit test chart generator: produces a valid PNG file and maps input sprint data to the expected burndown curve (custom skill)
- [ ] Unit test report renderer: Markdown and HTML outputs contain all 6 sections in the correct order, embed the chart image, and omit raw ticket-level jargon from "Completed This Week" (custom skill)
- [ ] Unit test Jira client with mocked HTTP responses (success, auth failure, network error, rate-limit responses) (custom skill)
- [ ] Unit test archive writer: correct weekly filename/keying, and that persisted metrics snapshots are re-readable (custom skill)
- [ ] Unit test CLI entry point argument parsing and module orchestration using mocked sub-modules (custom skill)

## Phase 5: Documentation

- [ ] Write `README.md`: project overview, prerequisites, installation steps, `.env` configuration instructions, and how to run `python generate_report.py` (custom skill)
- [ ] Write a PM usage guide: how to generate a report, how to review/edit the draft before distributing it, how to interpret the RAG/On Track-At Risk-Delayed status and chart, and where archived reports/data live (custom skill)
- [ ] Write an architecture/component overview doc: the 6 components and data flow between them, how thresholds/config values are set, and the extension point noted in Section 9 for a future standalone velocity-trend section (custom skill)
- [ ] Add docstrings/inline documentation to public modules and functions introduced above (custom skill)

---

## Open Items Tracked From Spec (Section 13)

These are explicitly called out in the spec as implementation-phase decisions; they are addressed by specific tasks above but are worth tracking separately so they aren't lost:

- [ ] Story Points custom field ID resolution for `EPMCDMETST` (Phase 3) (custom skill)
- [ ] Calibration of On Track/At Risk/Delayed thresholds against real sprint data, with the PM (follow-up after Phase 3 defaults are in place) (custom skill)
- [ ] Final Markdown/HTML wording and layout details (executive summary phrasing, date formatting) to be refined during Phase 2.2 and confirmed with the PM (custom skill)
```

## GitHub Issues

Repository: https://github.com/rasa2604/jira-confluence-automation (public, personal account `rasa2604`, default branch `main`; the MCP `github` tool cannot see this repo — it is authenticated as the EPAM EMU account `rajeev-sawant_epam`, which has 0 repositories)

| Issue URL | Title | Created via MCP? |
|-----------|-------|-----------------|
| https://github.com/rasa2604/jira-confluence-automation/issues/1 | Initialize project structure (package/module layout, e.g. `src/`, `tests/`, `templates/`, `reports/`, `data/`, `charts/`) | No — created via direct GitHub REST API call (personal access token). Body contains a subtask checklist; comment added: "Starting work on this in Module 14 of the training course." |
| https://github.com/rasa2604/jira-confluence-automation/issues/2 | Set up dependency management (`requirements.txt`/`pyproject.toml`) with requests, python-dotenv, matplotlib, templating engine, Markdown/HTML lib, pytest | No — direct GitHub REST API call |
| https://github.com/rasa2604/jira-confluence-automation/issues/3 | Create `.env.example` documenting required values: `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_PROJECT_KEY` | No — direct GitHub REST API call. Reopened, then re-closed with comment "Task completed." **Note:** the root-level `.env.example` this issue describes does not actually exist in the repo, and the corresponding backlog.md task is still unchecked — the "Task completed." comment was added at explicit user request despite this discrepancy, not because the work was verified complete. |
| https://github.com/rasa2604/jira-confluence-automation/issues/4 | Add/update `.gitignore` to exclude `.env`, virtual environment folders, `__pycache__`, and other local artifacts | No — direct GitHub REST API call |
| https://github.com/rasa2604/jira-confluence-automation/issues/5 | Create a central config module that loads `.env` values and exposes configurable settings | No — direct GitHub REST API call |
| https://github.com/rasa2604/jira-confluence-automation/issues/6 | Establish logging and error-handling conventions to be reused across modules | No — direct GitHub REST API call |
| https://github.com/rasa2604/jira-confluence-automation/issues/7 | Scaffold empty modules for the 6 suggested components | No — direct GitHub REST API call |

All 7 issues carry the `phase-1` label. Issue #3 is currently **closed**; #1, #2, #4, #5, #6, #7 are **open**. `backlog.md` now links to each issue's full URL (committed in `6fddaf8`, "Link Phase 1 backlog tasks to GitHub issue URLs") instead of the bare `(GitHub Issue #N)` text used previously.

## MCP Tools Used

Tools actually invoked via MCP during this module (GitHub `github` server, authenticated as the EPAM EMU account `rajeev-sawant_epam`):

- `github-get_me`
- `github-search_repositories` (query `user:rajeev-sawant_epam` — failed: "the resources do not exist or you do not have permission to view them," consistent with this account having 0 repositories)

No MCP tool was used to create, read, comment on, reopen, or close any issue on the `rasa2604/jira-confluence-automation` repo. The MCP `github` server has no credential for the `rasa2604` account, so none of its issue-management tools (`issue_write`, `issue_read`, `add_issue_comment`, etc.) were applicable. All issue and repository operations on that repo (visibility/description update, issue listing, reopening #3, commenting, closing #3, label verification) were performed via direct GitHub REST API calls authenticated with a personal access token (`GITHUB_PERSONAL_TOKEN` for `rasa2604`), stored in the git-ignored `.env` file.
