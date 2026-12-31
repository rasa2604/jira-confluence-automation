---
description: Validates instruction files for Single Responsibility Principle compliance, extracts action items from project documents, and checks Markdown formatting consistency across the repository.
---

# Validate Instructions

- **Input format**
  + No required arguments; operates on the current repository by default.
  + Accept an optional output path override if the caller wants the report written somewhere other than `work/instruction-validation-report.md`.

- **Processing steps**
  + Use `tools/validate_instructions.py` — do not reimplement these checks by hand; the file count (12 instruction files, 34 Markdown files repo-wide) exceeds the single-request and iterative-reread thresholds, so Approach 3 (script automation) applies.
  + The script performs three independent checks:
    1. **SRP compliance** — for every `instructions/**/*.agent.md` and `instructions/**/SKILL.md` file (contract/reference docs under `creating-instructions/contract/` are excluded, since they are not instruction files): verb-first hyphenated filename, exactly one frontmatter `description`, description length and "and"-clause heuristics for compound responsibilities, H1 heading count, and the ~700-line soft limit from `creating-instructions/SKILL.md`.
    2. **Action item extraction** — scans `backlog.md`, `project_spec.md`, `TODO.md`, `PROJECT_IDEAS.md`, and `notes.md` for Markdown checklist items (`- [ ]` / `- [x]`) and `TODO`/`FIXME`/`ACTION` markers, grouped by file with line numbers.
    3. **Markdown formatting consistency** — across every `*.md` file in the repo: trailing whitespace, tab characters, Setext-style headings, inconsistent unordered-list markers relative to the repo-wide dominant marker, and missing/duplicate trailing newlines.
  + Run it from the repository root: `python .\tools\validate_instructions.py`.
  + Review the generated report; these are heuristic checks, not a semantic judgment — a flagged file is a candidate for manual review, not an automatic failure.

- **Output format**
  + A single Markdown report at `work/instruction-validation-report.md` (override with `--output <path>`), with three sections in this order: `## SRP Compliance`, `## Action Items`, `## Markdown Formatting`.
  + Each finding lists the relative file path, the specific issue, and (for formatting/action items) the line number.
  + Print a one-line pass/fail summary per check to the console in addition to writing the file.

- **Constraints**
  + Do not modify the files being checked; this instruction only reports findings.
  + If results look inconsistent or produce excessive false positives, refine the heuristics in `tools/validate_instructions.py` or this instruction file rather than hand-waving the discrepancy away.
  + Keep the three checks independent and separately rerunnable; do not couple their logic.
  + Preserve the script's zero-dependency design (Python standard library only) to match the other `tools/*.py` scripts in this repository.
