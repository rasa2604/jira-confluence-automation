# Jira Sprint Progress Dashboard

A small Flask app showing sprint progress for a single Jira project/board:
status breakdown, a simplified burndown snapshot, a velocity trend across
recent closed sprints, a blockers list, and assignee workload.

## Requirements covered (from the requirements interview)

- **Format:** Standalone web app (Flask + Chart.js)
- **Scope:** Single project/board (`EPMCDMETST` by default)
- **Metrics:** Burndown (simplified snapshot), status breakdown, velocity
  trend (last 2 closed sprints, by issue count), blockers list (label
  `blocked`), assignee workload (by issue count)
- **Hosting:** Local only, run on your own machine
- **Data refresh:** Live — fetched fresh from Jira on every page load

## Setup

```powershell
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `JIRA_API_TOKEN` to a Jira Personal Access Token
(**Profile → Personal Access Tokens → Create token** in Jira). If your
instance is Atlassian Cloud instead of Server/Data Center, set
`JIRA_AUTH_TYPE=basic` and also set `JIRA_EMAIL`.

## Running

Load `.env` into your shell, then start the app:

```powershell
Get-Content .env | ForEach-Object {
    if ($_ -match '^(?!#)([^=]+)=(.*)$') {
        [System.Environment]::SetEnvironmentVariable($matches[1], $matches[2])
    }
}
python app.py
```

Open http://127.0.0.1:5000/ in a browser.

## Notes / known limitations

- **Burndown is a snapshot, not a daily trend line.** It shows issues
  committed to the sprint vs. completed vs. remaining right now, not a
  day-by-day history. A true daily burndown would need either per-issue
  changelog reconstruction or Jira's undocumented `greenhopper` burndown
  API, which is riskier to depend on — this was a deliberate v1 trade-off.
- **Velocity and workload are measured by issue count**, not story points,
  to avoid needing to look up your instance's Story Points custom field ID.
  This can be switched to story points later if needed.
- **Board auto-discovery:** the app looks up the Scrum board for the
  configured project automatically via the Jira Agile API — no board ID
  needs to be configured manually.
- This has not been run against a live Jira instance in this session (no
  credentials were available) — the JQL/API assumptions should be verified
  against your real `jiraeu.epam.com` instance on first run.
