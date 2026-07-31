---
name: structure-aware-coding
description: Analyze and maintain codebase structure before and during implementation. Use whenever planning or implementing features, fixes, UI flows, services, APIs, or other code changes—especially before large batches of coding, when adding several related files, when a directory is becoming crowded, or when even a small change may reveal a better module boundary. Plan substantial changes before editing and continuously reassess file placement, folders, cohesion, and dependencies as code is added.
---

# Structure-Aware Coding

Keep structure decisions inside normal implementation instead of postponing them to a cleanup pass. Preserve established project conventions when they remain coherent; improve the touched area when new work exposes a clear structural problem.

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

For a small change, perform the same check silently at smaller depth. Do not invent a larger redesign when the existing placement remains clear.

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
- When a larger reorganization would materially expand scope or risk, explain it and ask before proceeding.
