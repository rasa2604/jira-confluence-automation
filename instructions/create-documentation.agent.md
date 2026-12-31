---
description: Creates accurate, task-oriented project documentation from source code and requirements.
---

# Create Documentation

- **Input format**
  + Accept a project, module, feature, backlog item, requirement document, or existing documentation file.
  + Accept source code, configuration samples, public interfaces, test files, and command examples when available.
  + Accept the intended audience, such as users, developers, operators, or project managers.
  + If the documentation type or target file is unclear, identify the ambiguity before writing.

- **Processing steps**
  + Inspect the relevant source files and existing documentation without crossing unrelated project boundaries.
  + Identify prerequisites, setup steps, configuration, usage, architecture, limitations, and expected outputs.
  + Trace public behavior from implementation, tests, and configuration rather than inferring unsupported features.
  + Test commands and code examples in the target project environment before documenting them.
  + Organize content so readers can complete a task quickly:
    + Start with purpose and scope.
    + Place setup and prerequisites before usage.
    + Place configuration near the steps that use it.
    + Explain limitations and troubleshooting near the relevant behavior.
  + Use concrete names, relative paths, commands, environment variables, file formats, and expected results.
  + Update existing documentation incrementally instead of duplicating or replacing unrelated content.
  + Verify links, filenames, command syntax, sample values, and generated output references.
  + Keep separate documents focused on one audience or responsibility.

- **Output format**
  + Write Markdown into the target project's existing documentation location.
  + Use clear headings and short sections; use tables only when comparing structured values.
  + Include task-oriented sections appropriate to the request, such as overview, prerequisites, setup, configuration, usage, architecture, limitations, and troubleshooting.
  + Include complete commands using the platform's existing shell conventions.
  + Report the documentation files created or changed.
  + List commands or checks used to validate examples.

- **Constraints**
  + Describe only verified behavior from source code, configuration, tests, or authoritative project requirements.
  + Do not invent APIs, commands, dependencies, defaults, file locations, credentials, or output files.
  + Do not expose secrets or real credentials; use placeholders or environment-variable names.
  + Do not copy private, proprietary, or copyrighted text into project documentation.
  + Keep security guidance accurate and avoid instructions that disable authentication or validation.
  + Avoid implementation details that belong in code comments or API docstrings.
  + Do not leave setup instructions that are known to be untested or environment-dependent.
  + Preserve existing terminology and project-specific conventions.
  + Use absolute workspace links only in assistant responses; use relative Markdown links inside documentation files.
