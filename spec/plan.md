# Implementation Plan: Weekly Status Report Generator

**Branch**: `001-weekly-status-report-generator` | **Date**: 2026-12-31 | **Spec**: [specification.md](./specification.md)

**Inputs**: [constitution.md](./constitution.md), [specification.md](./specification.md), [clarify.md](./clarify.md)

## Summary

Build a manually triggered web application that retrieves the configured Jira project's sprint and issue data, computes team-level status and risks, generates a stakeholder-ready draft with a static burndown chart, and retains the Markdown/HTML report and metrics for review and future comparison.

The implementation must use React 18 + Vite, Node.js + Express, and PostgreSQL 15 through Docker Compose. Jira access remains backend-only. The full report feature still requires the open product and architecture decisions in `clarify.md`.

### Approved foundation prototype

The project owner approved a narrow prototype carveout so the technical foundation can be run before the remaining Phase 0 product decisions are complete. This increment consists only of a React status page, an Express liveness/readiness API, PostgreSQL connectivity, and a localhost-only Docker Compose deployment. It does not retrieve Jira data, generate or archive reports, or implement draft editing or authentication. Those features remain blocked on the applicable Phase 0 decisions and tasks.

## Technical Context

**Language/Version**: Node.js 24 LTS and TypeScript for frontend and backend; React 18 is required.

**Primary Dependencies**: npm, Vite, React 18, Express, and `pg` for the foundation. Migration, validation, and report/chart dependencies remain subject to the full Phase 0 design.

**Storage**: PostgreSQL 15 for structured application data and sprint metrics. Durable location and format for Markdown, HTML, and PNG artifacts: NEEDS CLARIFICATION.

**Testing**: Vitest for frontend tests and Node's test runner through `tsx` for backend tests. Foundation smoke tests use the local Docker Compose stack; future Jira tests use deterministic fixtures and do not require live credentials.

**Target Platform**: Docker Compose local environment. The frontend and PostgreSQL development port are published to the host on loopback only; the backend remains on the private Compose network. The initial deployment has no application-level login and is intended for one project manager on a trusted host; LAN/internet access is prohibited.

**Project Type**: Web application with separate frontend and backend.

**Performance Goals**: NEEDS CLARIFICATION. No response-time or maximum-project-size targets are defined.

**Constraints**:
- Preserve the report requirements and limits in [specification.md](./specification.md).
- Keep Jira/Confluence credentials and API calls on the backend; the initial report feature is Jira-only.
- Do not automatically distribute reports or present partial Jira results as successful.
- PostgreSQL 15 is the authoritative store for structured application data and persisted sprint metrics.
- Use version-controlled database migrations with a rollback or recovery strategy.
- Resolve whether the static PNG is generated in Node.js or by a separate Python helper before selecting runtime dependencies.

**Scale/Scope**: Initial use is one project manager and Jira project `EPMCDMETST`; team size in the source requirements is 10. Maximum issue count, concurrent users, and historical retention are NEEDS CLARIFICATION.

## Constitution Check

**Gate: Conditional — this plan remains a draft until the Phase 0 decisions are closed. The constitution is ratified and the source specification is aligned.**

- **Stakeholder-focused outcomes**: Pass. Report contents preserve team-level, executive/client-facing summaries and exclude individual performance breakdowns.
- **Application boundaries and stack**: Pass. Frontend uses React/Vite; Express owns API, Jira access, validation, and report orchestration; PostgreSQL 15 runs through Docker Compose.
- **Secure integration**: Pass as a design constraint. T002 decides localhost-only access with no app login; runtime configuration and credential validation details must still be settled before implementation.
- **Reviewable automation**: Pass. Generation is manual, reports remain drafts, and distribution is out of scope.
- **Data integrity and traceability**: Conditional. PostgreSQL is selected for structured data; durable report/chart artifact storage and rerun behavior remain undecided.
- **Testability and truthful results**: Pass as a plan constraint. Each implementation phase includes focused automated tests, and Jira failures must not produce success-shaped partial reports.
- **Source-document alignment**: Pass. `project_spec.md` Section 10 is reconciled with the adopted web stack under T001.

**Required gate before feature implementation**: Close the blocking decisions identified in [clarify.md](./clarify.md) and approve the baseline through T012. The approved foundation prototype is the only exception; do not begin Jira-backed report behavior until the issue query, status rules, reporting-period semantics, and failure/empty-data behavior are approved.

## Milestones and Phases

### Phase Overview

1. **Phase 0 — Clarify requirements and baseline architecture**: Resolve open product and architecture decisions; approve the implementation baseline.
2. **Phase 1 — Establish the runnable application foundation**: Set up the React frontend, Express backend, PostgreSQL 15, Docker Compose, configuration, and test tooling.
3. **Phase 2 — Build the Jira integration and normalized data boundary**: Retrieve, validate, and normalize Jira project, sprint, and issue data.
4. **Phase 3 — Implement report-period, metrics, and status rules**: Calculate reporting dates, sprint metrics, blockers, risks, and approved status classifications.
5. **Phase 4 — Generate report content, chart, and persisted archive**: Render draft Markdown/HTML and PNG outputs, and persist the approved report artifacts and metrics.
6. **Phase 5 — Deliver the React review and archive experience**: Enable manual generation, draft review, retrieval, and archive browsing.
7. **Phase 6 — Integrated verification and release readiness**: Verify the full Compose workflow, acceptance criteria, security, persistence, and documentation.

### Phase 0 — Clarify requirements and baseline architecture

**Milestone M0: Approved implementation baseline**

Resolve the decisions that would otherwise force implementation guesses:

- Confirm whether the app is local-only or requires user authentication and authorization.
- Define the Jira issue query, board/sprint selection, recently-updated window, and next-week work source.
- Approve status labels, classification rules, default thresholds, and behavior for zero/missing story points.
- Define week/time-zone/as-of semantics and no-sprint/no-data behavior.
- Define burndown percentage and daily history source; decide Node chart generation versus a Python helper.
- Choose the configuration surface and mandatory backend environment values.
- Define report/PNG storage, persistence across container recreation, same-week reruns, and retention.
- Confirm Confluence remains outside the initial report feature.
- Reconcile `project_spec.md` with the approved architecture and ratify `constitution.md`.

**Exit criteria**: Updated, approved specification has no unresolved behavior that blocks data selection, status calculation, chart generation, access control, or persistence. Record dependency and runtime choices for the next phase.

### Phase 1 — Establish the runnable application foundation

**Milestone M1: Frontend, backend, and database start locally**

- Implement the existing `weekly-status-report/` skeleton as separate frontend and backend applications.
- Establish package/dependency management, development/build commands, linting, and selected test tooling.
- Configure Docker Compose for the PostgreSQL 15 service and required local application services.
- Add backend configuration loading and validation; provide a safe `.env.example` without credentials.
- Add database connection management, initial migration workflow, health/readiness behavior, and migration rollback or recovery documentation.
- Establish redacted structured logging and a consistent actionable API error format.
- Add frontend-to-backend connectivity and baseline tests.

**Exit criteria**: Compose starts the agreed services, the backend can validate configuration and connect to PostgreSQL, the frontend can reach the backend, and focused checks pass. No Jira calls or report logic are required yet.

### Phase 2 — Build the Jira integration and normalized data boundary

**Milestone M2: Jira data can be retrieved safely and deterministically**

- Implement the backend Jira Cloud client using the approved credential configuration and HTTPS.
- Resolve the instance-specific Story Points field and report field-resolution failures clearly.
- Implement approved project, board, active-sprint, historical-sprint, and issue queries, including pagination and the agreed recent-update window.
- Normalize Jira responses into application-level issue and sprint data without exposing Jira response details to the frontend.
- Handle authentication failures, rate limits, timeouts, network errors, server errors, and insufficient permissions without producing partial success.
- Add deterministic fixtures and tests for successful responses, pagination, missing fields, and failure paths; keep live-Jira tests opt-in.

**Exit criteria**: Contract tests demonstrate correct query scope and normalized output, and all required Jira failure classes return actionable errors without leaking credentials.

### Phase 3 — Implement report-period, metrics, and status rules

**Milestone M3: Approved business rules pass boundary tests**

- Implement the approved reporting-period calculation, time zone, and report “as of” timestamp.
- Calculate completed/committed points, elapsed-sprint comparison, overdue issues, blockers, and milestone proximity using the clarified definitions.
- Apply approved status labels, precedence, and configurable threshold values.
- Define safe behavior for zero or unavailable story points, absent owners/dates, no active sprint, no issues, and status-history gaps.
- Add focused tests for each rule and its boundary cases.

**Exit criteria**: The same fixture and configuration produce deterministic status and metrics, and all approved edge cases have explicit test coverage.

### Phase 4 — Generate report content, chart, and persisted archive

**Milestone M4: Complete draft artifacts and metrics are generated from fixtures**

- Build a single report data model used by both Markdown and HTML rendering.
- Render the six required sections in order, preserving audience-appropriate wording and team-level reporting.
- Implement the approved static PNG burndown series and ideal line; make the image usable from both report formats.
- Clearly mark outputs as drafts and provide the agreed report date, data-freshness indicator, and unavailable-data presentation.
- Persist structured metrics in PostgreSQL and save Markdown, HTML, and PNG artifacts according to the approved archive and rerun policy.
- Implement consistency, chart, archive, and database-failure tests, including recovery from partial persistence failures.

**Exit criteria**: Fixture-driven runs produce valid Markdown/HTML and PNG artifacts with matching report data, persist the associated metrics, and satisfy the approved archive rules.

### Phase 5 — Deliver the React review and archive experience

**Milestone M5: Project manager can generate, review, and retrieve drafts**

- Add a manual report-generation flow using the agreed project, period, and threshold settings.
- Show progress and actionable errors without implying success on a failed or incomplete Jira run.
- Provide report preview and Markdown/HTML/chart access; implement editing only if the clarification phase approves in-app editing.
- Add weekly archive browsing and retrieval based on the agreed storage and retention model.
- Apply the approved application access-control model and prevent direct browser access to Jira credentials or APIs.
- Add frontend tests for generation, loading/error states, preview/download, and archive retrieval.

**Exit criteria**: A project manager can complete the approved end-to-end review workflow; no automated email, Slack, Teams, or Confluence distribution is present.

### Phase 6 — Integrated verification and release readiness

**Milestone M6: Acceptance criteria pass in the Compose environment**

- Run frontend/backend unit and contract suites, database migration checks, and integration tests using controlled fixtures.
- Verify Compose startup, database readiness, migrations, archive persistence across container recreation, and documented recovery behavior.
- Verify credentials are absent from browser assets, generated reports, errors, and logs.
- Verify all six sections, output parity, PNG availability, status rules, and report-week archival against the approved acceptance scenarios.
- Complete user-facing setup and operation documentation, including configuration, draft review, and known limitations.

**Exit criteria**: All required acceptance criteria pass, known limitations are documented, and no unresolved Phase 0 blocker remains.

## Dependencies and Phase Gates

- Phase 1 depends on Phase 0 decisions for Node.js version, package/test tooling, access model, and Docker Compose service scope.
- Phase 2 depends on approved Jira query scope, board/sprint selection, field resolution, and runtime credential configuration.
- Phase 3 depends on approved reporting dates, definitions of Done/overdue/blocked/age, and status thresholds.
- Phase 4 depends on an approved burndown data source, chart strategy, output-image handling, and archive persistence model.
- Phase 5 depends on approved configuration and authentication UX, plus stable report and archive API contracts.
- Phase 6 depends on all prior milestones and the constitution/source-spec reconciliation.

If a Phase 0 decision changes functional behavior, update [specification.md](./specification.md) and its acceptance criteria before implementation tasks are generated.

## Project Structure

### Documentation

```text
spec/
├── constitution.md       # Project principles and technology constraints
├── specification.md      # User journeys and product requirements
├── clarify.md            # Review findings and decisions to resolve
├── plan.md               # This implementation plan
├── research.md           # Phase 0 research outcomes (to be created)
├── data-model.md         # Approved entities and persistence design (to be created)
├── quickstart.md         # Local setup and verification guide (to be created)
├── contracts/            # Approved API contracts (to be created)
└── tasks.md              # Dependency-ordered implementation tasks (later Spec Kit phase)
```

### Source Code

```text
weekly-status-report/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── types/
│   └── tests/                    # Add during Phase 1
├── backend/
│   ├── src/
│   │   ├── config/
│   │   ├── middleware/
│   │   ├── routes/
│   │   ├── services/
│   │   │   ├── jira/
│   │   │   ├── metrics/
│   │   │   └── reports/
│   │   └── storage/
│   └── tests/                    # Unit, contract, and integration suites
├── data/                         # Runtime data only if approved; exclude from source control
├── reports/                      # Durable generated artifacts per approved storage decision
├── tools/
│   └── chart_generator.py        # Existing placeholder; retain only if Phase 0 selects Python charting
└── docker-compose.yml
```

**Structure Decision**: Use the existing `weekly-status-report/` web-application skeleton. Keep React UI and Express/Jira/report logic separated, with PostgreSQL accessed only by the backend. Add tests beneath each application. Keep generated data and report artifacts out of committed source; their durable storage mechanism is a Phase 0 decision.

## Complexity Tracking

No constitution violations are proposed. A separate chart helper, additional service, or external artifact store must be justified during Phase 0 before it is added to the design.
