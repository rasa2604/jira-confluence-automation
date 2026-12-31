---
description: Creates focused, maintainable unit tests for Python code and project modules.
---

# Create Unit Tests

- **Input format**
  + Accept a target module, function, class, file, or backlog requirement.
  + Accept existing test files, fixtures, configuration, and project conventions when available.
  + Accept the runtime or test framework if it differs from pytest.
  + If behavior, expected output, or edge cases are unclear, identify the ambiguity before generating tests.

- **Processing steps**
  + Inspect the target module and the smallest existing test suite that covers it.
  + Reuse the project's test framework and file layout.
  + Identify observable behavior, public inputs, outputs, exceptions, boundary values, and error paths.
  + Write focused tests for behavior that could fail if the implementation is wrong.
  + Separate setup, execution, assertions, and cleanup into readable test code.
  + Mock external systems, network calls, file systems, clocks, and credentials instead of using live dependencies.
  + Use shared fixtures only when they improve reuse across several tests.
  + Cover normal results, boundary conditions, empty or zero values, invalid inputs, and representative failure responses.
  + Keep tests independent; do not rely on execution order or shared mutable state.
  + Prefer one behavior assertion group per test unless a parameterized or subtest loop represents the same behavior clearly.
  + Name tests with the behavior being verified, not only the implementation name.
  + Run the smallest applicable test command first, then run broader tests only when the focused validation succeeds.

- **Output format**
  + Add or update test files under the target project's existing test directory.
  + Add imports, fixtures, helper functions, parameter sets, and mocks only where needed.
  + Report the test files changed and the exact validation command run.
  + Report untested behavior or environment blockers explicitly.

- **Constraints**
  + Test public behavior and observable results instead of implementation details.
  + Do not assert constants, type declarations, framework behavior, or test setup as application behavior.
  + Do not repeat implementation logic in assertions.
  + Do not add integration, end-to-end, live API, or live database tests unless explicitly requested.
  + Do not hardcode credentials, secrets, environment-specific URLs, or machine paths.
  + Use project-local fixtures and mocks for shared or external data.
  + Keep test setup short and test failures actionable.
  + Avoid production-code changes unless required to make the testable behavior accessible or to fix a bug revealed by the tests.
  + For the Weekly Status Report Generator, keep unit tests isolated from live Jira access and use pytest conventions unless the existing project explicitly establishes another framework.
