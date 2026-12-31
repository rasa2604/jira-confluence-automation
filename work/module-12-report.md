# Module 12 Completion Report

## Instruction File
- Filename: instructions/use-create-jira-jql.agent.md

```markdown
- Use `tools/create-jira-jql.py` when asked to retrieve Jira Cloud issues for a project that are in an active sprint or were updated in the last seven days.
- Obtain the Jira project key; ask for it if it is missing, and do not substitute a project from another task.
- Ensure `JIRA_BASE_URL`, `JIRA_EMAIL`, and `JIRA_API_TOKEN` are set in the environment or in `.env` in the current working directory; use an HTTPS Jira Cloud base URL.
- Keep credentials and returned issue data private; do not print or share secrets, commit `.env`, or send issue data to unrelated services.
- From the repository root in PowerShell, run `python .\tools\create-jira-jql.py PROJECT_KEY`, replacing `PROJECT_KEY` with the requested key.
- Expect a JSON array on standard output containing issues from every retrieved page; an empty array means no visible issues matched the query.
- Present the requested issue details or a concise summary, and state that results include active-sprint issues or issues updated within the last seven days.
- Report configuration, authentication, network, API, and pagination errors explicitly; do not present partial results as a complete search.
```

## Script File
- Filename: tools/create-jira-jql.py
- Language: Python

```python
"""Fetch Jira Cloud issues in an active sprint or updated in the last seven days.

Run: python tools\\create-jira-jql.py PROJECT_KEY
Set JIRA_BASE_URL, JIRA_EMAIL and JIRA_API_TOKEN in the environment or .env
in the current directory. Output is a JSON array on stdout.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import requests
from dotenv import load_dotenv


def project_key(value):
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", value, flags=re.ASCII):
        raise argparse.ArgumentTypeError("project must be a Jira project key")
    return value


def fetch_issues(session, base_url, project):
    jql = f'project = "{project}" AND (sprint in openSprints() OR updated >= "-7d")'
    payload = {"jql": jql, "fields": ["*all"], "maxResults": 100}
    issues = []
    seen_tokens = set()

    while True:
        response = session.post(
            f"{base_url}/rest/api/3/search/jql",
            json=payload.copy(),
            timeout=30,
            allow_redirects=False,
        )
        response.raise_for_status()
        if not 200 <= response.status_code < 300:
            raise ValueError(f"Jira returned unexpected HTTP status {response.status_code}")

        page = response.json()
        if not isinstance(page, dict) or not isinstance(page.get("issues"), list):
            raise ValueError("Jira returned an invalid issue-search response")
        if page.get("warningMessages"):
            raise ValueError("Jira reported search warnings: " + "; ".join(page["warningMessages"]))
        issues.extend(page["issues"])

        token = page.get("nextPageToken")
        if not token:
            if page.get("isLast") is False:
                raise ValueError("Jira indicated another page but did not supply a page token")
            return issues
        if not isinstance(token, str) or token in seen_tokens:
            raise ValueError("Jira returned an invalid or repeated page token")
        seen_tokens.add(token)
        payload["nextPageToken"] = token


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("project", type=project_key, help="Jira project key")
    args = parser.parse_args()

    load_dotenv(Path.cwd() / ".env", override=False)
    required = ("JIRA_BASE_URL", "JIRA_EMAIL", "JIRA_API_TOKEN")
    missing = [name for name in required if not os.environ.get(name, "").strip()]
    if missing:
        parser.exit(2, f"Missing required environment variables: {', '.join(missing)}\n")

    base_url = os.environ["JIRA_BASE_URL"].rstrip("/")
    try:
        url = urlsplit(base_url)
    except ValueError:
        parser.exit(2, "JIRA_BASE_URL must be a valid HTTPS URL\n")
    if url.scheme != "https" or not url.hostname or url.username or url.password or url.query or url.fragment:
        parser.exit(2, "JIRA_BASE_URL must be an HTTPS URL without credentials, query, or fragment\n")

    try:
        with requests.Session() as session:
            session.auth = (os.environ["JIRA_EMAIL"], os.environ["JIRA_API_TOKEN"])
            session.headers["Accept"] = "application/json"
            issues = fetch_issues(session, base_url, args.project)
    except (requests.RequestException, ValueError) as exc:
        parser.exit(1, f"Jira search failed: {exc}\n")

    print(json.dumps(issues, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
```

## Script Execution Output
```text
usage: create-jira-jql.py [-h] project

Fetch Jira Cloud issues in an active sprint or updated in the last seven days.

Run: python tools\create-jira-jql.py PROJECT_KEY
Set JIRA_BASE_URL, JIRA_EMAIL and JIRA_API_TOKEN in the environment or .env
in the current directory. Output is a JSON array on stdout.

positional arguments:
  project     Jira project key

options:
  -h, --help  show this help message and exit
```
