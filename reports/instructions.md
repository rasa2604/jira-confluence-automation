# Instructions: How to Fill Out the Weekly Status Report

These instructions explain how to complete `template.md` each week. See `example.md` for a fully filled-in sample.

The report is written for **senior leadership, the client, and product/business stakeholders** — a high-level, non-technical audience. Avoid raw Jira ticket IDs, internal jargon, and individual performance details; describe outcomes, not mechanics.

## Header fields

| Placeholder | How to fill it in |
|---|---|
| `{{project_name}}` | The human-readable project name (e.g., "Product Development"). |
| `{{jira_project_key}}` | The Jira project key, e.g. `EPMCDMETST`. |
| `{{week_start_date}}` / `{{week_end_date}}` | The Monday–Friday dates of the reporting week. |
| `{{sprint_name}}` | The current active sprint's name/number from Jira (Backlog view or sprint board header). |
| `{{pm_name}}` | Your name. |
| `{{report_date}}` | The date you generate/finalize the report (usually the Friday of that week, or the date you actually run the generator). |

## 1. Overall Status

- `{{rag_status}}` — choose one: **On Track**, **At Risk**, or **Delayed** (or Green/Amber/Red if your audience prefers color labels). Base this on:
  - **Sprint completion %** vs. how much of the sprint timeline has elapsed (e.g., 40% of points done with 80% of the sprint elapsed suggests At Risk).
  - **Overdue items** — any issue past its due date that isn't Done.
  - **Blocked/flagged items** — issues with `status = Blocked` or the Jira "Flagged" indicator set.
  - **Upcoming milestones** — if a hard deadline is close and the above indicators are poor, lean toward At Risk/Delayed.
  - Guideline: 0 blockers and on-pace completion → **On Track**. Any blockers or completion lagging behind elapsed sprint time → **At Risk**. Missed/likely-to-miss a committed deadline → **Delayed**.
- `{{executive_summary}}` — 1–2 plain-language sentences summarizing the week: what's going well, what's at risk, and the net takeaway for a reader who won't open Jira.

## 2. Sprint Progress

- `{{sprint_goal}}` — copy from the sprint's goal field on the Jira sprint board.
- `{{committed_points}}` / `{{completed_points}}` — pull from the Jira Sprint Report (Reports > Sprint Report) or sum the "Story Points" custom field across issues in the sprint, split by Done vs. all committed issues.
- `{{completion_percent}}` — `completed_points ÷ committed_points × 100`, rounded to whole number.
- `{{burndown_chart_path}}` — path to the burndown PNG image for this week (e.g., `charts/burndown_2026-12-28.png`). Generate this from the Jira sprint burndown data, or export directly from Jira's built-in Burndown Chart report.

## 3. Completed This Week

List 2–4 bullet points describing **outcomes**, not ticket IDs (e.g., "Checkout flow redesign finished and deployed to staging" rather than "EPMCDMETST-142 done"). Pull candidates from issues that moved to Done this week on the Jira board.

## 4. In Progress

List the 2–4 most significant items currently underway, described in outcome language. Pull from issues with status "In Progress" / "In Review" on the sprint board.

## 5. Planned for Next Week

List the top priorities planned for the next reporting period, based on the top of the sprint backlog / next sprint's planned scope.

## 6. Blockers / Impediments / Risks

For each row:
- **Description** — plain-language description of the blocker or risk (not just the Jira summary).
- **Owner** — who is responsible for resolving it.
- **Since** — the date it became blocked/flagged (check the issue's activity/changelog in Jira for when it entered Blocked status or was flagged).
- **Impact** — what this could delay or affect if unresolved.

If there are no blockers, delete the table and use the placeholder "No active blockers this week" line instead.

## General tips

- Keep the whole report to roughly one scrollable page/screen — stakeholders should be able to read it in under two minutes.
- Do not include named individual contributor breakdowns; report at the team level only.
- Save each week's completed report as `reports/status_report_YYYY-MM-DD.md` (do not overwrite `template.md`).
- Review the filled-in report yourself before sending — this template is meant to produce a draft, not a final, unreviewed communication.
