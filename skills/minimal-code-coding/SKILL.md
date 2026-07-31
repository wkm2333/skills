---
name: minimal-code-coding
description: Prevent unnecessary code, speculative abstractions, and overengineering during code implementation planning and active coding. Use when translating confirmed requirements into an implementation plan, adding or changing application code, or completing an implementation that should be checked for unused paths, duplicate logic, needless wrappers, premature extensibility, excessive fallbacks, or comments that merely restate the code. Do not use for standalone code review, broad refactoring, pure business analysis, documentation-only work, or requests that explicitly require exploratory prototypes or extensible framework design.
---

# Minimal Code Coding

Implement the confirmed requirement with the smallest clear, complete change. Minimize unnecessary code, not necessary behavior, validation, tests, readability, or established project conventions.

## Workflow

### 1. Establish the required behavior

Before designing or editing:

- Identify the user-confirmed behavior and acceptance evidence.
- Separate current requirements from guesses about future needs.
- Inspect the smallest relevant code path and reuse its established patterns.
- Resolve ambiguity when choosing an assumption would change product behavior.

Do not turn personal engineering preferences into requirements.

### 2. Apply a necessity test

For every proposed file, dependency, interface, abstraction, option, fallback, or compatibility path, ask:

1. Which confirmed requirement or existing constraint needs it?
2. Is there a simpler implementation using the current architecture?
3. Is it used now, or only imagined for later?

Keep it when the need is concrete. Otherwise, omit it.

### 3. Write only useful code

- Prefer direct, readable code over speculative generalization.
- Reuse one coherent existing pattern instead of introducing a parallel architecture.
- Keep one-off simple logic local when extraction would not improve clarity or reuse.
- Add an abstraction only when it removes real duplication, expresses a stable boundary, or is required by the framework.
- Add configuration only when the value must actually vary.
- Handle errors demonstrated by the real boundary or required contract; do not build large fallback systems for hypothetical failures.
- Write comments only for intent, constraints, or non-obvious tradeoffs. Do not narrate syntax or restate names.
- Avoid placeholder implementations, unused extension points, dead branches, pass-through wrappers, redundant types, and aliases with no semantic value.
- Do not add unrelated cleanup under the label of simplification.

Necessary security checks, authorization, input validation, transaction safety, observability, and required compatibility are not waste. Keep them proportional to verified risks and existing contracts.

### 4. Keep tests proportional

- Test changed behavior and meaningful edge cases.
- Prefer extending nearby tests over creating a parallel test framework.
- Do not duplicate the same assertion across layers without a distinct risk.
- Do not add production hooks solely to make a test convenient when an existing seam is sufficient.

### 5. Perform a final waste check

Before completion, inspect the actual diff and remove only items proven unnecessary:

- Unused imports, variables, functions, files, dependencies, flags, and branches.
- Duplicate logic introduced by the change.
- Wrappers or abstractions with only one trivial use and no stable boundary.
- Comments that repeat the implementation.
- Defensive paths unsupported by a real input, contract, failure mode, or requirement.

Confirm that removals do not break registrations, imports, public APIs, framework conventions, tests, or user-confirmed behavior. Run the relevant validation and state any real-business verification that remains unavailable.

## Interaction with Other Skills

- Use `structure-aware-coding` alongside this skill when implementation planning or coding requires module, directory, file-placement, or dependency-boundary decisions.
- Use a code-review skill for a standalone review of existing changes.
- Use a refactoring skill when the user explicitly requests broader cleanup beyond the active implementation.

Do not create process documents, plans, branches, worktrees, commits, or extra reports unless the user requests them.
