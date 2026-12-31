# Instruction & Markdown Validation Report

## SRP Compliance

Checked 10 instruction/skill files; 3 flagged for review.

- **instructions/calculate-compound-interest.agent.md** — FAIL (9 lines)
  - Missing YAML frontmatter `description:` field.
- **instructions/create-documentation.agent.md** — PASS (45 lines)
- **instructions/create-mock-fixtures.agent.md** — PASS (46 lines)
- **instructions/create-status-report.agent.md** — PASS (35 lines)
- **instructions/create-unit-tests.agent.md** — PASS (42 lines)
- **instructions/main.agent.md** — PASS (27 lines)
- **instructions/use-create-jira-jql.agent.md** — FAIL (8 lines)
  - Missing YAML frontmatter `description:` field.
- **instructions/validate-instructions.agent.md** — PASS (29 lines)
- **instructions/creating-instructions/scripts/write-entrypoints/SKILL.md** — PASS (21 lines)
- **instructions/creating-instructions/SKILL.md** — FAIL (258 lines)
  - `description` is 289 chars (> 200-char soft limit) — long compound descriptions often signal multiple responsibilities.

## Action Items

Extracted 61 action item(s) across 5 project document(s).

### backlog.md
- line 26: [ ] Initialize project structure (package/module layout, e.g. `src/`, `tests/`, `templates/`, `reports/`, `data/`, `charts/`) (custom skill) ([GitHub Issue #1](https://github.com/rasa2604/jira-confluence-automation/issues/1)) (Approach 1)
- line 27: [ ] Set up dependency management (`requirements.txt` or `pyproject.toml`) with: `requests`, `python-dotenv`, `matplotlib`, a templating engine (e.g. `Jinja2`), a Markdown/HTML conversion lib, `pytest` (custom skill) ([GitHub Issue #2](https://github.com/rasa2604/jira-confluence-automation/issues/2))
- line 28: [ ] Create `.env.example` documenting required values: `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_PROJECT_KEY` (custom skill) ([GitHub Issue #3](https://github.com/rasa2604/jira-confluence-automation/issues/3))
- line 29: [ ] Add/update `.gitignore` to exclude `.env`, virtual environment folders, `__pycache__`, and other local artifacts (custom skill) ([GitHub Issue #4](https://github.com/rasa2604/jira-confluence-automation/issues/4))
- line 30: [ ] Create a central config module that loads `.env` values and exposes configurable settings: project key, report period, At Risk/Delayed thresholds (so nothing is hardcoded per Section 11) (custom skill) ([GitHub Issue #5](https://github.com/rasa2604/jira-confluence-automation/issues/5))
- line 31: [ ] Establish logging and error-handling conventions to be reused across modules (e.g. consistent exception types, actionable error messages) (custom skill) ([GitHub Issue #6](https://github.com/rasa2604/jira-confluence-automation/issues/6))
- line 32: [ ] Scaffold empty modules for the 6 suggested components: Jira client, metrics/status engine, chart generator, report renderer, archive writer, CLI entry point (custom skill) ([GitHub Issue #7](https://github.com/rasa2604/jira-confluence-automation/issues/7)) (Approach 1)
- line 37: [ ] Create sample/mock Jira issue + sprint fixture data mirroring the real Jira Cloud REST v3 / Agile API response shape (key, summary, status, assignee, status category, story points, flagged/blocked indicator, sprint, due date, issue type, timestamps) (custom skill) (Approach 2)
- line 38: [ ] Create sample active-sprint metadata (name, start/end dates, committed vs. completed story points) and a couple of historical sprints for later trend use (custom skill) (Approach 2)
- line 41: [ ] Design the Markdown/HTML template covering the 6 required sections in order: Executive Summary, Sprint Progress, Completed This Week, In Progress, Planned for Next Week, Blockers/Impediments/Risks (custom skill)
- line 42: [ ] Implement report renderer that fills the template from a single computed data model (so Markdown and HTML outputs stay in sync per Section 7) (custom skill)
- line 43: [ ] Implement audience-appropriate summarization for "Completed This Week" (feature/outcome level, not raw ticket lists) (custom skill)
- line 44: [ ] Implement Executive Summary generation (1–2 sentence overall status + RAG/On Track-At Risk-Delayed label) (custom skill)
- line 45: [ ] Implement Blockers section rendering (flagged/blocked issues with owner and age) (custom skill)
- line 46: [ ] Render outputs to `reports/status_report_YYYY-MM-DD.md` and an equivalent HTML email body (custom skill)
- line 49: [ ] Implement burndown chart generation (completed vs. ideal burndown over the sprint) using `matplotlib`, output as a static PNG (custom skill)
- line 50: [ ] Wire chart image embedding into both the Markdown and HTML report outputs (custom skill)
- line 53: [ ] Implement sprint completion % calculation (completed story points ÷ committed story points) (custom skill) (Approach 1)
- line 54: [ ] Implement overdue item detection (past due date, not done) (custom skill) (Approach 1)
- line 55: [ ] Implement blocked/flagged item detection (`status = "Blocked"` OR Flagged indicator) (custom skill) (Approach 1)
- line 56: [ ] Implement On Track / At Risk / Delayed classification combining completion % vs. time elapsed, overdue count, blocked/flagged count, and proximity to milestones/due dates (custom skill) (Approach 1)
- line 57: [ ] Define sensible default configurable thresholds for the classification (clearly marked as defaults pending PM calibration per Section 13) (custom skill)
- line 60: [ ] Implement saving of each generated report (Markdown + HTML) to the local `reports/` archive, one file per week (custom skill) (Approach 1 to build; functions as Approach 3 in production — recurring, unlimited weekly files)
- line 61: [ ] Implement persistence of underlying sprint metrics snapshot (committed/completed points, sprint dates, computed status) to a lightweight local store (JSON/CSV/SQLite), keyed by week, to support future trend comparisons (custom skill) (Approach 1 to build; functions as Approach 3 in production)
- line 64: [ ] Implement Basic Auth (email + API token) HTTPS client for Jira Cloud REST API v3 (custom skill)
- line 65: [ ] Implement issue fetch via JQL for the configured project key, scoped to the current/active sprint plus recently updated issues (custom skill) (Approach 1)
- line 66: [ ] Implement Agile API calls to fetch active sprint metadata and historical sprint data for the project board (custom skill) (Approach 1)
- line 67: [ ] Implement assignee/team discovery from all assignees on the project board (no hardcoded roster) (custom skill) (Approach 1)
- line 70: [ ] Implement `generate_report.py` CLI that orchestrates: fetch data (or mock) → compute metrics/status → generate chart → render report → archive output (custom skill)
- line 71: [ ] Ensure CLI clearly marks output as a **draft** for PM review/edit before distribution (no auto-send, per Section 8) (custom skill)
- line 72: [ ] Print the generated file path(s) and a concise run summary to the console (custom skill)
- line 76: [ ] Resolve the actual "Story Points" custom field ID for `EPMCDMETST` via Jira's `/field` API and wire it into config (Section 3 / Section 13 open item) (custom skill)
- line 77: [ ] Implement report period computation (Monday–Friday of the current week relative to the run date) and thread it through JQL queries and template date formatting (custom skill)
- line 78: [ ] Replace mock data fixtures with live Jira Client output across the metrics engine, chart generator, and report renderer end-to-end (custom skill) (Approach 2)
- line 79: [ ] Verify the burndown chart consumes live committed/completed story point data from the Jira Client rather than mock data (custom skill)
- line 80: [ ] Implement clear, actionable error handling for Jira API failures (auth/401, network errors, rate limiting/429) so the tool fails loudly instead of producing a partial/misleading report (Section 11) (custom skill)
- line 81: [ ] Confirm thresholds, project key, and report period are fully externalized/configurable so the tool can be reused for future sprints/projects without code changes (Section 11) (custom skill)
- line 82: [ ] Run a manual dry run of the full CLI flow against real (or sandbox) Jira data to confirm end-to-end wiring before handing off for testing (custom skill)
- line 86: [ ] Set up `pytest` configuration and shared mock Jira API response fixtures for use across test modules (custom skill) (Approach 2)
- line 87: [ ] Unit test metrics engine: completion % calculation, including edge cases (0 committed points, over-100% completion) (custom skill)
- line 88: [ ] Unit test On Track/At Risk/Delayed classification boundary conditions against the configured thresholds (custom skill)
- line 89: [ ] Unit test blocker/flag detection logic (`status = "Blocked"` OR Flagged indicator, including issues matching neither/both conditions) (custom skill)
- line 90: [ ] Unit test overdue item detection against due dates (custom skill)
- line 91: [ ] Unit test chart generator: produces a valid PNG file and maps input sprint data to the expected burndown curve (custom skill)
- line 92: [ ] Unit test report renderer: Markdown and HTML outputs contain all 6 sections in the correct order, embed the chart image, and omit raw ticket-level jargon from "Completed This Week" (custom skill)
- line 93: [ ] Unit test Jira client with mocked HTTP responses (success, auth failure, network error, rate-limit responses) (custom skill)
- line 94: [ ] Unit test archive writer: correct weekly filename/keying, and that persisted metrics snapshots are re-readable (custom skill)
- line 95: [ ] Unit test CLI entry point argument parsing and module orchestration using mocked sub-modules (custom skill)
- line 99: [ ] Write `README.md`: project overview, prerequisites, installation steps, `.env` configuration instructions, and how to run `python generate_report.py` (custom skill)
- line 100: [ ] Write a PM usage guide: how to generate a report, how to review/edit the draft before distributing it, how to interpret the RAG/On Track-At Risk-Delayed status and chart, and where archived reports/data live (custom skill)
- line 101: [ ] Write an architecture/component overview doc: the 6 components and data flow between them, how thresholds/config values are set, and the extension point noted in Section 9 for a future standalone velocity-trend section (custom skill)
- line 102: [ ] Add docstrings/inline documentation to public modules and functions introduced above (custom skill)
- line 110: [ ] Story Points custom field ID resolution for `EPMCDMETST` (Phase 3) (custom skill)
- line 111: [ ] Calibration of On Track/At Risk/Delayed thresholds against real sprint data, with the PM (follow-up after Phase 3 defaults are in place) (custom skill)
- line 112: [ ] Final Markdown/HTML wording and layout details (executive summary phrasing, date formatting) to be refined during Phase 2.2 and confirmed with the PM (custom skill)

### project_spec.md
- None found.
### TODO.md
- line 4: [x] Create project repository
- line 5: [x] Configure .gitignore
- line 6: [x] Set up development environment
- line 9: [ ] Create data fetching module
- line 10: [ ] Build report template
- line 11: [ ] Add formatting logic

### PROJECT_IDEAS.md
- None found.
### notes.md
- None found.
## Markdown Formatting

Checked 40 Markdown files; 3 flagged for review.

- **.github/copilot-instructions.md** — PASS
- **.github/prompts/to-calculate-compound-interest.prompt.md** — PASS
- **.github/prompts/to-create-documentation.prompt.md** — PASS
- **.github/prompts/to-create-mock-fixtures.prompt.md** — PASS
- **.github/prompts/to-create-unit-tests.prompt.md** — PASS
- **.github/prompts/to-creating-instructions.prompt.md** — PASS
- **.github/prompts/to-use-create-jira-jql.prompt.md** — PASS
- **.github/prompts/to-validate-instructions.prompt.md** — PASS
- **backlog.md** — PASS
- **instructions/calculate-compound-interest.agent.md** — PASS
- **instructions/create-documentation.agent.md** — PASS
- **instructions/create-mock-fixtures.agent.md** — PASS
- **instructions/create-status-report.agent.md** — PASS
- **instructions/create-unit-tests.agent.md** — PASS
- **instructions/creating-instructions/contract/main-rules.md** — PASS
- **instructions/creating-instructions/contract/sub-skill.md** — PASS
- **instructions/creating-instructions/contract/unix-philosophy.md** — PASS
- **instructions/creating-instructions/scripts/write-entrypoints/SKILL.md** — PASS
- **instructions/creating-instructions/SKILL.md** — FAIL
  - Trailing whitespace on line(s): [97, 185]
- **instructions/main.agent.md** — PASS
- **instructions/use-create-jira-jql.agent.md** — PASS
- **instructions/validate-instructions.agent.md** — PASS
- **jira_dashboard/README.md** — PASS
- **jira_dashboard/REQUIREMENTS.md** — PASS
- **notes.md** — PASS
- **PROJECT_IDEAS.md** — PASS
- **project_spec.md** — PASS
- **README.md** — PASS
- **reports/example.md** — PASS
- **reports/instructions.md** — PASS
- **reports/template.md** — PASS
- **status_report_automation/README.md** — PASS
- **STATUS_REPORT_TEMPLATE.md** — FAIL
  - File does not end with a trailing newline.
- **TODO.md** — FAIL
  - Line(s) [4, 5, 6, 9, 10]… use an en/em dash as a list marker instead of `-`/`*`/`+` — CommonMark/GitHub will not render this as a list or checkbox.
  - File does not end with a trailing newline.
- **WEEKLY_STATUS_REPORT_TEMPLATE.md** — PASS
- **work/instruction-validation-report.md** — PASS
- **work/module-12-report.md** — PASS
- **work/module-13-report.md** — PASS
- **work/module-14-report.md** — PASS
- **work/module03-task/README.md** — PASS
