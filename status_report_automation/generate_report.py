"""Generate a weekly engineering status report from a Jira sprint board.

Reads credentials and configuration from environment variables so no
secrets are stored in source control. See README.md in this folder for
setup instructions.
"""

import os
import sys
from datetime import date, datetime

import requests

JIRA_SITE = os.environ.get("JIRA_SITE", "https://jiraeu.epam.com")
JIRA_PROJECT = os.environ.get("JIRA_PROJECT", "EPMCDMETST")
JIRA_AUTH_TYPE = os.environ.get("JIRA_AUTH_TYPE", "bearer").lower()
JIRA_TOKEN = os.environ.get("JIRA_API_TOKEN")
JIRA_EMAIL = os.environ.get("JIRA_EMAIL")

OUTPUT_DIR = os.environ.get("REPORT_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__)))


def build_session():
    session = requests.Session()
    session.headers["Accept"] = "application/json"

    if JIRA_AUTH_TYPE == "bearer":
        if not JIRA_TOKEN:
            sys.exit("JIRA_API_TOKEN is required for bearer auth (Jira Server/Data Center PAT).")
        session.headers["Authorization"] = f"Bearer {JIRA_TOKEN}"
    elif JIRA_AUTH_TYPE == "basic":
        if not (JIRA_EMAIL and JIRA_TOKEN):
            sys.exit("JIRA_EMAIL and JIRA_API_TOKEN are required for basic auth (Jira Cloud).")
        session.auth = (JIRA_EMAIL, JIRA_TOKEN)
    else:
        sys.exit(f"Unsupported JIRA_AUTH_TYPE: {JIRA_AUTH_TYPE!r} (use 'bearer' or 'basic')")

    return session


def search_issues(session, jql, fields):
    url = f"{JIRA_SITE.rstrip('/')}/rest/api/2/search"
    issues = []
    start_at = 0

    while True:
        response = session.get(
            url,
            params={
                "jql": jql,
                "fields": ",".join(fields),
                "startAt": start_at,
                "maxResults": 50,
            },
        )
        response.raise_for_status()
        payload = response.json()
        issues.extend(payload["issues"])
        start_at += len(payload["issues"])
        if start_at >= payload["total"] or not payload["issues"]:
            break

    return issues


def format_issue(issue):
    key = issue["key"]
    summary = issue["fields"]["summary"]
    assignee = (issue["fields"].get("assignee") or {}).get("displayName", "Unassigned")
    status = issue["fields"]["status"]["name"]
    return {"key": key, "summary": summary, "assignee": assignee, "status": status}


def render_section(issues, line_template):
    if not issues:
        return "- _None_"
    return "\n".join(line_template.format(**format_issue(issue)) for issue in issues)


def build_report(completed, in_progress, blocked):
    return f"""# Weekly Status Report — Week of {date.today().isoformat()}

**Team:** {JIRA_PROJECT} | **Sprint:** (active sprint)

## \u2705 Completed Issues
{render_section(completed, "- {key} \u2014 {summary} (Assignee: {assignee})")}

## \U0001F6A7 In Progress
{render_section(in_progress, "- {key} \u2014 {summary} ({status}, Assignee: {assignee})")}

## \u26d4 Blockers
{render_section(blocked, "- {key} \u2014 {summary} (Assignee: {assignee})")}

## \U0001F3AF Next Sprint Goals
- _Fill in manually_

---
*Source: Jira project {JIRA_PROJECT} \u2014 generated {datetime.now().isoformat(timespec="seconds")}*
"""


def main():
    session = build_session()
    fields = ["summary", "assignee", "status"]

    completed = search_issues(
        session,
        f"project = {JIRA_PROJECT} AND sprint in openSprints() AND statusCategory = Done",
        fields,
    )
    in_progress = search_issues(
        session,
        f'project = {JIRA_PROJECT} AND sprint in openSprints() AND statusCategory = "In Progress"',
        fields,
    )
    blocked = search_issues(
        session,
        f"project = {JIRA_PROJECT} AND sprint in openSprints() AND (flagged = Impediment OR labels = blocked)",
        fields,
    )

    report = build_report(completed, in_progress, blocked)

    output_path = os.path.join(OUTPUT_DIR, f"status-report-{date.today().isoformat()}.md")
    with open(output_path, "w", encoding="utf-8") as report_file:
        report_file.write(report)

    print(f"Report written to {output_path}")


if __name__ == "__main__":
    main()
