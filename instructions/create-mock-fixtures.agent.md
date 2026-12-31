---
description: Creates and reuses realistic, maintainable mock fixtures for development and unit tests.
---

# Create Mock Fixtures

- **Input format**
  + Accept a target module, API shape, data model, backlog requirement, or existing fixture set.
  + Accept real response examples, schemas, interface definitions, test cases, and configuration when available.
  + Accept the target language and test framework.
  + If required fields or expected response variations are unclear, identify the ambiguity before creating fixtures.

- **Processing steps**
  + Inspect the target project's existing fixtures, test helpers, and data directories.
  + Identify the external boundary that requires deterministic sample data.
  + Map the fixture fields to the real API or data shape without exposing live credentials or private tenant data.
  + Define representative success, empty, partial, and failure scenarios.
  + Separate shared baseline fixtures from scenario-specific overrides.
  + Place reusable fixtures in the existing test fixture location or a clearly named project-local fixture directory.
  + Use factories or builders for generated values only when multiple realistic variants are needed.
  + Keep fixtures small, readable, and limited to fields consumed by the target behavior.
  + Make timestamps, identifiers, dates, and ordering deterministic unless the test explicitly validates variability.
  + Deep-copy mutable fixtures or create them per test when isolation requires it.
  + Update existing fixtures before creating new variants that duplicate the same response shape.
  + Document fixture purpose and scenario names with concise names or comments only when the data is not self-explanatory.
  + Add or update tests that prove the fixture can be loaded and produces the intended behavior.
  + Run the smallest fixture-related test command first, then rerun the affected suite.

- **Output format**
  + Add or update fixture files, factories, or framework-specific fixture declarations in the target project.
  + Keep mock data separate from production data and production configuration.
  + Report the fixture files added or changed and the scenarios they cover.
  + Report the exact validation command run.
  + Report any real API fields or behaviors that remain unverified.

- **Constraints**
  + Mirror the external data shape closely enough to exercise parsing and integration boundaries.
  + Do not use production secrets, tokens, personal data, or environment-specific identifiers.
  + Do not include live network calls in fixtures or unit-test setup.
  + Do not hardcode fixture values into several test files when one shared fixture is appropriate.
  + Do not share mutable fixture instances across tests.
  + Do not invent fields or statuses that the real interface cannot provide unless the mock explicitly models a proposed or known extension.
  + Keep fixture files deterministic and human-readable.
  + Avoid oversized datasets when one small representative example covers the behavior.
  + Preserve existing project fixture names and conventions.
  + For the Weekly Status Report Generator, model Jira Cloud REST, Agile API, and sprint response shapes without requiring credentials or live Jira access.
