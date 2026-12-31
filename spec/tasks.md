# Implementation Tasks: Weekly Status Report Generator

**Branch**: `001-weekly-status-report-generator`  
**Plan**: [plan.md](./plan.md)  
**Specification**: [specification.md](./specification.md)  
**Clarification review**: [clarify.md](./clarify.md)

## Execution Rules

- Do not mark a task complete until its acceptance criterion is verified.
- Complete Phase 0 and its milestone before starting feature implementation tasks.
- **Approved foundation carveout**: The owner approved a limited prototype consisting only of a React status page, Express liveness/readiness API, PostgreSQL connectivity, and localhost-only Compose deployment. T013–T016, T020, and T021 may proceed on this foundation baseline. The readiness query verifies connectivity only; it does not complete T018's migration workflow. Jira retrieval, report generation, archive behavior, editing, and other feature work remain blocked on their Phase 0 decisions and T012.
- A task may start only after every listed dependency is complete.
- If an answer changes product behavior, update `specification.md` and `plan.md` before continuing.
- Test external Jira behavior with deterministic fixtures by default; live-Jira verification is opt-in.

## Phase 0 — Clarify Requirements and Baseline Architecture

### Milestone M0: Approved implementation baseline

- [x] **T001 — Ratify constitution and reconcile the source specification**
  - **Acceptance criteria**: The project owner approves `constitution.md`; `project_spec.md` no longer presents the Python CLI/local-file architecture as current, and its remaining product requirements are consistent with the adopted web application.
  - **Depends on**: None.

- [x] **T002 — Decide the web application's access model**
  - **Acceptance criteria**: An approved decision states whether deployment is local-only or network-accessible, whether application authentication/authorization is required, and which users may generate, view, or edit reports.
  - **Depends on**: None.

- [ ] **T003 — Define Jira issue, board, and sprint selection**
  - **Acceptance criteria**: An approved rule defines project scope, the active board/sprint selection, historical sprint range, pagination expectations, and the exact recent-update window; multiple/no active sprint behavior is specified.
  - **Depends on**: None.

- [ ] **T004 — Define reporting dates and time semantics**
  - **Acceptance criteria**: An approved rule defines time zone, Monday–Friday boundaries, behavior for runs before Friday or on weekends, the report “as of” timestamp, and the completion event used for the reporting period.
  - **Depends on**: None.

- [ ] **T005 — Approve status labels, classification rules, and defaults**
  - **Acceptance criteria**: The approved decision defines the displayed status vocabulary, the combination/precedence of all status inputs, default configurable thresholds, and behavior for zero or unavailable committed points.
  - **Depends on**: T004.

- [ ] **T006 — Define work-state, blocker, milestone, and next-week rules**
  - **Acceptance criteria**: Approved definitions specify how Jira “done” states and in-progress work are determined, what qualifies as next-week work, how milestones are identified, and whether blocker age means issue age or time spent blocked; missing owner/date behavior is defined.
  - **Depends on**: T003, T004.

- [ ] **T007 — Define burndown inputs, calculations, and image handling**
  - **Acceptance criteria**: The approved decision defines the burndown percentage formula, actual daily progress data source, ideal-line rules, scope-change/reopen behavior, and how the PNG is represented in Markdown and HTML; it selects Node-based charting or a Python helper.
  - **Depends on**: T003, T004, T005.

- [ ] **T008 — Define configuration and credential contracts**
  - **Acceptance criteria**: An approved contract lists required backend settings, where project/period/threshold settings are configured, their validation rules, how the Story Points field is resolved/cached, and how missing credentials or Jira permissions are reported.
  - **Depends on**: T002, T003.

- [ ] **T009 — Define report and metrics persistence lifecycle**
  - **Acceptance criteria**: An approved design states where Markdown, HTML, and PNG artifacts are stored durably; which structured data is stored in PostgreSQL; same-week rerun/version behavior; retention/deletion; and recovery behavior for partial persistence failures.
  - **Depends on**: T007, T008.

- [ ] **T010 — Confirm product scope and draft-editing behavior**
  - **Acceptance criteria**: The approved scope confirms Jira-only behavior for the initial feature, confirms no automated distribution, and states whether editing happens outside the application or is supported in-app, including how edits are saved.
  - **Depends on**: T002.

- [ ] **T011 — Publish phase-zero technical design artifacts**
  - **Acceptance criteria**: `research.md` records the selected Node.js version, JavaScript/TypeScript approach, package manager, test/lint tools, database driver/migration tool, API validation approach, and artifact-storage/chart dependencies with rationale; `data-model.md` documents the approved entities, persistence contract, and migration/recovery strategy.
  - **Depends on**: T005–T009.

- [ ] **T012 — Update and approve the implementation baseline**
  - **Acceptance criteria**: `specification.md` resolves the blocking questions from T002–T010, `plan.md` reflects the approved choices, and the project owner approves both documents for implementation.
  - **Depends on**: T001–T011.

## Phase 1 — Establish the Runnable Application Foundation

### Milestone M1: Frontend, backend, and database start locally

- [x] **T013 — Initialize frontend/backend package configuration**
  - **Acceptance criteria**: The approved package manager can install dependencies and run documented development, build, and test commands for the separate frontend and backend projects.
  - **Depends on**: T001, T002.

- [x] **T014 — Scaffold the React 18 + Vite frontend**
  - **Acceptance criteria**: The frontend starts in development mode, builds successfully, and has the planned components/pages/services/types structure with a passing baseline test.
  - **Depends on**: T013.

- [x] **T015 — Scaffold the Node.js + Express backend**
  - **Acceptance criteria**: The backend starts successfully, exposes the agreed health/readiness route, and has planned configuration, middleware, routes, service, and storage modules.
  - **Depends on**: T013.

- [x] **T016 — Configure Docker Compose and PostgreSQL 15**
  - **Acceptance criteria**: Compose starts PostgreSQL 15 and the approved local app services, reports database readiness, and uses no committed secrets.
  - **Depends on**: T002, T013.

- [ ] **T017 — Implement backend configuration validation**
  - **Acceptance criteria**: Required settings from T008 are validated; missing or invalid values produce a clear startup or request-time error as approved; `.env.example` contains names/placeholders only.
  - **Depends on**: T015, T008.

- [ ] **T018 — Establish database connection and migration workflow**
  - **Acceptance criteria**: The backend can connect to PostgreSQL, apply a versioned initial migration, and demonstrate the documented rollback or recovery procedure.
  - **Depends on**: T015, T016.

- [ ] **T019 — Establish redacted logging and API error handling**
  - **Acceptance criteria**: Backend errors use the agreed response shape and actionable messages; tests confirm credentials and sensitive Jira response content are not logged.
  - **Depends on**: T015, T017.

- [x] **T020 — Configure baseline test and lint commands**
  - **Acceptance criteria**: Frontend and backend have documented commands that run the selected test/lint tools and pass against the scaffold.
  - **Depends on**: T013.

- [x] **T021 — Verify frontend-to-backend connectivity**
  - **Acceptance criteria**: A frontend smoke test reaches the backend health route through the local Compose frontend proxy, and the test fails clearly when the backend is unavailable.
  - **Depends on**: T014, T015, T016, T020.

## Phase 2 — Build the Jira Integration and Normalized Data Boundary

### Milestone M2: Jira data can be retrieved safely and deterministically

- [ ] **T022 — Implement the Jira Cloud HTTP client**
  - **Acceptance criteria**: The backend sends HTTPS requests using the approved Basic Auth/runtime settings and returns normalized success/error results without exposing credentials.
  - **Depends on**: T017, T020.

- [ ] **T023 — Resolve and validate the Story Points field**
  - **Acceptance criteria**: The client discovers the configured instance's Story Points field using Jira's field API and produces the approved actionable outcome when the field is missing, inaccessible, or changed.
  - **Depends on**: T022, T008.

- [ ] **T024 — Retrieve project issues and sprint data**
  - **Acceptance criteria**: Requests follow T003's project/board/sprint/update-window rules, include required issue and sprint fields, handle pagination, and retrieve the approved historical sprint range.
  - **Depends on**: T022, T023, T003.

- [ ] **T025 — Normalize Jira responses into application data**
  - **Acceptance criteria**: Valid fixtures map to documented issue and sprint types; optional or missing fields remain distinguishable from zero/false values; Jira payload details are not sent directly to the browser.
  - **Depends on**: T023, T024.

- [ ] **T026 — Test Jira success, pagination, and failure cases**
  - **Acceptance criteria**: Deterministic tests cover successful responses, pagination, auth failure, rate limiting, timeout/network/server failures, insufficient permissions, and missing fields; failed or incomplete fetches cannot be reported as successful.
  - **Depends on**: T022–T025.

## Phase 3 — Implement Report-Period, Metrics, and Status Rules

### Milestone M3: Approved business rules pass boundary tests

- [ ] **T027 — Implement reporting-period and “as of” calculations**
  - **Acceptance criteria**: Tests verify the approved time zone, Monday–Friday interval, weekend/partial-week behavior, and report/data freshness timestamps.
  - **Depends on**: T004, T025.

- [ ] **T028 — Implement issue and sprint metrics**
  - **Acceptance criteria**: Tests verify completion percentage, elapsed sprint time, overdue detection, blocked/flagged deduplication, blocker age, missing data, and approved milestone proximity rules.
  - **Depends on**: T006, T025, T027.

- [ ] **T029 — Implement configurable status classification**
  - **Acceptance criteria**: The classifier uses T005's labels, rules, precedence, and configurable thresholds; threshold-boundary and missing/zero-point cases match the approved decisions.
  - **Depends on**: T005, T028.

- [ ] **T030 — Verify metrics and status edge cases**
  - **Acceptance criteria**: Automated tests cover no active sprint, no issues, zero/missing/invalid points, reopened work, overdue work, absent owner/due dates, and status-history gaps with the approved outcomes.
  - **Depends on**: T027–T029.

## Phase 4 — Generate Report Content, Chart, and Persisted Archive

### Milestone M4: Complete draft artifacts and metrics are generated from fixtures

- [ ] **T031 — Define the canonical report data model**
  - **Acceptance criteria**: The model represents the report period, status, all six ordered sections, data freshness, chart reference, draft state, and associated metrics without individual-performance breakdowns.
  - **Depends on**: T027–T029, T006.

- [ ] **T032 — Render the Markdown report**
  - **Acceptance criteria**: Fixture-driven output contains all six required sections in order, outcome-level completion summaries, draft labeling, and the approved image reference.
  - **Depends on**: T031.

- [ ] **T033 — Render the HTML email-body report**
  - **Acceptance criteria**: HTML is generated from the same canonical data as Markdown, follows the approved parity rules, identifies the draft, and presents the chart in the approved portable form.
  - **Depends on**: T031, T007.

- [ ] **T034 — Generate the static burndown PNG**
  - **Acceptance criteria**: The selected chart implementation produces a valid PNG with the approved actual and ideal series, labels/alt text, date boundaries, and missing-data behavior.
  - **Depends on**: T007, T031.

- [ ] **T035 — Add report and metrics persistence schema**
  - **Acceptance criteria**: Versioned PostgreSQL migrations represent the approved report metadata and metrics snapshot; constraints and indexes support report-week retrieval; rollback/recovery is documented.
  - **Depends on**: T018, T009, T011, T031.

- [ ] **T036 — Implement durable report archive and rerun behavior**
  - **Acceptance criteria**: Each successful report is persisted according to T009; Markdown, HTML, and PNG remain retrievable after container recreation; reruns and retention follow the approved policy.
  - **Depends on**: T032–T035.

- [ ] **T037 — Test render parity, chart, archive, and persistence failures**
  - **Acceptance criteria**: Tests verify all sections, format parity, valid PNG output, report-week retrieval, duplicate/rerun behavior, and no success-shaped result when artifact or database persistence fails.
  - **Depends on**: T032–T036.

## Phase 5 — Deliver the React Review and Archive Experience

### Milestone M5: The project manager can generate, review, and retrieve drafts

- [ ] **T038 — Define report and configuration API contracts**
  - **Acceptance criteria**: `spec/contracts/` documents request/response and error shapes for generation, configuration, archive listing, report retrieval, and artifact downloads; contract tests or validation fixtures match the definitions.
  - **Depends on**: T002, T008, T031, T036.

- [ ] **T039 — Implement report-generation and retrieval endpoints**
  - **Acceptance criteria**: Express endpoints trigger manual generation and return/list/retrieve archived drafts according to T038, with validation, access controls, and actionable failures.
  - **Depends on**: T026–T029, T036, T038.

- [ ] **T040 — Build the report-generation and configuration UI**
  - **Acceptance criteria**: The project manager can start a manual run and provide only the settings permitted by T008; invalid settings are explained before submission.
  - **Depends on**: T014, T038, T039.

- [ ] **T041 — Build progress, error, preview, and download flows**
  - **Acceptance criteria**: The UI shows generation progress and actionable failure states, previews the draft, and exposes Markdown, HTML, and PNG according to T010 and T007 without implying success after failure.
  - **Depends on**: T032–T034, T039, T040.

- [ ] **T042 — Build archive browsing and report retrieval UI**
  - **Acceptance criteria**: The project manager can find an archived report by the approved week/date key and open or download its corresponding artifacts and metrics summary.
  - **Depends on**: T036, T039, T040.

- [ ] **T043 — Enforce the approved application access model**
  - **Acceptance criteria**: Routes and UI enforce T002's local-only or authenticated access rules; browser code contains no Jira credentials and does not call Atlassian APIs.
  - **Depends on**: T002, T039, T040.

- [ ] **T044 — Test the React review workflow**
  - **Acceptance criteria**: Frontend tests cover generation, configuration validation, loading/error states, draft preview/download, archive retrieval, and the approved edit workflow.
  - **Depends on**: T040–T043.

## Phase 6 — Integrated Verification and Release Readiness

### Milestone M6: Acceptance criteria pass in the Compose environment

- [ ] **T045 — Run the Compose end-to-end acceptance suite**
  - **Acceptance criteria**: Controlled Jira fixtures exercise the user journeys through the UI, backend, PostgreSQL, report renderers, and archive; results satisfy the approved specification scenarios.
  - **Depends on**: T026, T030, T037, T044.

- [ ] **T046 — Verify migrations and persistence recovery**
  - **Acceptance criteria**: Tests demonstrate fresh database setup, migration rollback/recovery, artifact persistence after container recreation, and documented restore behavior.
  - **Depends on**: T018, T035–T037, T045.

- [ ] **T047 — Verify credential and output safety**
  - **Acceptance criteria**: Automated checks or documented inspection confirm secrets are absent from committed files, browser bundles, API responses, logs, Markdown/HTML reports, and error messages.
  - **Depends on**: T017, T022, T033, T039, T043.

- [ ] **T048 — Verify all specification success criteria**
  - **Acceptance criteria**: A traceability checklist maps SC-001 through SC-008 and each approved acceptance scenario to passing tests or recorded verification evidence; unresolved failures block release readiness.
  - **Depends on**: T045–T047.

- [ ] **T049 — Complete setup and user documentation**
  - **Acceptance criteria**: `quickstart.md` documents prerequisites, Compose startup, configuration, migration, report generation, draft review, archive retrieval, and known limitations; all documented commands are verified.
  - **Depends on**: T045, T046, T048.

## Milestone Summary

| Milestone | Outcome | Gate |
|---|---|---|
| M0 | Approved implementation baseline | Constitution ratified; source architecture reconciled; blocking product decisions recorded |
| M1 | Runnable frontend/backend/database foundation | Compose, health checks, configuration, migrations, and baseline tests pass |
| M2 | Safe Jira data boundary | Approved queries and failure behavior pass deterministic tests |
| M3 | Deterministic metrics and status | Approved rules and edge cases pass boundary tests |
| M4 | Complete archived report drafts | Markdown/HTML/PNG parity and persistence tests pass |
| M5 | Project-manager review experience | Manual generation, access control, preview/download, and archive retrieval work |
| M6 | Release readiness | End-to-end acceptance, persistence, security, and documentation checks pass |
