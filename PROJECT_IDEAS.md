# Project Ideas: Jira/Confluence Automation

Three automation ideas for a manager overseeing Jira and Confluence workflows.

## 1. Stale Ticket Escalation Bot

**Problem it solves:**
Tickets often sit untouched in "In Progress" or "In Review" for days without anyone noticing, causing sprint slippage and surprise delays at the end of a cycle. Managers currently have to manually scan boards to catch these, which doesn't scale across multiple teams/projects.

**What it does:**
Runs on a schedule (e.g., daily) and flags any issue that hasn't been updated within a configurable threshold (e.g., 3 business days) by posting a comment, adding a label, and/or notifying the assignee and manager via Slack/email. Can also auto-escalate repeated offenders to a weekly digest for 1:1 discussions.

**Data it needs:**
- Jira issue fields: `status`, `assignee`, `updated` (last update timestamp), `priority`, `project key`
- Issue history/changelog (to confirm no status or comment activity, not just a cosmetic field edit)
- Team/project configuration: which statuses count as "active," the staleness threshold per project, and who should be notified (assignee, team lead, manager)
- A notification channel integration (Slack webhook URL, email SMTP config, or Jira's own notification API)

---

## 2. Sprint Report Auto-Generator (Confluence)

**Problem it solves:**
Managers spend significant time each sprint manually compiling status updates, velocity numbers, and blockers into a Confluence page for stakeholders. This is repetitive, error-prone, and often delayed past when stakeholders actually need the update.

**What it does:**
At sprint close (or on-demand), pulls completed/incomplete issue counts, velocity trends, and any issues tagged "blocked," then auto-generates/updates a Confluence page using a standard template (summary, burndown snapshot, completed work, carry-over items, risks).

**Data it needs:**
- Jira sprint data: sprint ID/name, start/end dates, committed vs. completed story points, issue status breakdown
- Historical sprint data (previous 3–5 sprints) for velocity trend comparisons
- Issues with `blocked` label/flag and their linked blocking issues or comments explaining the blocker
- Confluence space/page ID and a template/page structure to populate
- Confluence REST API credentials (API token) with write access to the target space

---

## 3. Cross-Project Dependency Tracker

**Problem it solves:**
When multiple teams depend on each other's Jira tickets (e.g., Team A is blocked on an API from Team B), these dependencies are often tracked informally in chat or spreadsheets. Managers lack a single view of what's blocking what across projects, leading to missed handoffs and finger-pointing when deadlines slip.

**What it does:**
Scans Jira issue links (`blocks`, `is blocked by`, `relates to`) across all projects a manager oversees, builds a dependency graph, and publishes/updates a Confluence page (or dashboard) showing which issues are blocking cross-team work, who owns each side, and how close each dependency is to resolution. Can alert when a blocking issue's due date slips past the due date of the issue it blocks.

**Data it needs:**
- Jira issue link types and linked issue keys (`blocks` / `is blocked by` relationships)
- Issue fields for both sides of each link: `status`, `assignee`, `due date`, `project key`, `summary`
- Project-to-team mapping (so the manager can see which team owns each side of a dependency)
- Confluence page/space to publish the dependency view, plus API write access
- Optional: a notification channel for due-date-slip alerts (Slack/email)
