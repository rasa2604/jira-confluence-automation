"""Thin client for the Jira REST and Agile APIs used by the dashboard.

Configuration is read from environment variables; see README.md for setup.
"""

import os
import sys

import requests

JIRA_SITE = os.environ.get("JIRA_SITE", "https://jiraeu.epam.com").rstrip("/")
JIRA_PROJECT = os.environ.get("JIRA_PROJECT", "EPMCDMETST")
JIRA_AUTH_TYPE = os.environ.get("JIRA_AUTH_TYPE", "bearer").lower()
JIRA_TOKEN = os.environ.get("JIRA_API_TOKEN")
JIRA_EMAIL = os.environ.get("JIRA_EMAIL")
BLOCKED_LABEL = os.environ.get("BLOCKED_LABEL", "blocked")
SPRINT_HISTORY_COUNT = int(os.environ.get("SPRINT_HISTORY_COUNT", "2"))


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
    url = f"{JIRA_SITE}/rest/api/2/search"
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


def get_board_id(session, project_key):
    url = f"{JIRA_SITE}/rest/agile/1.0/board"
    response = session.get(url, params={"projectKeyOrId": project_key})
    response.raise_for_status()
    boards = response.json()["values"]
    if not boards:
        raise RuntimeError(f"No Jira board found for project {project_key!r}")

    scrum_boards = [b for b in boards if b.get("type") == "scrum"]
    chosen = scrum_boards[0] if scrum_boards else boards[0]
    return chosen["id"]


def get_sprints(session, board_id, state):
    url = f"{JIRA_SITE}/rest/agile/1.0/board/{board_id}/sprint"
    sprints = []
    start_at = 0

    while True:
        response = session.get(url, params={"state": state, "startAt": start_at, "maxResults": 50})
        response.raise_for_status()
        payload = response.json()
        sprints.extend(payload["values"])
        if payload.get("isLast", True):
            break
        start_at += len(payload["values"])

    return sprints


def get_sprint_issues(session, sprint_id, fields):
    url = f"{JIRA_SITE}/rest/agile/1.0/sprint/{sprint_id}/issue"
    issues = []
    start_at = 0

    while True:
        response = session.get(
            url,
            params={"fields": ",".join(fields), "startAt": start_at, "maxResults": 50},
        )
        response.raise_for_status()
        payload = response.json()
        issues.extend(payload["issues"])
        start_at += len(payload["issues"])
        if start_at >= payload["total"] or not payload["issues"]:
            break

    return issues
