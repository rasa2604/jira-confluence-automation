# Module 15 Completion Report

## Script Metadata
- Filename: `tools/validate_instructions.py`
- Language: Python 3.13 (standard library only — no third-party dependencies, matching the convention of the other scripts in `tools/`)
- Purpose: bulk-processes every Markdown file in the repository to perform three independent checks in one pass — (1) Single Responsibility Principle heuristics on instruction/skill files under `instructions/`, (2) extraction of action items (`- [ ]`/`- [x]` checklist items and `TODO`/`FIXME`/`ACTION` markers) from a fixed set of project documents, and (3) Markdown formatting consistency (trailing whitespace, tabs, Setext headings, non-standard en/em-dash list markers, inconsistent top-level list markers, missing trailing newlines) across all Markdown files found. Results are written to a single consolidated Markdown report.

## Script Contents

```python
"""Validate instruction files, extract action items, and check Markdown formatting.

Run from the repository root:
    python .\\tools\\validate_instructions.py
"""

import argparse
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

PROJECT_DOCS = ["backlog.md", "project_spec.md", "TODO.md", "PROJECT_IDEAS.md", "notes.md"]

EXCLUDED_DIR_NAMES = {".git", "__pycache__", ".venv", "venv", "env", "node_modules"}

LINE_LIMIT_SOFT = 700
DESCRIPTION_LENGTH_LIMIT = 200

CHECKLIST_RE = re.compile(r"^\s*[-*+\u2013\u2014]\s*\[([ xX])\]\s*(.+)$")
MARKER_RE = re.compile(r"\b(TODO|FIXME|ACTION)\b:?\s*(.*)$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
LIST_MARKER_RE = re.compile(r"^(\s*)([-*+\u2013\u2014])\s+\S")
NONSTANDARD_LIST_MARKERS = {"\u2013", "\u2014"}


def relpath(path: Path) -> str:
    return path.relative_to(REPO_ROOT).as_posix()


def find_frontmatter_end(lines: list[str]) -> int:
    """Return the index of the closing '---' delimiter, or -1 if no frontmatter."""
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return i
    return -1


def parse_frontmatter_description(lines: list[str], fm_end: int) -> str | None:
    if fm_end == -1:
        return None
    for line in lines[1:fm_end]:
        match = re.match(r"^description:\s*(.+)$", line)
        if match:
            return match.group(1).strip()
    return None


def check_srp(instruction_files: list[Path]) -> list[dict]:
    results = []
    for path in instruction_files:
        text = path.read_text(encoding="utf-8-sig")
        lines = text.splitlines()
        issues = []

        if path.name not in ("SKILL.md", "main.agent.md"):
            stem = path.name[: -len(".agent.md")]
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)+", stem):
                issues.append(
                    f"Filename `{path.name}` is not verb-first, hyphen-separated lowercase "
                    "(e.g. `create-thing.agent.md`)."
                )

        fm_end = find_frontmatter_end(lines)
        description = parse_frontmatter_description(lines, fm_end)
        if description is None:
            issues.append("Missing YAML frontmatter `description:` field.")
        else:
            if len(description) > DESCRIPTION_LENGTH_LIMIT:
                issues.append(
                    f"`description` is {len(description)} chars "
                    f"(> {DESCRIPTION_LENGTH_LIMIT}-char soft limit) — long compound "
                    "descriptions often signal multiple responsibilities."
                )
            and_clauses = re.split(r"\band\b", description, flags=re.IGNORECASE)
            if len(and_clauses) > 3:
                issues.append(
                    f"`description` contains {len(and_clauses) - 1} 'and' clauses — may combine "
                    "more than one responsibility (2+ 'and's is a common, usually benign, English "
                    "construction; 3+ is a stronger signal)."
                )

        line_count = len(lines)
        if line_count > LINE_LIMIT_SOFT:
            issues.append(
                f"File is {line_count} lines (> recommended {LINE_LIMIT_SOFT}-line soft limit "
                "per creating-instructions/SKILL.md) — consider splitting."
            )

        h1_count = len(re.findall(r"^# ", text, re.MULTILINE))
        if h1_count > 1:
            issues.append(f"Multiple H1 headings ({h1_count}) found — may indicate more than one topic.")

        results.append(
            {
                "file": relpath(path),
                "lines": line_count,
                "description": description,
                "issues": issues,
            }
        )
    return results


def extract_action_items(doc_paths: list[Path]) -> dict:
    results = {}
    for path in doc_paths:
        if not path.exists():
            continue
        items = []
        for lineno, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), start=1):
            checklist_match = CHECKLIST_RE.match(line)
            if checklist_match:
                checked = checklist_match.group(1).lower() == "x"
                items.append({"line": lineno, "checked": checked, "text": checklist_match.group(2).strip()})
                continue
            marker_match = MARKER_RE.search(line)
            if marker_match:
                items.append({"line": lineno, "checked": None, "text": line.strip()})
        results[relpath(path)] = items
    return results


def check_markdown_formatting(md_files: list[Path]) -> list[dict]:
    file_reports = []
    marker_counts: dict[str, int] = {"-": 0, "*": 0, "+": 0}
    per_file_top_markers: dict[str, dict[str, int]] = {}

    for path in md_files:
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig", errors="replace")
        lines = text.splitlines()
        fm_end = find_frontmatter_end(lines)

        in_fence = False
        trailing_ws_lines = []
        tab_lines = []
        setext_lines = []
        nonstandard_marker_lines = []
        file_top_markers: dict[str, int] = {"-": 0, "*": 0, "+": 0}

        for i, line in enumerate(lines):
            if i <= fm_end:
                continue
            if FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue

            if line != line.rstrip():
                trailing_ws_lines.append(i + 1)
            if "\t" in line:
                tab_lines.append(i + 1)

            stripped = line.strip()
            if i > 0 and stripped and re.fullmatch(r"=+", stripped) and lines[i - 1].strip():
                setext_lines.append(i + 1)
            elif (
                i > 0
                and stripped
                and re.fullmatch(r"-{2,}", stripped)
                and lines[i - 1].strip()
                and not lines[i - 1].strip().startswith("#")
            ):
                setext_lines.append(i + 1)

            list_match = LIST_MARKER_RE.match(line)
            if list_match:
                indent, marker = list_match.groups()
                if marker in NONSTANDARD_LIST_MARKERS:
                    nonstandard_marker_lines.append(i + 1)
                elif indent == "":
                    # Only compare top-level markers; nested sub-bullets intentionally use
                    # a different marker (e.g. `+`) per this repo's documented convention.
                    file_top_markers[marker] += 1
                    marker_counts[marker] += 1

        per_file_top_markers[relpath(path)] = file_top_markers

        issues = []
        if trailing_ws_lines:
            shown = trailing_ws_lines[:5]
            suffix = "…" if len(trailing_ws_lines) > 5 else ""
            issues.append(f"Trailing whitespace on line(s): {shown}{suffix}")
        if tab_lines:
            shown = tab_lines[:5]
            suffix = "…" if len(tab_lines) > 5 else ""
            issues.append(f"Tab character(s) on line(s): {shown}{suffix}")
        if setext_lines:
            issues.append(f"Setext-style heading underline on line(s): {setext_lines} — prefer ATX `#` headings.")
        if nonstandard_marker_lines:
            shown = nonstandard_marker_lines[:5]
            suffix = "…" if len(nonstandard_marker_lines) > 5 else ""
            issues.append(
                f"Line(s) {shown}{suffix} use an en/em dash as a list marker instead of `-`/`*`/`+` "
                "— CommonMark/GitHub will not render this as a list or checkbox."
            )
        if not raw.endswith(b"\n"):
            issues.append("File does not end with a trailing newline.")
        elif raw.endswith(b"\n\n\n"):
            issues.append("File ends with multiple blank lines.")

        file_reports.append({"file": relpath(path), "issues": issues})

    dominant_marker = max(marker_counts, key=lambda m: marker_counts[m]) if any(marker_counts.values()) else None
    if dominant_marker:
        for report in file_reports:
            markers = per_file_top_markers[report["file"]]
            used = [m for m, count in markers.items() if count > 0]
            off_markers = [m for m in used if m != dominant_marker]
            if off_markers:
                report["issues"].append(
                    f"Uses top-level list marker(s) {off_markers} instead of the repo-wide "
                    f"dominant marker `{dominant_marker}` ({marker_counts[dominant_marker]} "
                    "top-level uses across the repo)."
                )

    return file_reports


def render_report(srp_results, action_items, formatting_results) -> str:
    lines = ["# Instruction & Markdown Validation Report", ""]

    lines.append("## SRP Compliance")
    lines.append("")
    flagged = [r for r in srp_results if r["issues"]]
    lines.append(f"Checked {len(srp_results)} instruction/skill files; {len(flagged)} flagged for review.")
    lines.append("")
    for result in srp_results:
        status = "FAIL" if result["issues"] else "PASS"
        lines.append(f"- **{result['file']}** — {status} ({result['lines']} lines)")
        for issue in result["issues"]:
            lines.append(f"  - {issue}")
    lines.append("")

    lines.append("## Action Items")
    lines.append("")
    total_items = sum(len(items) for items in action_items.values())
    lines.append(f"Extracted {total_items} action item(s) across {len(action_items)} project document(s).")
    lines.append("")
    for doc, items in action_items.items():
        lines.append(f"### {doc}")
        if not items:
            lines.append("- None found.")
            continue
        for item in items:
            if item["checked"] is None:
                lines.append(f"- line {item['line']}: {item['text']}")
            else:
                box = "[x]" if item["checked"] else "[ ]"
                lines.append(f"- line {item['line']}: {box} {item['text']}")
        lines.append("")

    lines.append("## Markdown Formatting")
    lines.append("")
    flagged_fmt = [r for r in formatting_results if r["issues"]]
    lines.append(f"Checked {len(formatting_results)} Markdown files; {len(flagged_fmt)} flagged for review.")
    lines.append("")
    for result in formatting_results:
        status = "FAIL" if result["issues"] else "PASS"
        lines.append(f"- **{result['file']}** — {status}")
        for issue in result["issues"]:
            lines.append(f"  - {issue}")

    lines.append("")
    return "\n".join(lines)


def main() -> None:
    global REPO_ROOT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=str(REPO_ROOT),
        help="Root directory to scan (defaults to this script's repository root). "
        "Useful for running against an isolated test-fixture directory.",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Path to write the Markdown report to (defaults to <root>/work/instruction-validation-report.md).",
    )
    args = parser.parse_args()

    REPO_ROOT = Path(args.root).resolve()
    output_path = Path(args.output) if args.output else REPO_ROOT / "work" / "instruction-validation-report.md"

    instruction_files = sorted(REPO_ROOT.glob("instructions/**/*.agent.md")) + sorted(
        REPO_ROOT.glob("instructions/**/SKILL.md")
    )
    project_docs = [REPO_ROOT / name for name in PROJECT_DOCS]
    md_files = sorted(
        p for p in REPO_ROOT.rglob("*.md") if not EXCLUDED_DIR_NAMES & set(p.parts)
    )

    srp_results = check_srp(instruction_files)
    action_items = extract_action_items(project_docs)
    formatting_results = check_markdown_formatting(md_files)

    report = render_report(srp_results, action_items, formatting_results)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")

    srp_fail = sum(1 for r in srp_results if r["issues"])
    fmt_fail = sum(1 for r in formatting_results if r["issues"])
    total_items = sum(len(items) for items in action_items.values())
    print(f"SRP compliance: {len(srp_results) - srp_fail}/{len(srp_results)} passed")
    print(f"Action items extracted: {total_items} across {len(action_items)} documents")
    print(f"Markdown formatting: {len(formatting_results) - fmt_fail}/{len(formatting_results)} passed")
    try:
        print(f"Report written to: {output_path.relative_to(REPO_ROOT).as_posix()}")
    except ValueError:
        print(f"Report written to: {output_path}")


if __name__ == "__main__":
    main()
```

## Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--root` | Root directory to scan for instruction files and Markdown files. Lets the script run against an isolated directory (e.g. a test fixture) instead of always targeting this repository. | This script's own repository root (`Path(__file__).resolve().parent.parent`) |
| `--output` | Path to write the generated Markdown report to. | `<root>/work/instruction-validation-report.md` |

Internal configuration constants (not CLI-exposed, edited directly in the script if the scope needs to change):

| Constant | Description | Value |
|---|---|---|
| `PROJECT_DOCS` | Project documents scanned for action items | `["backlog.md", "project_spec.md", "TODO.md", "PROJECT_IDEAS.md", "notes.md"]` |
| `EXCLUDED_DIR_NAMES` | Directory names skipped during the Markdown file walk | `{".git", "__pycache__", ".venv", "venv", "env", "node_modules"}` |
| `LINE_LIMIT_SOFT` | Soft line-count limit for an instruction file before it's flagged as an SRP risk | `700` |
| `DESCRIPTION_LENGTH_LIMIT` | Soft character limit for a frontmatter `description` before it's flagged as possibly compound | `200` |

## Test Run Output

Ran against a small, isolated 4-file fixture (`instructions/create-widget.agent.md` — a deliberately clean single-purpose instruction with proper frontmatter; `instructions/BadName.agent.md` — deliberately bad filename, no frontmatter, and a compound multi-responsibility description; `TODO.md` — two checklist items; `README.md` — one line with trailing whitespace), via:

```
python .\tools\validate_instructions.py --root <fixture-dir> --output <fixture-dir>\report.md
```

Console output:
```
SRP compliance: 1/2 passed
Action items extracted: 2 across 1 documents
Markdown formatting: 4/5 passed
Report written to: report.md
```

Generated report contents:
```markdown
# Instruction & Markdown Validation Report

## SRP Compliance

Checked 2 instruction/skill files; 1 flagged for review.

- **instructions/BadName.agent.md** — FAIL (3 lines)
  - Filename `BadName.agent.md` is not verb-first, hyphen-separated lowercase (e.g. `create-thing.agent.md`).
  - Missing YAML frontmatter `description:` field.
- **instructions/create-widget.agent.md** — PASS (7 lines)

## Action Items

Extracted 2 action item(s) across 1 project document(s).

### TODO.md
- line 3: [ ] Write the test fixture
- line 4: [x] Create the test directory

## Markdown Formatting

Checked 5 Markdown files; 1 flagged for review.

- **instructions/BadName.agent.md** — PASS
- **instructions/create-widget.agent.md** — PASS
- **README.md** — FAIL
  - Trailing whitespace on line(s): [3]
- **report.md** — PASS
- **TODO.md** — PASS
```

**Note on this test run:** the first attempt against this fixture surfaced a real bug — `create-widget.agent.md` was created via PowerShell's `-Encoding utf8`, which prepends a UTF-8 BOM, and the script's `read_text(encoding="utf-8")` didn't strip it, so frontmatter detection silently failed (false "missing description" and false "Setext heading" flags). Fixed by switching to `utf-8-sig` throughout and reran — both false positives disappeared and `create-widget.agent.md` now correctly passes. I also planted an en-dash (`–`) checklist marker in `TODO.md` to re-exercise the non-standard-marker detector added earlier this session, but a PowerShell here-string escaping quirk (`` `u{2013} `` wasn't interpreted in this shell) meant the literal text `u{2013}` was written instead of an actual en-dash, so that specific line wasn't picked up here — the en-dash detector was already verified independently against this repository's real `TODO.md` (which does contain a genuine en-dash) earlier in this session. The temporary fixture directory was deleted after the test run.
