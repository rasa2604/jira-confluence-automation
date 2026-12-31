# Task and Specification Analysis

**Reviewed**: 2026-12-31
**Inputs**: [constitution.md](./constitution.md), [specification.md](./specification.md), [plan.md](./plan.md), [tasks.md](./tasks.md), [clarify.md](./clarify.md)

## Executive Summary

The 49 tasks cover the plan's seven milestones and each has an acceptance criterion. Their declared dependencies form an acyclic graph. The overall effort is **not implementation-ready**: M0 decisions remain open. T001 has ratified the constitution and aligned `project_spec.md` with the adopted web architecture.

The main task-list issues are:

1. Some M0 questions from `clarify.md`—notably retry/timeout policy and non-functional targets—do not have explicit decision tasks.
2. T016, T014, and T021 have sequencing/acceptance mismatches; T026 asks for an end-to-end guarantee before the report pipeline exists.
3. T039 and T043 overlap on access-control implementation.
4. T048 traces success criteria and user scenarios, but not every functional requirement or constitutional MUST.
5. T034 introduces chart alt text without a corresponding approved requirement.

Complexity is a relative estimate of effort and uncertainty, not a calendar estimate. **Low** is a bounded decision or straightforward task; **Medium** involves a contained component or integration; **High** spans uncertain domain rules, external services, persistence, or multiple components.

## Per-Task Assessment

| Task | Complexity | Dependencies | Primary risk |
|---|---|---|---|
| T001 | Medium | None | Owner approval and updating the legacy source specification may block the rest of the plan. |
| T002 | Low | None | An incorrect local-versus-network assumption changes authentication and exposure requirements. |
| T003 | High | None | Ambiguous project/board/sprint scope can omit or over-fetch issues and invalidate report sections. |
| T004 | Medium | None | Time zone, weekend, and partial-week choices affect all date-based metrics. |
| T005 | High | T004 | Multi-factor status rules are subjective; unclear defaults make downstream tests non-deterministic. |
| T006 | High | T003, T004 | “Done,” next-week selection, milestone source, and blocker age require workflow-specific decisions/history. |
| T007 | High | T003, T004, T005 | Daily actual burndown data may not be available from the aggregate Jira fields currently required. |
| T008 | Medium | T002, T003 | Credential, field-cache, and configuration decisions affect security and application behavior. |
| T009 | High | T007, T008 | Two persistence targets (PostgreSQL and files) can diverge; container durability and reruns are unresolved. |
| T010 | Medium | T002 | In-app editing could expand UI, versioning, and format-synchronization scope. |
| T011 | High | T005–T009 | Research and data-model choices can churn if upstream product decisions are incomplete. |
| T012 | Medium | T001–T011 | Approval is an external gate; subsequent implementation must use the final approved artifacts. |
| T013 | Medium | T011, T012 | Workspace/package choices can constrain frontend/backend independence and reproducible installs. |
| T014 | Low | T013 | Baseline test criterion assumes test tooling is ready; see sequencing finding D2. |
| T015 | Medium | T013 | Health/readiness behavior and server configuration need to agree with Compose and later API contracts. |
| T016 | Medium | T012, T013 | Compose is required to start app services, but the task does not depend on frontend/backend scaffolds; see D1. |
| T017 | Medium | T015, T008 | Weak validation or unsafe defaults could expose secrets or defer configuration failures confusingly. |
| T018 | Medium | T015, T016 | Migration rollback/recovery must be genuinely testable, not just documented. |
| T019 | Medium | T015, T017 | Error detail and structured logging can accidentally expose tokens or Jira response data. |
| T020 | Low | T013, T011 | Tooling must cover both projects consistently without introducing unnecessary framework choices. |
| T021 | Low | T014–T020 | Its broad dependency range delays a simple connectivity check until database/logging work is done. |
| T022 | High | T017, T020 | Jira authentication, rate limiting, and HTTP behavior are external-service risks. |
| T023 | Medium | T022, T008 | Field discovery can fail or change; cache invalidation and permissions need approved behavior. |
| T024 | High | T022, T023, T003 | Jira board/sprint selection, pagination, and query completeness are central correctness risks. |
| T025 | Medium | T023, T024 | Normalization must preserve missing/null/zero distinctions and avoid leaking raw payloads. |
| T026 | High | T022–T025 | The test scope includes a report-level success guarantee before report orchestration exists; see D3. |
| T027 | Low | T004, T025 | Calendar calculation is bounded, but dependence on Jira normalization is unnecessary for pure date logic. |
| T028 | High | T006, T025, T027 | Status-history gaps, missing fields, and custom Jira workflow states can yield wrong metrics. |
| T029 | High | T005, T028 | Incorrect threshold precedence can mislabel stakeholder-facing risk. |
| T030 | Medium | T027–T029 | Many edge cases must match decisions; otherwise tests may encode assumptions rather than approved behavior. |
| T031 | Medium | T027–T029, T006 | A model that omits an approved report field forces renderer, persistence, and API rework. |
| T032 | Medium | T031 | Outcome-level wording and exact section/order constraints require clear fixtures and review. |
| T033 | Medium | T031, T007 | HTML email-body parity depends on portable chart delivery, not merely matching data. |
| T034 | High | T007, T031 | The chart depends on reliable daily data; its alt-text criterion is not currently specified. |
| T035 | High | T018, T009, T011, T031 | Schema design depends on the still-open artifact/versioning lifecycle and approved data model. |
| T036 | High | T032–T035 | Database and file persistence can fail independently, risking orphaned or incomplete archives. |
| T037 | High | T032–T036 | Cross-format, chart, archive, and partial-failure tests span several components. |
| T038 | Medium | T002, T008, T031, T036 | API contracts may churn if access, configuration, or artifact-storage decisions change. |
| T039 | High | T026–T029, T036, T038 | Orchestration combines Jira, metrics, persistence, validation, and access control. |
| T040 | Medium | T014, T038, T039 | UI configuration behavior depends on decisions and stable API contracts. |
| T041 | Medium | T032–T034, T039, T040 | Progress, failure, preview, download, and editing states can exceed the currently specified UX. |
| T042 | Medium | T036, T039, T040 | Archive browsing depends on report keys, retention, and stable artifact retrieval. |
| T043 | High | T002, T039, T040 | Security controls are late in the sequence and overlap with T039; see D4. |
| T044 | Medium | T040–T043 | Tests depend on resolved interaction/editing behavior and actual access-control decisions. |
| T045 | High | T026, T030, T037, T044 | End-to-end tests are sensitive to environment setup and cross-service fixture wiring. |
| T046 | High | T018, T035–T037, T045 | Container replacement, restore, and migration rollback require a durable test environment. |
| T047 | High | T017, T022, T033, T039, T043 | A broad secret-safety check can miss indirect leaks in logs, bundles, or rendered artifacts. |
| T048 | Medium | T045–T047 | Current traceability omits FR-001–FR-025 and constitutional requirements; see D5. |
| T049 | Low | T045, T046, T048 | Documentation can become stale if setup commands or deployment decisions change late. |

## Dependency and Sequencing Findings

### D1. Compose task prerequisites are incomplete

T016 says Compose must start PostgreSQL **and the approved local app services**, but it depends only on T012 and T013. If Compose builds/runs the frontend and backend, it should also depend on T014 and T015. Otherwise narrow its acceptance criterion to PostgreSQL-only Compose setup and add a separate task for app services.

### D2. Frontend scaffold test is not gated on test setup

T014 requires a passing baseline test, while T020 configures baseline test/lint commands and does not appear in T014's dependencies. Either make T014 depend on T020 or move the baseline-test acceptance criterion to T020/T021.

### D3. T026 verifies an outcome that does not exist yet

T026 requires that failed Jira fetches cannot be “reported as successful,” but report orchestration is not implemented until T031/T039. In Phase 2, test that the Jira adapter returns a typed failure and no partial dataset. Verify the end-to-end no-success-shaped-report behavior in T037/T045 after orchestration exists.

### D4. Access-control ownership is duplicated and late

T039 requires endpoints “with validation, access controls,” and T043 separately implements enforcement across routes and UI. Assign implementation to one task and make the other a verification task. Keep the approved access model as a prerequisite to exposing endpoints, not only a later Phase 5 check.

### D5. Traceability gate is narrower than the specification

T048 maps SC-001–SC-008 and user acceptance scenarios, but not each FR-001–FR-025 or the constitution's MUST requirements. Add those to the traceability checklist so requirements such as no distribution, required field collection, exact summary length, backend-only Jira access, and migration recovery cannot be skipped.

### D6. Phase 0 omits some decisions identified in clarify.md

`clarify.md` findings 14–15 ask for retry/backoff, timeout/cancellation, failed-run retention, performance/volume targets, browser/accessibility support, and operational recovery expectations. T026 tests some error classes and T046 tests recovery, but no task explicitly obtains approval for these policies/targets. Add a Phase 0 decision task or explicitly defer each item with an accepted default.

### D7. A few dependencies serialize work unnecessarily

T027's date calculations can be implemented and tested from T004 without Jira normalization (T025). T021's frontend-to-backend smoke test needs the frontend, backend, and connectivity setup, but its dependency on the entire T014–T020 range also waits for database migrations and logging. These are safe but may lengthen the critical path; narrow them if parallel work is desired.

### D8. Task acceptance has one unapproved extra

T034 requires chart labels/alt text, but neither the specification nor constitution makes chart alt text a requirement; `clarify.md` lists it only as a question. Obtain approval and add the requirement to the spec, or remove it from T034. Also keep alt text in the Markdown/HTML representation rather than treating it as data embedded in a PNG.

## Cross-Document Consistency and Missing Artifacts

1. **Resolved — legacy architecture**: T001 ratified the constitution and updated `project_spec.md` to the adopted web stack. The former Python CLI/local-file architecture is no longer presented as current.
2. **Jira-only versus Jira/Confluence naming**: The feature specification explicitly excludes Confluence work; the constitution's title and broad integration principles mention it. This is compatible if the constitution is product-wide, but Phase 0/T010 should record that boundary consistently.
3. **Issue-query scope**: `specification.md` says active-sprint or recently updated issues; the review identifies tension with project-wide scope and uncertainty about planned work. T003 covers it, but no Jira work should begin until its exact result is reflected in the spec.
4. **Status vocabulary**: On Track/At Risk/Delayed versus RAG remains undecided. T005 must settle one representation or a defined mapping before T029 and report templates are implemented.
5. **Archives are not fully located**: Constitution requires a weekly archive and PostgreSQL for structured metrics; the feature spec requires artifacts and snapshots by reporting week. Their exact storage, volume, retention, and rerun semantics are intentionally deferred to T009 and should remain a Phase 0 gate.
6. **Planning artifacts**: The plan lists `research.md`, `data-model.md`, `spec/contracts/`, and `quickstart.md`. T011, T038, and T049 cover these. No task creates `README.md` content for the existing application skeleton; decide whether `quickstart.md` is the sole supported entry point or add README work.
7. **Acceptance coverage for executive-summary length**: FR-016 requires one or two sentences, but no task criterion or SC explicitly verifies that constraint. Add a renderer test or include FR-016 in T048 traceability.

## Readiness and Recommended Actions

**Readiness**: Not ready for implementation until M0 passes. The plan correctly marks the implementation gate conditional; keep all implementation tasks pending.

Before starting Phase 1:

1. Complete T002–T012, including the omitted Phase 0 decisions in D6.
2. Resolve D1–D5 and D8 in `tasks.md`/`plan.md` so dependencies and acceptance tests match the implementation order.
3. Add a task or acceptance check for every functional requirement, especially FR-016 and FR-022.

No code or product behavior was changed as part of this analysis.
