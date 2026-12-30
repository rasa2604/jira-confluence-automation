# Weekly Status Report Automation

Generates a weekly Markdown status report from a Jira sprint board, in the
same structure as [`WEEKLY_STATUS_REPORT_TEMPLATE.md`](../WEEKLY_STATUS_REPORT_TEMPLATE.md):
completed issues, in-progress items, blockers, and next sprint goals
(the goals section is left for you to fill in manually).

## Setup

1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in your token:
   ```powershell
   Copy-Item .env.example .env
   ```
3. Generate a Personal Access Token in Jira (Server/Data Center):
   **Profile → Personal Access Tokens → Create token**, then paste it into
   `.env` as `JIRA_API_TOKEN`.

   If your Jira instance is Atlassian Cloud instead, set `JIRA_AUTH_TYPE=basic`
   and also set `JIRA_EMAIL`, using an API token created from your Atlassian
   account (see the API Tokens steps discussed earlier in this chat).

## Usage

Load the `.env` file into your shell, then run the script. For example, in
PowerShell:

```powershell
Get-Content .env | ForEach-Object {
    if ($_ -match '^(?!#)([^=]+)=(.*)$') {
        [System.Environment]::SetEnvironmentVariable($matches[1], $matches[2])
    }
}
python generate_report.py
```

This writes `status-report-<YYYY-MM-DD>.md` into this folder.

## Configuration

All configuration is read from environment variables (see `.env.example`):

| Variable | Purpose | Default |
|---|---|---|
| `JIRA_SITE` | Base URL of your Jira instance | `https://jiraeu.epam.com` |
| `JIRA_PROJECT` | Project key to report on | `EPMCDMETST` |
| `JIRA_AUTH_TYPE` | `bearer` (Server/Data Center PAT) or `basic` (Cloud) | `bearer` |
| `JIRA_API_TOKEN` | Personal Access Token or API token | *(required)* |
| `JIRA_EMAIL` | Account email, only for `basic` auth | *(required if basic)* |
| `REPORT_OUTPUT_DIR` | Where to write the generated report | this folder |

## Notes

- The script queries the **active (open) sprint** for the configured project
  using JQL (`sprint in openSprints()`), grouping issues by status category
  (Done, In Progress) and a `flagged`/`blocked` label for blockers.
- Never commit your `.env` file or paste your token into chat — `.env` is
  already excluded via the repository's `.gitignore`.
- To run this weekly without manual effort, use Windows Task Scheduler to run
  the PowerShell snippet above on a recurring schedule.
