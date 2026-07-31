---
name: structure-aware-coding
description: Analyze and maintain file and module structure during code implementation planning and active coding. Use when planning how confirmed requirements map to modules, folders, files, responsibilities, and dependency boundaries; before substantial multi-file coding; when adding related files for a feature or service; or when a small implementation may affect structural placement. Do not use for pure business or product requirement analysis, code review, auditing existing diffs, Git-only operations, text-only or config-only edits, or isolated fixes with no structural decision.
---

# Structure-Aware Coding

Keep structure decisions inside normal implementation instead of postponing them to a cleanup pass. Preserve established project conventions when they remain coherent; improve the touched area when new work exposes a clear structural problem.

## Scope

Use this skill for code implementation planning and active coding. A planning-only task is in scope when it asks how confirmed requirements should map to code structure, even if implementation happens later.

- Route defect, regression, security, and test-gap inspection to a code-review skill.
- Handle commit, push, branch, and other Git-only work without this skill.
- Activate for implementation plans that decide modules, directories, files, responsibilities, interfaces, or dependency direction.
- Do not activate for pure business requirements, product design, task scheduling, effort estimation, or specifications that do not require code-structure decisions.
- Do not activate for wording, prompt, documentation, or configuration edits unless they add or reorganize executable code modules.

## Workflow

### 1. Inspect before editing

Inspect the smallest relevant part of the repository:

- Identify the current feature, route, package, or layer boundary.
- Examine nearby file and folder naming, imports, tests, and public entry points.
- Distinguish framework-required structure from accidental local sprawl.
- Reuse a clear existing convention before introducing a new one.

Do not scan or redesign the entire repository when the change is local.

### 2. Select the structural depth

For substantial work, decide the structure before writing business code. Briefly state in the conversation:

- The target module or feature boundary.
- The files and folders to add or change.
- Each file's responsibility.
- Important dependency directions or public entry points.

Keep this decision concise. Do not create blueprint, progress, architecture, or planning files unless the user requests them.

For a small implementation that adds or relocates code, perform the same check at smaller depth. Do not invent a larger redesign when the existing placement remains clear.

### 3. Choose placement by cohesion

Create or reuse a subfolder when one or more of these signals are present:

- Several files implement one business capability or UI flow.
- A concept has distinct components, state, services, models, tests, or adapters.
- The current directory mixes unrelated business areas.
- Adding the change flat would make ownership or navigation unclear.
- The feature is likely to gain siblings and already has a stable name.

Keep the code flat when:

- The change is a single small file with no independent boundary.
- The surrounding project intentionally uses a clear flat convention.
- A new folder would only wrap one trivial file without improving ownership.

Prefer feature or domain cohesion over generic dumping grounds. Keep feature-specific components, hooks, services, types, tests, and helpers close to their feature. Move code into `shared`, `common`, `utils`, or global `types` only when it is genuinely used across boundaries and has a stable shared responsibility.

Avoid both extremes: do not leave a directory crowded with unrelated files, and do not create deep trees of one-file folders.

### 4. Reassess while coding

Whenever a new file or responsibility appears, quickly reassess:

- Does this still belong to the selected module?
- Is the directory now mixing unrelated responsibilities?
- Has a reusable boundary emerged?
- Are imports beginning to cross in both directions or form a cycle?
- Would a nearby developer know where the next related file belongs?

If the answer exposes a clear issue, adjust the touched structure now and update imports and tests in the same change. Do not defer an obvious local correction to a future refactor.

### 5. Verify the result

Before completion:

- Review the final tree for the touched scope.
- Confirm names and placement match project conventions.
- Check imports, exports, routes, dependency injection, build registration, and tests affected by moved or added files.
- Run the relevant validation.
- Report only meaningful structural decisions and any remaining risk.

## Guardrails

- Keep structural changes proportional to the requested work.
- Preserve user changes and avoid reorganizing unrelated modules.
- Do not force Clean Architecture, DDD, monorepos, or a standard folder template without evidence that they fit.
- Do not move files merely to make the tree look symmetrical.
- Do not mix speculative refactoring with the requested feature.
- Do not replace code review; structural fit is not evidence of behavioral correctness.
- When a larger reorganization would materially expand scope or risk, explain it and ask before proceeding.
