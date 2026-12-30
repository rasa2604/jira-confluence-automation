# Jira Sprint Progress Dashboard — Requirements

Captured from the requirements interview on 2026-12-30. Implementation is
deferred; this document records the agreed scope and decisions for when
development resumes.

## Purpose

A dashboard showing a team's sprint progress, built against the team's
Jira instance.

## Format

**Standalone web app** — a custom web page the manager and team can open
in a browser, fully controlled (not a Jira native dashboard, Confluence
page, or scheduled report).

## Tech stack

**Python + Flask + Chart.js** — a Flask backend serving JSON/HTML, with
Chart.js rendering the charts in the browser.

## Data scope

**Single project/board**: `EPMCDMETST` on `https://jiraeu.epam.com`
(Jira Server/Data Center, bearer Personal Access Token auth — consistent
with the status-report automation already built in this workspace).

## Metrics to include

All five of the following:

1. **Sprint burndown** — *simplified snapshot* (not a daily trend line):
   issues committed to the active sprint vs. completed vs. remaining,
   right now. A true day-by-day burndown was explicitly deferred because
   it would require either per-issue changelog reconstruction or Jira's
   undocumented `greenhopper` burndown API, which is riskier to depend on.
2. **Status breakdown** — issue counts by status in the active sprint.
3. **Velocity trend** — completed issue count across the **last 2 closed
   sprints**, measured by **issue count** (not story points, to avoid
   needing to look up the instance's Story Points custom field ID).
4. **Blockers / flagged issues list** — active sprint issues carrying the
   label **`blocked`** (exact label text confirmed by the user).
5. **Assignee workload** — issue count per assignee in the active sprint.

## Hosting

**Local only, for the requester's own use** — run via `python app.py` on
their own machine, opened in a browser at `localhost`. Not shared over the
network or deployed to a server at this stage.

## Data refresh strategy

**Live fetch on every page load** — no caching layer, no background
refresh job. Every page view re-queries Jira directly.

## Open items / deferred for a later iteration

- Switching velocity/workload from issue count to **story points**, once
  the Story Points custom field ID for `jiraeu.epam.com` is confirmed.
- A **true daily burndown** (historical reconstruction), if the simplified
  snapshot proves insufficient.
- Expanding scope beyond a single project (multiple fixed projects, or a
  dynamic project/board selector).
- Moving from local-only hosting to **local network** or a **deployed
  server**, if the team needs shared access beyond the original requester.
- Switching from live-fetch-per-load to a **caching/manual-refresh** or
  **background auto-refresh** strategy if live Jira calls prove too slow.

## Status

Requirements gathered and agreed; a first implementation (Flask app,
Jira client module, HTML template with Chart.js) was prototyped in
[`jira_dashboard/`](./), but **has not been validated against a live Jira
instance** — no credentials were available during this session. Full
build-out and validation are deferred to a future session.
