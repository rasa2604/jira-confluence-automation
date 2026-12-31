# Jira/Confluence Automation Constitution

This constitution governs the Weekly Status Report Generator initiative and its Atlassian integrations.

## Core Principles

### I. Stakeholder-Focused Outcomes
Reports MUST emphasize progress, risks, outcomes, and upcoming work in language appropriate for senior leadership, clients, and business stakeholders. They MUST NOT expose individual performance breakdowns or substitute raw ticket listings for outcome-level summaries.

### II. Clear Application Boundaries
The React frontend MUST communicate with the application through the Node.js/Express backend API. The backend owns validation, report generation, business rules, persistence, and all Jira or Confluence API access. Browser code MUST NOT call Atlassian APIs directly or contain integration credentials.

### III. Secure and Safe Atlassian Integration
Credentials MUST remain server-side, outside source control, and out of logs and client responses. Integrations MUST use HTTPS, validate inputs, request only the access needed, and handle authentication, network, and rate-limit failures explicitly. An API failure MUST NOT produce a partial or success-shaped report.

### IV. Reliable, Reviewable Automation
Report generation MUST be a deliberate user-triggered operation. Generated reports MUST be clearly identified as drafts for human review; this project MUST NOT automatically distribute reports. Any future operation that changes Jira or Confluence data MUST have explicit, narrowly scoped behavior and an auditable outcome.

### V. Data Integrity and Traceability
PostgreSQL 15 is the authoritative database for structured application data and persisted sprint metrics. Database changes MUST use version-controlled migrations and preserve data integrity through constraints and transactions where appropriate. Required Markdown and HTML report outputs and their weekly archive behavior MUST remain available unless the project specification is explicitly changed.

### VI. Testable Changes and Truthful Results
Business rules, report rendering, API behavior, persistence, and failure handling MUST be testable independently. Changes MUST include focused automated tests for introduced behavior, and external Jira/Confluence calls MUST be isolated so routine tests do not depend on live services. User-visible errors and logs MUST be actionable without exposing secrets or misleading users about completed work.

## Technical Constraints

- Frontend: React 18 + Vite.
- Backend: Node.js + Express.
- Database: PostgreSQL 15, run in a Docker container and orchestrated via Docker Compose.
- Docker Compose MUST define the local application services, including the PostgreSQL 15 database. Secrets MUST be supplied at runtime and MUST NOT be committed in Compose files or environment files.
- The existing product requirements for Jira Cloud data, report sections, static burndown PNG output, Markdown/HTML drafts, and local review remain in force unless separately amended.

## Development Workflow

- Each feature MUST have a clear user outcome and verifiable acceptance criteria before implementation.
- Technical plans MUST preserve the frontend/backend boundary and describe API and database changes before they are implemented.
- Database schema changes MUST include a migration and a rollback or recovery strategy.
- Implementation MUST be checked with focused automated tests and relevant frontend/backend build or validation commands before it is considered complete.
- Changes to report behavior MUST preserve the required audience, section order, draft status, and archive outputs unless those requirements are explicitly revised.

## Governance

This constitution records the project's agreed principles and technology direction. Changes to these principles or the required stack MUST be reviewed and reflected in a version update; exceptions MUST be documented with their scope and rationale.

The current [project_spec.md](../project_spec.md) still describes a Python CLI and local-file persistence. Before implementation planning, reconcile its Technical Architecture section with this constitution. This update establishes the architecture direction only; it does not silently change the product's functional requirements.

**Version**: 0.1.0 | **Ratified**: Pending project-owner review | **Last Amended**: 2026-12-31
