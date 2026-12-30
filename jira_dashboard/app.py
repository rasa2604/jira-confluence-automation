"""Flask app serving a single-page sprint progress dashboard for one Jira project.

Run with: python app.py
Then open http://127.0.0.1:5000/ in a browser.
"""

from collections import Counter

from flask import Flask, render_template

import jira_client

app = Flask(__name__)

FIELDS = ["summary", "status", "assignee", "labels"]


def is_done(issue):
    return issue["fields"]["status"]["statusCategory"]["key"] == "done"


def assignee_name(issue):
    assignee = issue["fields"].get("assignee")
    return assignee["displayName"] if assignee else "Unassigned"


def build_dashboard_data():
    session = jira_client.build_session()
    board_id = jira_client.get_board_id(session, jira_client.JIRA_PROJECT)

    active_sprints = jira_client.get_sprints(session, board_id, "active")
    if not active_sprints:
        raise RuntimeError(f"No active sprint found for project {jira_client.JIRA_PROJECT!r}")
    active_sprint = active_sprints[0]
    active_issues = jira_client.get_sprint_issues(session, active_sprint["id"], FIELDS)

    status_counts = Counter(issue["fields"]["status"]["name"] for issue in active_issues)

    completed = [issue for issue in active_issues if is_done(issue)]
    burndown = {
        "committed": len(active_issues),
        "completed": len(completed),
        "remaining": len(active_issues) - len(completed),
    }

    blockers = [
        {
            "key": issue["key"],
            "summary": issue["fields"]["summary"],
            "assignee": assignee_name(issue),
            "status": issue["fields"]["status"]["name"],
        }
        for issue in active_issues
        if jira_client.BLOCKED_LABEL in (issue["fields"].get("labels") or [])
    ]

    workload_counts = Counter(assignee_name(issue) for issue in active_issues)

    closed_sprints = jira_client.get_sprints(session, board_id, "closed")
    closed_sprints.sort(key=lambda s: s.get("endDate", ""), reverse=True)
    recent_sprints = list(reversed(closed_sprints[: jira_client.SPRINT_HISTORY_COUNT]))

    velocity = []
    for sprint in recent_sprints:
        sprint_issues = jira_client.get_sprint_issues(session, sprint["id"], FIELDS)
        completed_count = sum(1 for issue in sprint_issues if is_done(issue))
        velocity.append({"sprint_name": sprint["name"], "completed": completed_count})

    return {
        "project": jira_client.JIRA_PROJECT,
        "sprint_name": active_sprint["name"],
        "status_breakdown": dict(status_counts),
        "burndown": burndown,
        "blockers": blockers,
        "workload": dict(workload_counts),
        "velocity": velocity,
    }


@app.route("/")
def dashboard():
    error = None
    data = None
    try:
        data = build_dashboard_data()
    except Exception as exc:  # noqa: BLE001 - surface any Jira/API error to the page
        error = str(exc)

    return render_template("dashboard.html", data=data, error=error)


if __name__ == "__main__":
    app.run(debug=True)
