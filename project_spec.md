# Technical Specification: Weekly Status Report Generator

## 1. Overview

**Purpose:** A tool that automatically pulls data from Jira and generates a weekly status report for a 10-person product development team, formatted for senior leadership, the client, and product/business stakeholders.

**Owner:** Project Manager (team of 10, product development project)

**Problem it solves:** Manually compiling weekly status updates from Jira (progress, blockers, upcoming work) is repetitive and time-consuming. This tool automates the data pull and formatting, leaving the PM to review and distribute.

## 2. Stakeholders & Audience

The report is written for a **high-level, non-technical audience**:

- Senior leadership / executives
- Client / external customer
- Product owner / business stakeholders

Because the audience is external/executive-facing, the report must avoid ticket-level jargon and focus on outcomes, progress, risk, and plan — not raw Jira mechanics.

## 3. Data Source: Jira

| Item | Decision |
|---|---|
| Jira deployment | Jira Cloud (`atlassian.net`) |
| Project scope | Single project key: `EPMCDMETST` |
| Scope definition | Specific project key (all issues under this key) |
| Work tracking model | Scrum (fixed sprints) |
| Team identification | All assignees on the project board (no separate hardcoded roster) |
| Story points field | Standard "Story Points" custom field (exact field ID to be resolved at implementation time via Jira's `/field` API, since Jira Cloud custom field IDs are instance-specific) |
| Blocker identification | Issues where `status = "Blocked"` **or** the issue has the "Flagged" indicator set |

### Authentication

- **Method:** Jira API Token (Atlassian account email + API token), using Jira Cloud REST API v3 with Basic Auth (email + token).
- **Credential storage:** `.env` file, local to the machine, excluded from version control via `.gitignore`.
- Required `.env` values: `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_PROJECT_KEY`.

### Data pulled per run

- All issues in the project updated or relevant to the current/active sprint.
- Fields: key, summary, status, assignee, status category, story points, flagged/blocked indicator, sprint, due date, issue type, created/updated/resolved timestamps.
- Active sprint metadata: sprint name, start date, end date, committed vs. completed story points (for burndown).
- Historical sprint data (prior sprints) for velocity trend comparison (see Section 9).

## 4. Report Period

- Covers **Monday–Friday of the current week**.
- Report generation is a manual action — the PM runs the tool when ready (not on a fixed schedule), so the "current week" is computed relative to the run date.

## 5. Report Content & Sections

The report includes the following sections, in order:

1. **Executive Summary** — 1–2 sentence overall status with a RAG (Red/Amber/Green) or On Track / At Risk / Delayed label.
2. **Sprint Progress** — completed vs. planned work, burndown percentage, shown as a chart.
3. **Completed This Week** — notable items finished (summarized at a feature/outcome level, not raw ticket lists, to stay audience-appropriate).
4. **In Progress** — current work underway.
5. **Planned for Next Week** — upcoming priorities.
6. **Blockers / Impediments / Risks** — any flagged or blocked issues, with owner and age.

Explicitly **excluded** from this version (de-scoped during requirements review):
- Per-person / individual contributor breakdown (team-level reporting only; no named individual performance detail in a stakeholder-facing report).
- Bug/defect open-vs-resolved counts.
- Scope-change callouts (added/removed mid-sprint items).
- Explicit velocity-trend section as a standalone section (data is still retained historically — see Section 9 — in case it's added later).

### 5.1 Status Determination Logic ("On Track / At Risk / Delayed")

Computed from a combination of:
- Sprint completion percentage (completed story points ÷ committed story points) relative to time elapsed in the sprint.
- Number of overdue items (past due date, not done).
- Number of currently blocked/flagged items.
- Proximity to upcoming milestone/due dates.

Exact thresholds (e.g., what % completion counts as "At Risk") are an implementation detail to be tuned with the PM once real sprint data is available; the generator should expose these as configurable values rather than hardcoding them.

## 6. Visualizations

- The report includes **charts**, rendered as static **PNG images** embedded in the output (not interactive/JS charts, to keep compatibility with email and Markdown).
- Minimum required chart: **sprint burndown** (completed vs. ideal burndown over the sprint).
- Chart generation library: a standard Python plotting library (e.g., `matplotlib`), generating image files referenced/embedded by the report.

## 7. Output Format

- **Primary outputs:**
  - A **Markdown file** (e.g., `reports/status_report_YYYY-MM-DD.md`) — source of truth / archivable format.
  - An **HTML email body** rendering of the same content, suitable for pasting into or sending as an email.
- Both outputs are generated from the same underlying data/template so they stay in sync.

## 8. Delivery & Workflow

- **Trigger:** Manual. The PM runs a local command (CLI script) when they want to generate the report — not on an automatic schedule.
- **Review step:** The tool generates a **draft** report. The PM reviews and edits it before sending/sharing.
- **Distribution:** Out of scope for the tool itself — the PM distributes the finished report manually (e.g., copy into email, Slack, etc.). No automated email/Slack/Teams/Confluence posting in this version.

## 9. Historical Data / Archiving

- Each generated report is saved to a local archive (e.g., a `reports/` directory, one file per week) so past weeks can be referenced.
- Underlying sprint metrics pulled from Jira (committed/completed points, sprint dates) are also persisted locally (e.g., a lightweight local data store such as JSON/CSV/SQLite) to support trend comparison over time, even though a dedicated "velocity trend" section is not in the initial report layout.

## 10. Technical Architecture

| Aspect | Decision |
|---|---|
| Language | Python |
| Execution environment | Local CLI script, run manually on the PM's machine |
| Jira access | Jira Cloud REST API v3 via HTTPS, API token auth |
| Config/secrets | `.env` file (local, gitignored) |
| Charting | Static image generation (e.g., `matplotlib`), embedded in Markdown/HTML output |
| Output storage | Local filesystem (`reports/` directory or similar), one archived file per week |
| Scheduling | None required (manual trigger only) |

### Suggested high-level components

1. **Jira client module** — authenticates and fetches issues/sprint data for the configured project via JQL/Agile API.
2. **Metrics/status engine** — computes completion %, status classification (On Track/At Risk/Delayed), identifies blockers.
3. **Chart generator** — produces burndown chart image(s) for the current sprint.
4. **Report renderer** — fills a Markdown/HTML template with computed data + chart image(s).
5. **Archive writer** — saves the generated report (and underlying metrics snapshot) to local storage, keyed by week.
6. **CLI entry point** — `python generate_report.py` (or similar), with the PM reviewing the resulting draft file before distributing it.

## 11. Non-Functional Requirements

- **Security:** Jira credentials must never be committed to source control; `.env` must be listed in `.gitignore`.
- **Reliability:** If the Jira API call fails (auth error, network issue, rate limit), the tool should fail clearly with an actionable error message rather than producing a partial/misleading report.
- **Reusability:** Thresholds (At Risk/Delayed cutoffs), the project key, and the report period should be configurable rather than hardcoded, so the tool can be reused for future sprints/projects with minimal changes.

## 12. Out of Scope (for this version)

- Automated scheduling (cron/Task Scheduler) of report generation.
- Automated delivery via email, Slack, Teams, or Confluence.
- Per-person/individual performance breakdowns.
- Bug/defect-specific metrics.
- Scope-change tracking.
- OAuth-based Jira authentication (API token is sufficient for this single-user, local-script use case).

## 13. Open Items for Implementation Phase

- Resolve the exact Jira custom field ID for "Story Points" on the `EPMCDMETST` project.
- Confirm/calibrate numeric thresholds for On Track / At Risk / Delayed classification against real sprint data.
- Decide on final Markdown/HTML template wording and layout details (exact phrasing of the executive summary, date formatting, etc.).
