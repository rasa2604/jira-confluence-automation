# Specification Review: Gaps, Contradictions, and Clarifications

**Reviewed**: 2026-12-31  
**Documents**: [constitution.md](./constitution.md), [specification.md](./specification.md)

## Summary

The constitution and feature specification agree on the React/Vite, Node.js/Express, and PostgreSQL/Docker architecture: the feature specification delegates architecture to the constitution. The product behavior is not yet detailed enough to plan confidently, especially around status classification, Jira data selection, the burndown calculation, and the behavior of the web application.

The source-architecture mismatch identified during this review was resolved under T001: [project_spec.md](../project_spec.md) now reflects the adopted web stack. Other product and implementation questions below remain open unless otherwise noted.

## High-Priority Gaps

### 1. Status classification is not implementable yet

**Evidence**: Specification FR-013 and FR-014, SC-006, and Open Questions; constitution's stakeholder-focused and truthful-results principles.

The inputs to status classification are named, but no thresholds, weights, precedence, or decision table define how they combine. The specification allows On Track / At Risk / Delayed “or the configured equivalent,” while the source requirements also allow RAG labels. SC-006 expects threshold-boundary behavior but those boundaries are not defined.

**Clarify**:
- Which exact labels are displayed: On Track / At Risk / Delayed, Green / Amber / Red, or both?
- What formula or decision table combines progress versus elapsed time, overdue work, blockers, and milestone proximity?
- Which conditions override others, and what status applies when required inputs are unavailable or committed points are zero?
- What initial default thresholds should ship, and who can change and approve them?

### 2. Jira issue scope and query window are ambiguous

**Evidence**: FR-002, FR-003, FR-005, FR-006, and FR-008; User Story 4; source-project scope described in the input specification.

The project is described as containing all issues under `EPMCDMETST`, while FR-003 narrows retrieval to active-sprint or “recently updated” issues. The update window is unresolved, and “relevant to the active sprint” is not defined. It is also unclear how to select a board or active sprint if the project has multiple boards or active sprints. These choices affect In Progress, Planned for Next Week, blockers, and completion totals.

**Clarify**:
- Is the report's issue set all project issues, active-sprint issues plus a recent-update window, or another defined JQL scope?
- What exact interval qualifies as “recently updated”?
- How is the project board selected, and what should happen when there are zero or multiple active sprints?
- Must results be paginated, and how should Jira permissions that return incomplete data be detected?

### 3. “Planned for Next Week” has no selection rule

**Evidence**: User Story 1, FR-015, and the corresponding section in the source requirements.

The required section is listed, but there is no definition of which work is a next-week priority: the next sprint's commitment, selected backlog items, issues with due dates, or another source. No behavior is specified when the next sprint has not been planned.

**Clarify**:
- Which Jira issues qualify, and how are they ranked or limited?
- Is the next week a calendar week or the next sprint period?
- What should the section say when no upcoming work is identifiable?

### 4. Burndown inputs and calculations are underspecified

**Evidence**: FR-006, FR-010, FR-017, SC-002, and the Sprint entity.

Sprint start/end dates and aggregate committed/completed points do not provide the daily completed-work series needed to draw an actual burndown line. The specification does not define whether Jira changelog/history is fetched, daily snapshots are collected, or another source supplies that series. “Burndown percentage” is also undefined and may be confused with completion percentage.

**Clarify**:
- What exact numerator and denominator define “burndown percentage”?
- How is the ideal line calculated, including non-working days, sprint start/end boundaries, and missing daily observations?
- What data source supplies actual daily remaining/completed points?
- How should scope changes, reopened issues, or completed points exceeding commitment affect the chart and percentage?
- In the HTML email body and Markdown file, how is the PNG embedded or referenced so it remains viewable when downloaded or pasted elsewhere?

### 5. Reporting period and “as of” time need definition

**Evidence**: FR-009, SC-008, User Story 1 acceptance scenario 1, and Open Questions.

The report period is a full Monday–Friday calendar week even though generation is manual and may occur before Friday. The date range's time zone, inclusive boundaries, and distinction between the report period and the data's “as of” time are not specified. This also affects “completed this week,” overdue status, and elapsed sprint time.

**Clarify**:
- Which time zone determines the current week and date cutoffs?
- If generated Monday through Thursday, does the report include future weekdays in its period or stop at the run date?
- What exact timestamp/status event makes an issue “completed this week”?
- What date/time is shown as the data freshness or report-generation time?
- How should a weekend run map to the reporting week?

### 6. Work-state and risk calculations lack definitions

**Evidence**: FR-010–FR-013, FR-018–FR-019, and Edge Cases.

“Done,” “overdue,” “notable,” “upcoming milestone,” and “issue age” are not fully defined. Jira workflows can use custom statuses; an issue's current status alone may not establish when it became blocked or completed. The Blockers section requires owner and age, but the spec only requires these “when available.”

**Clarify**:
- Is “done” determined by Jira status category, a configured list of statuses, or another rule?
- Does blocker age mean time since issue creation or time since it became blocked/flagged?
- Who is the blocker “owner”: assignee, reporter, or a separately configured contact?
- How are milestones identified and how close is “proximity”?
- Should an item with no assignee, due date, or status-history data be included with “unknown” values or omitted?

### 7. Missing-data and empty-project behavior is unresolved

**Evidence**: Edge Cases and User Story 1's active-sprint precondition.

The edge cases explicitly defer behavior for no active sprint, no relevant issues, and zero/missing story points. It is not clear when the application should reject generation, show a partial-but-valid draft, or produce an empty-state report. These outcomes must also respect the constitution's prohibition on misleading partial reports.

**Clarify**:
- Which missing data make generation fail versus produce a clearly qualified draft?
- Is a report with no active sprint allowed?
- How should the system behave when only some Jira fields or pages are unavailable?
- What should the user see for no issues, zero committed points, or an unresolved Story Points field?

### 8. Web-application access and user identity — Decision (T002)

**Evidence**: User Stories 1–4, FR-025, and the open authentication question.

**Decision**: The initial application is localhost-only and does not provide application-level login. Any Docker-published frontend, backend, or database host port must bind to loopback; PostgreSQL should remain on the private Compose network unless local host access is required. No service may be exposed to the LAN or internet. The project manager is the only intended person authorized to generate, view, or edit reports.

**Security limitation**: Without application authentication, the system cannot distinguish the project manager from another person with access to the host. The initial deployment must therefore use a trusted host; PM-only access is an intended-use policy, not identity-enforced authorization.

**Deferred to T010**: Whether draft editing occurs in-app or externally, and how edits are saved.

### 9. Archive and database lifecycle are incomplete

**Evidence**: Constitution Principle V and Technical Constraints; FR-007, FR-023, SC-005, and the archive open question.

The constitution assigns structured metrics to PostgreSQL and requires weekly Markdown/HTML archives, but the specification does not say where report files and PNGs live, how they relate to database records, or how the archive survives container replacement. Same-week reruns and retention are open. The former local-file design in `project_spec.md` does not define the new web application's persistence lifecycle.

**Clarify**:
- Are report artifacts stored on a persistent Docker volume, in PostgreSQL, or in another durable store?
- What metadata and raw/summarized Jira data are persisted in PostgreSQL?
- Does each generation create a new report version, replace that week's report, or require confirmation?
- What is the retention/deletion policy for reports, charts, and metrics snapshots?
- What happens if artifact storage succeeds but the database transaction fails, or vice versa?

### 10. Configuration requirements lack a user-facing contract

**Evidence**: User Story 4, FR-014, and the configuration open question.

The project key, period, and thresholds are configurable, but the specification does not say whether configuration is entered in the UI, supplied by a server administrator, or both. It also does not define validation, defaults, persistence, or which settings may vary per run.

**Clarify**:
- Which settings are global defaults and which can be overridden for a single report?
- Where are values configured and persisted?
- What valid ranges and validation errors apply to thresholds and project keys?
- Can changing configuration affect already archived reports?

### 11. Jira credential and field-resolution lifecycle needs detail

**Evidence**: FR-008 and FR-025, Assumptions, and the constitution's security principle.

The original requirements specify Jira Cloud API-token Basic Auth and named environment settings, but the feature specification only says credentials are backend-only. It does not define required configuration names, startup validation, token rotation, or how an unresolved/inaccessible Story Points field is handled. The field ID can differ by Jira instance.

**Clarify**:
- Which backend configuration values are mandatory, and should missing/invalid values block startup or only report generation?
- Is the Story Points field resolved on every run or cached, and how is a changed field mapping detected?
- What Jira project/board permissions are required, and how will insufficient permissions be reported?

### 12. Draft review and editing behavior is not specified

**Evidence**: User Story 2, FR-020–FR-022, and the constitution's review principle.

The specification says the PM can review and edit drafts, but defines no in-app editing capability. It is unclear whether the application only previews/downloads the files for external editing or must save edits made in the UI. It is also unclear whether edited content is archived and whether it remains synchronized between Markdown and HTML.

**Clarify**:
- Does “edit” mean editing outside the application or in-app editing?
- If in-app editing is required, which output is canonical and how are Markdown and HTML kept consistent?
- Are edits saved as a new version, and can the original generated draft be recovered?
- What UI states are required for generation progress, failures, preview, downloads, and archive browsing?

### 13. HTML and Markdown equivalence needs an acceptance definition

**Evidence**: FR-017, FR-020, SC-001–SC-002, and User Story 2.

“Same underlying report data” does not define which content must match exactly or how the PNG is represented. An HTML body intended for email may not have access to a local chart path, while a Markdown file can use relative image references.

**Clarify**:
- Which headings, values, wording, and status labels must match between formats?
- Is the chart embedded, attached, or linked in HTML and Markdown?
- What happens when a recipient or editor cannot resolve a local image path?
- Are accessibility requirements such as chart alt text required?

### 14. Report-generation failure and retry behavior is incomplete

**Evidence**: FR-024, Edge Cases, and the constitution's reliability principles.

The spec covers authentication, network, and rate-limit errors but not request timeouts, Jira server errors, pagination failures, retries, or a user retrying after a failed run. It does not define whether any artifacts from a failed run are retained.

**Clarify**:
- Which failures are retried, how many times, and with what backoff?
- What timeout and cancellation behavior should the UI expose?
- Are failed-run diagnostics retained, and what data may they include?
- How does the system ensure retrying a run does not create duplicate archives or snapshots?

### 15. Measurable quality constraints are limited

**Evidence**: Success Criteria and the constitution's testing principle.

The success criteria primarily verify functional outcomes. They do not define expected generation time, maximum project size, supported browsers, accessibility, or availability. These may be intentionally unnecessary for a small or local deployment, but the deployment model is not settled.

**Clarify**:
- Are there measurable response-time or maximum-data-volume expectations?
- Which browsers and accessibility level must the React UI support?
- Are any operational availability or backup/restore expectations required for PostgreSQL and the archive?

## Contradictions and Cross-Document Consistency

1. **Resolved — source architecture**: The prior `project_spec.md` Python CLI/local-file design conflicted with the adopted web stack. T001 updated its Technical Architecture section and aligned the source requirements with the constitution; this is no longer an open clarification.
2. **Project name versus feature scope**: the constitution and repository describe Jira/Confluence automation, but this feature specification is Jira-only and explicitly excludes Confluence operations. This is not a direct functional contradiction if the constitution governs a broader product, but the boundary should be stated consistently.
3. **Project-wide scope versus query subset**: the source requirements describe all issues under the project key while also limiting each pull to active-sprint or relevant/updated issues. FR-003 preserves the subset but leaves “recently updated” unresolved. Confirm the intended report dataset.
4. **Status label alternatives**: the report's allowed status vocabulary is not settled between On Track/At Risk/Delayed and RAG. FR-016's singular “status label” does not resolve the alternative.

## Recommended Clarification Order

Resolve these before `/speckit.plan`:

1. Confirm application access model and whether it is local-only.
2. Define report period, time zone, Jira issue/sprint selection, and next-week work selection.
3. Approve status labels, classification rules, and defaults.
4. Define burndown data source, calculation, and chart embedding.
5. Decide empty/incomplete-data behavior.
6. Define configuration surface and Jira credential/field-resolution lifecycle.
7. Define archive persistence, same-week rerun behavior, and retention.
8. Decide the scope of Confluence and whether `project_spec.md` should be updated to the web architecture.

This review identifies decisions needed; it does not choose product behavior or modify the constitution/specification.
