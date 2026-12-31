# Jira Sprint Progress Dashboard

A local Flask dashboard for one Jira project. It shows the active sprint's:

- Status breakdown
- Simplified issue-count burndown
- Completed-issue velocity for recent closed sprints
- Blocked issues
- Assignee workload

The page refreshes Jira data each time it loads. It does not cache results or run background refresh jobs.

## Prerequisites

- Windows with Python 3
- Network access to the configured Jira instance
- A Jira Server/Data Center Personal Access Token or Jira Cloud API credentials
- Flask and the Python `requests` package

See [REQUIREMENTS.md](./REQUIREMENTS.md) for the agreed product scope.

## Setup

From this directory:

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and configure the variables described below. Never commit `.env` or paste a real token into source files or chat.

## Configuration

| Variable | Required | Default | Purpose |
|---|---:|---|---|
| `JIRA_SITE` | No | `https://jiraeu.epam.com` | Base URL of the Jira instance |
| `JIRA_PROJECT` | No | `EPMCDMETST` | Project key or ID used for board discovery |
| `JIRA_AUTH_TYPE` | No | `bearer` | Use `bearer` for Server/Data Center or `basic` for Cloud |
| `JIRA_API_TOKEN` | Yes | None | Personal Access Token or Jira Cloud API token |
| `JIRA_EMAIL` | Basic auth only | None | Jira Cloud account email |
| `BLOCKED_LABEL` | No | `blocked` | Exact label used to identify blocked issues |
| `SPRINT_HISTORY_COUNT` | No | `2` | Number of recent closed sprints shown in the velocity chart |

Example bearer configuration:

```dotenv
JIRA_SITE=https://jiraeu.epam.com
JIRA_PROJECT=EPMCDMETST
JIRA_AUTH_TYPE=bearer
JIRA_API_TOKEN=your_personal_access_token
BLOCKED_LABEL=blocked
SPRINT_HISTORY_COUNT=2
```

Example basic configuration:

```dotenv
JIRA_SITE=https://your-domain.atlassian.net
JIRA_PROJECT=EPAM
JIRA_AUTH_TYPE=basic
JIRA_EMAIL=you@example.com
JIRA_API_TOKEN=your_api_token
```

## Run the Dashboard

Load `.env` into the current PowerShell process:

```powershell
Get-Content .env | ForEach-Object {
    if ($_ -match '^(?!#)([^=]+)=(.*)$') {
        [System.Environment]::SetEnvironmentVariable($matches[1], $matches[2])
    }
}
python app.py
```

Open `http://127.0.0.1:5000/` in a browser.

Every page request queries Jira again. Stop the local server with `Ctrl+C`.

## Dashboard Data

- **Status breakdown:** Count of active-sprint issues grouped by Jira status name.
- **Burndown snapshot:** Active-sprint issue counts for committed, completed, and remaining work.
- **Velocity trend:** Completed issue count for each of the recent closed sprints.
- **Blockers:** Active-sprint issues whose labels contain the configured blocked label.
- **Assignee workload:** Active-sprint issue count for each assignee. Issues without an assignee are displayed as `Unassigned`.

Completion is determined from the Jira status category key `done`.

## Architecture

- `app.py` builds dashboard data and renders the Flask page.
- `jira_client.py` authenticates and paginates requests to Jira REST and Agile endpoints.
- `templates/dashboard.html` renders the page and Chart.js charts.
- `.env.example` documents the supported environment variables.

The application discovers a Scrum board for `JIRA_PROJECT`. It uses the first Scrum board if available, otherwise the first board returned for the project.

## Troubleshooting

- **Missing token error:** Set `JIRA_API_TOKEN`. Also set `JIRA_EMAIL` for `JIRA_AUTH_TYPE=basic`.
- **Unsupported auth type:** Use exactly `bearer` or `basic`.
- **No Jira board found:** Verify `JIRA_PROJECT` and confirm that the account can access the board.
- **No active sprint found:** Confirm that the project board has a sprint in the active state.
- **Page shows an API error:** Check `JIRA_SITE`, authentication, Jira permissions, and network access.
- **No blocked issues shown:** Verify that issue labels use the exact value configured in `BLOCKED_LABEL`.

Jira API responses must expose the fields and endpoints used by this implementation. The prototype has not been validated against every Jira deployment or live Jira credentials.

## Limitations

- Metrics use issue counts, not story points.
- The burndown is a current snapshot, not a historical daily burndown.
- Velocity uses only the configured number of recent closed sprints.
- The app is intended for local use at `127.0.0.1:5000`.
