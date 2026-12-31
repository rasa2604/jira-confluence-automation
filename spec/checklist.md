# Specification Implementation Checklist

**Reviewed**: 2026-12-31

**Specification**: [specification.md](./specification.md)
**Implementation reviewed**: [weekly-status-report/](../weekly-status-report/)

## Summary

The current implementation is a working technical foundation, not the Weekly Status Report Generator feature described in the specification. It provides a React service-status page, Express liveness/readiness endpoints, PostgreSQL 15 connectivity, and a localhost-only Docker Compose setup. Jira retrieval, report generation, rendering, metrics, and archiving are not implemented.

**Overall feature acceptance: Not met.** Only FR-022 is currently satisfied by the absence of any distribution capability, FR-026 is implemented, and FR-025 is only partially assessable because Jira credentials and outputs do not exist yet.

**Requirement counts**: Functional requirements — 2 yes, 1 partial, 23 no. Success criteria — 1 partial, 7 no.

### Status definitions

- **Yes**: Implemented and verified for the current prototype.
- **Partial**: Some relevant infrastructure exists, but the requirement is not fully implemented or verified.
- **No**: Not implemented; behavior cannot be validated.

## Verification Performed

- Backend: `npm run lint`, `npm test` (3 passed), `npm run build`, and `npm audit` (0 vulnerabilities) passed. See the [health routes](../weekly-status-report/backend/src/routes/health.ts) and [backend tests](../weekly-status-report/backend/test/health.test.ts).
- Frontend: `npm run lint`, `npm test` (2 passed), `npm run build`, and `npm audit` (0 vulnerabilities) passed. See the [status page](../weekly-status-report/frontend/src/pages/StatusPage.tsx) and [frontend tests](../weekly-status-report/frontend/src/App.test.tsx).
- Docker Compose: built and started frontend, backend, and PostgreSQL 15; `/api/health/live` and `/api/health/ready` succeeded, the frontend shell loaded, and the frontend-to-backend smoke test passed. See [docker-compose.yml](../weekly-status-report/docker-compose.yml) and the [smoke test](../weekly-status-report/frontend/scripts/smoke-test.mjs).
- Backend tests also verify that readiness returns HTTP 503 when its database query fails. The frontend test verifies an actionable backend-unavailable message.

These checks validate only the foundation. They do not prove any Jira, report, metric, chart, or archive behavior.

## Functional Requirements

| Requirement | Implemented? | Does it work? | Evidence / gap |
|---|---|---|---|
| FR-001 Manual report generation, without a schedule | No | Not testable | The UI only refreshes service status; it has no report-generation action. |
| FR-002 Jira Cloud and default project `EPMCDMETST` | No | Not testable | No Jira client or project configuration exists. |
| FR-003 Project issue selection by sprint/recent updates | No | Not testable | No Jira query or issue selection exists. |
| FR-004 Retrieval of required issue fields | No | Not testable | No issue model or Jira response normalization exists. |
| FR-005 Determine the team from board assignees | No | Not testable | No board/team retrieval exists. |
| FR-006 Retrieve active sprint metadata and point totals | No | Not testable | No Jira sprint integration exists. |
| FR-007 Retain historical sprint metrics | No | Not testable | PostgreSQL runs, but no metrics schema or persistence code exists. |
| FR-008 Discover the instance-specific Story Points field | No | Not testable | No Jira field API client exists. |
| FR-009 Calculate the Monday–Friday report period | No | Not testable | No report-period logic exists. |
| FR-010 Calculate completion from completed/committed points | No | Not testable | No metrics calculation exists. |
| FR-011 Identify overdue, not-done issues | No | Not testable | No issue status or due-date processing exists. |
| FR-012 Identify blocked or flagged issues | No | Not testable | No Jira issue processing exists. |
| FR-013 Calculate overall status from progress, risks, and dates | No | Not testable | No status classifier exists. |
| FR-014 Configurable status thresholds | No | Not testable | No report/status configuration exists. |
| FR-015 Render all six report sections in order | No | Not testable | No report renderer exists. |
| FR-016 One- or two-sentence executive summary and status label | No | Not testable | No executive summary is generated. |
| FR-017 Sprint progress, burndown percentage, and static PNG | No | Not testable | No chart or burndown calculation exists. |
| FR-018 Outcome-level completed-work summary | No | Not testable | No completed-work summarization exists. |
| FR-019 Blocker summary with owner and age | No | Not testable | No blocker report exists. |
| FR-020 Markdown and HTML from the same report data | No | Not testable | Neither report format is generated. |
| FR-021 Draft status and project-manager review/editing | No | Not testable | No draft or editing workflow exists. |
| FR-022 No automated sending/posting to destinations | Yes (current scope) | Yes (current scope) | No distribution endpoint or integration exists. Recheck when report delivery-related features are added. |
| FR-023 Archive Markdown/HTML and persist metrics by week | No | Not testable | The PostgreSQL container has a volume, but the application has no archive, report schema, or metrics persistence. |
| FR-024 Actionable Jira failures; no success-shaped partial reports | No | Not testable | No Jira requests or report-generation failure path exists. |
| FR-025 Keep Jira credentials out of browser, reports, and logs | Partial | Not fully verifiable | No Jira credentials or report outputs exist. Current database credentials are runtime environment values; Jira handling and its redaction tests are not implemented. |
| FR-026 Localhost-only deployment | Yes | Verified | Compose publishes frontend and database host ports on `127.0.0.1`; backend has no host-published port. Compose startup and local access were verified. |

## User Story Acceptance Scenarios

| Scenario | Implemented? | Does it work? | Notes |
|---|---|---|---|
| US1-A1 Generate current-week report from Jira | No | Not testable | No Jira integration or report flow. |
| US1-A2 Render six ordered report sections | No | Not testable | No report renderer. |
| US1-A3 Summarize completed work as outcomes | No | Not testable | No completed-work processing. |
| US1-A4 Include actual/ideal static PNG burndown | No | Not testable | No chart generator. |
| US1-A5 Open matching Markdown/HTML draft outputs | No | Not testable | No draft outputs. |
| US2-A1 Inspect draft content and chart | No | Not testable | No drafts or chart. |
| US2-A2 Keep distribution manual | Yes (current scope) | Yes (current scope) | The prototype has no send/post functionality. |
| US2-A3 Retrieve archived Markdown/HTML by week | No | Not testable | No archive or report retrieval. |
| US3-A1 Classify sprint status from approved inputs | No | Not testable | No Jira metrics or classifier. |
| US3-A2 List blocked/flagged issues with available owner/age | No | Not testable | No blocker extraction or report. |
| US3-A3 Keep reporting at team level | No | Not testable | No report output exists to assess. |
| US4-A1 Default to Jira project `EPMCDMETST` | No | Not testable | No Jira configuration. |
| US4-A2 Use configured project/period | No | Not testable | No report configuration. |
| US4-A3 Apply configurable status thresholds | No | Not testable | No status rules. |
| US5-A1 Persist weekly sprint metrics snapshots | No | Not testable | No metrics schema or persistence. |
| US5-A2 Retain history without a velocity section | No | Not testable | No report or historical metrics feature. |

## Success Criteria

| Criterion | Implemented? | Does it work? | Evidence / gap |
|---|---|---|---|
| SC-001 Markdown/HTML draft with all six sections from fixture | No | Not testable | No report generation or renderer. |
| SC-002 Valid PNG with actual and ideal burndown series | No | Not testable | No chart generator. |
| SC-003 Blocker inclusion and de-duplication | No | Not testable | No issue/blocker processing. |
| SC-004 Actionable Jira failures without false success | No | Not testable | No Jira client or report flow. |
| SC-005 Retain report artifacts and metrics by week | No | Not testable | No report or metrics persistence. |
| SC-006 Threshold changes affect classification | No | Not testable | No classifier or threshold configuration. |
| SC-007 No credentials in outputs or logs | Partial | Not fully verifiable | Jira credentials and outputs do not exist; no credential-leak test is present. |
| SC-008 Default report period is current Monday–Friday | No | Not testable | No reporting-period calculation exists. |

## Edge Cases

| Specification edge case | Implemented? | Does it work? |
|---|---|---|
| Jira auth/network/rate-limit failure does not yield a partial report | No | Not testable; there is no Jira client or report run. |
| No active sprint or no relevant issues does not invent data | No | Not testable; no sprint/issue processing. |
| Zero, missing, or invalid points avoid misleading percentages | No | Not testable; no point calculations. |
| Missing Story Points field produces an actionable error | No | Not testable; field discovery is absent. |
| Blocked and flagged issue appears only once | No | Not testable; blocker processing is absent. |
| Missing owner/date/age is distinct from zero or unblocked | No | Not testable; no issue/report model. |
| Same-week rerun behavior is defined and honored | No | Not testable; no archive behavior. |
| Out-of-project Jira issues are excluded | No | Not testable; no Jira query or filtering. |

## Remaining Work / Readiness

- **Foundation verified**: React/Vite, Express, PostgreSQL 15, Docker Compose, health/readiness endpoints, and local frontend-to-backend connectivity.
- **Not ready for feature acceptance**: T003–T012 remain open; Jira configuration/client, report metrics, renderers, chart, persistence, review UI, and end-to-end report acceptance are absent.
- **Database migration workflow**: Not implemented; a readiness `SELECT 1` is only a connectivity check.
- **Access limitation**: Localhost-only ports are enforced by Compose. There is no application login, so the intended project-manager-only policy is not identity-enforced among users who can access the host.
