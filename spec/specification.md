# Feature Specification: Weekly Status Report Generator

**Feature Branch**: `001-weekly-status-report-generator`

**Created**: 2026-12-31

**Status**: Draft

**Input**: User description: Turn the existing Weekly Status Report Generator requirements into a Spec Kit feature specification for the current web-application direction.

## User Scenarios & Testing

### User Story 1 - Generate a weekly stakeholder report (Priority: P1)

As the project manager, I want to manually generate a current-week report from Jira so that I can review a consistent summary of sprint progress, completed work, upcoming work, and risks before sharing it.

**Why this priority**: Generating a complete, audience-appropriate report is the primary purpose of the product and delivers its main value.

**Independent Test**: Using a deterministic Jira response fixture for a project with an active sprint, trigger one report run and verify the calculated status, six report sections, burndown chart, and draft outputs.

**Acceptance Scenarios**:

1. **Given** valid Jira configuration and an active sprint, **When** the project manager starts report generation, **Then** the system fetches the configured project and sprint data and creates a report for Monday through Friday of the current week.
2. **Given** a report run with issue and sprint data, **When** the report is generated, **Then** it contains Executive Summary, Sprint Progress, Completed This Week, In Progress, Planned for Next Week, and Blockers / Impediments / Risks in that order.
3. **Given** issues completed during the report period, **When** the report is generated, **Then** Completed This Week summarizes notable work as outcomes or features rather than a raw ticket list.
4. **Given** a report with sprint data, **When** outputs are produced, **Then** the report includes a static PNG burndown chart showing completed and ideal progress over the sprint.
5. **Given** a successful run, **When** the project manager opens the result, **Then** Markdown and HTML versions represent the same report data and are clearly marked as drafts.

### User Story 2 - Review and retrieve a report draft (Priority: P1)

As the project manager, I want to review and retrieve generated drafts so that I can check and edit them before distributing them manually.

**Why this priority**: Reports are external-facing drafts; review is required to prevent unverified or misleading information from being shared.

**Independent Test**: Generate a report from fixture data, then verify the draft can be opened or downloaded in both required formats with its chart and draft designation intact.

**Acceptance Scenarios**:

1. **Given** a successfully generated draft, **When** the project manager reviews it, **Then** the Markdown and HTML content and chart are available for inspection.
2. **Given** a reviewed draft, **When** the project manager chooses to distribute it, **Then** the system does not send or post it; distribution remains a manual action outside the system.
3. **Given** a draft was generated for a reporting week, **When** the project manager retrieves that week's archived report, **Then** the archived Markdown and HTML outputs remain available.

### User Story 3 - Understand sprint status and risks (Priority: P1)

As a stakeholder, I want the report to explain overall sprint health and identify blocked work so that I can understand progress and risks without inspecting Jira tickets.

**Why this priority**: Status, blockers, and outcomes are the central information stakeholders need from the report.

**Independent Test**: Supply issues representing completed, in-progress, overdue, blocked, and flagged work together with sprint dates and points; verify the status inputs and report summaries.

**Acceptance Scenarios**:

1. **Given** committed and completed story points, sprint dates, overdue items, blocked or flagged issues, and upcoming due dates, **When** status is calculated, **Then** the report shows an On Track, At Risk, or Delayed label (or the configured equivalent) based on those factors.
2. **Given** an issue has status `Blocked` or its Flagged indicator is set, **When** blockers are identified, **Then** it appears in Blockers / Impediments / Risks with its owner and age when those values are available.
3. **Given** a person is assigned to project work, **When** team work is summarized, **Then** reporting remains at team level and does not rank or break down individual performance.

### User Story 4 - Reuse the report for configured project and period settings (Priority: P2)

As the project manager, I want the project key, report period, and status thresholds to be configurable so that the generator can be reused without code changes.

**Why this priority**: Configuration supports reuse and PM calibration while keeping the initial default project and reporting period straightforward.

**Independent Test**: Run the report calculation with non-default project, period, and threshold settings and verify the generated data scope and status classification use those settings.

**Acceptance Scenarios**:

1. **Given** the default project key `EPMCDMETST`, **When** no override is supplied, **Then** Jira data is scoped to that project.
2. **Given** a valid configured project key or reporting period, **When** the project manager generates a report, **Then** the run uses that configured scope.
3. **Given** configured On Track, At Risk, and Delayed thresholds, **When** sprint status is calculated, **Then** those thresholds are applied rather than undocumented hardcoded cutoffs.

### User Story 5 - Retain sprint metrics for historical comparison (Priority: P2)

As the project manager, I want sprint metrics retained across report runs so that historical data is available for future trend analysis.

**Why this priority**: Historical metrics support future reporting improvements, while a standalone velocity-trend section is explicitly excluded from the initial report.

**Independent Test**: Generate reports for multiple sprint periods using fixture data and verify each metrics snapshot can be retrieved by its reporting week without adding a velocity section to the report.

**Acceptance Scenarios**:

1. **Given** a successful report run, **When** its metrics are persisted, **Then** the snapshot includes sprint dates, committed and completed story points, and computed status associated with the reporting week.
2. **Given** historical sprint data exists, **When** a new report is generated, **Then** the system retains that data for future comparison without presenting a separate velocity-trend section.

### Edge Cases

- If Jira authentication fails, the network is unavailable, or Jira rate-limits a request, the run fails with an actionable error and does not present a partial report as successful.
- If there is no active sprint or Jira returns no relevant issues, the system must not invent sprint progress or issue summaries; the exact empty-state behavior requires product-owner confirmation.
- If committed story points are zero, missing, or invalid, the system must not divide by zero or produce a misleading completion percentage; the appropriate status fallback requires product-owner confirmation.
- If the Story Points field cannot be resolved, the report run must clearly identify the configuration problem rather than silently treating points as zero.
- If an issue is both Blocked and flagged, it must appear only once in the blocker summary.
- If issue owner, due date, age, or other report data is absent, the output must distinguish unavailable information from a value of zero or an unblocked state.
- If a report is generated more than once for the same week, archive collision and replacement behavior must be confirmed before implementation.
- If Jira data includes work outside the configured project, the system must exclude it from the report and metrics.

## Requirements

### Functional Requirements

- **FR-001**: The system MUST let the project manager start report generation manually; it MUST NOT require or run on a fixed schedule.
- **FR-002**: The system MUST use Jira Cloud for the configured Atlassian site and default project key `EPMCDMETST`.
- **FR-003**: The system MUST retrieve issues in the configured project that are relevant to the active sprint or have been recently updated; the definition of "recently" must be confirmed before implementation.
- **FR-004**: The system MUST collect each report-relevant issue's key, summary, status, assignee, status category, story points, flagged/blocked indicator, sprint, due date, issue type, and created, updated, and resolved timestamps when available.
- **FR-005**: The system MUST identify the project team from assignees on the project board and MUST NOT require a hardcoded team roster.
- **FR-006**: The system MUST obtain active sprint metadata, including sprint name, start and end dates, and committed and completed story points.
- **FR-007**: The system MUST retain historical sprint metrics needed for future trend comparison.
- **FR-008**: The system MUST resolve the instance-specific Story Points field through Jira's field API rather than assuming a universal custom-field identifier.
- **FR-009**: The default report period MUST cover Monday through Friday of the current week, computed relative to the report-generation date.
- **FR-010**: The system MUST calculate sprint completion as completed story points divided by committed story points when the values support that calculation.
- **FR-011**: The system MUST identify overdue issues as issues with a past due date that are not done.
- **FR-012**: The system MUST identify blockers as issues whose status is `Blocked` OR whose Flagged indicator is set.
- **FR-013**: The system MUST calculate an overall status using sprint completion relative to elapsed sprint time, overdue items, blocked or flagged items, and proximity to upcoming milestones or due dates.
- **FR-014**: The system MUST make status thresholds configurable and MUST NOT rely on undocumented hardcoded classification cutoffs.
- **FR-015**: The system MUST generate these report sections in order: Executive Summary; Sprint Progress; Completed This Week; In Progress; Planned for Next Week; Blockers / Impediments / Risks.
- **FR-016**: The Executive Summary MUST contain one or two sentences and an overall status label.
- **FR-017**: Sprint Progress MUST present completed versus planned work and burndown percentage, and MUST include a static PNG chart of completed versus ideal burndown over the sprint.
- **FR-018**: Completed This Week MUST summarize notable finished work at feature or outcome level rather than expose raw ticket lists.
- **FR-019**: Blockers / Impediments / Risks MUST include each applicable blocked or flagged issue with owner and age when available.
- **FR-020**: The system MUST generate both a Markdown report and an HTML email-body representation from the same underlying report data.
- **FR-021**: The system MUST identify generated reports as drafts for project-manager review and editing before distribution.
- **FR-022**: The system MUST NOT send or post reports to email, Slack, Teams, Confluence, or other destinations.
- **FR-023**: The system MUST archive generated Markdown and HTML reports by reporting week and persist the underlying sprint metrics snapshot.
- **FR-024**: The system MUST provide an actionable failure result for Jira authentication, network, and rate-limit errors and MUST NOT create a success-shaped partial report.
- **FR-025**: Jira credentials MUST be used only by the backend and MUST NOT be included in browser-delivered content, report outputs, or logs.
- **FR-026**: The initial application deployment MUST be localhost-only. Any Docker-published frontend, backend, or database host port MUST bind to loopback; PostgreSQL SHOULD remain on the private Compose network unless local host access is required. No service may be exposed to the LAN or internet.

### Key Entities

- **Jira Issue**: A project work item with key, summary, status, assignee, status category, story points, flagged/blocked state, sprint, due date, issue type, and lifecycle timestamps.
- **Sprint**: A time-boxed work period with a name, start and end dates, committed and completed story points, and associated issues.
- **Report Period**: The Monday-through-Friday interval covered by a report, defaulting to the current week.
- **Report Draft**: A generated stakeholder-facing report with its overall status, ordered sections, burndown chart, Markdown output, HTML output, and reporting week.
- **Metrics Snapshot**: Persisted sprint and report metrics associated with a reporting week for historical comparison.
- **Status Thresholds**: Configurable values used with sprint progress, elapsed time, overdue issues, blockers, and upcoming dates to determine overall status.

## Success Criteria

### Measurable Outcomes

- **SC-001**: For a valid fixture representing a project with an active sprint, one manual run produces both Markdown and HTML drafts containing all six required sections in the specified order.
- **SC-002**: For a fixture containing completed and ideal sprint progress, the generated chart is a valid static PNG and represents both progress series.
- **SC-003**: For fixture issues, every issue meeting either blocker criterion is represented in the blocker summary, and an issue meeting both criteria is not duplicated.
- **SC-004**: For Jira authentication, network, or rate-limit failure fixtures, report generation returns an actionable failure and does not indicate that a complete draft was created.
- **SC-005**: A successful run retains its Markdown and HTML report artifacts and its associated sprint metrics snapshot under the applicable reporting week.
- **SC-006**: Changing configured thresholds changes the classification at the corresponding boundary without a code change.
- **SC-007**: Generated outputs and logs contain no Jira API token or other integration credential.
- **SC-008**: The default report period is the Monday-through-Friday interval of the current week at the time the project manager starts the run.

## Assumptions

- The initial data source is Jira Cloud (`atlassian.net`) and the initial project key is `EPMCDMETST`.
- Jira authentication uses an Atlassian account email and API token with Basic Auth; credentials are supplied to the backend at runtime and are not committed.
- The project manager is the primary user and manually reviews and distributes reports.
- The initial deployment is for one project manager on a trusted host, with no application-level login. The project manager is the only intended person authorized to generate, view, or edit reports; because identity is not authenticated, this authorization is not enforced between users of the host.
- The architecture and technology choices are governed by [constitution.md](./constitution.md). Its React/Vite, Node.js/Express, and PostgreSQL/Docker direction supersedes the older Python CLI and local-file architecture in `project_spec.md`; the product requirements from that file remain the source for this specification.
- Existing report requirements remain in effect: static PNG chart, Markdown and HTML outputs, team-level reporting, and a draft/review workflow.
- Confluence data retrieval or content creation is not included in this feature because the source project specification defines no Confluence workflow.

## Open Questions

- What numeric boundaries and precedence rules distinguish On Track, At Risk, and Delayed, including how the PM wants zero committed points handled?
- How should the web application expose project key, reporting-period, and threshold configuration: through the UI, backend configuration, or both?
- Which time zone determines the current week and sprint elapsed time?
- What should happen when a report is regenerated for a week that already has an archived report, and what is the archive retention policy?
- What should the user see when there is no active sprint or no relevant Jira data?
- What update window should qualify an issue as "recently updated" when it is not part of the active sprint?
