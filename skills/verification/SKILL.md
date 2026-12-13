---
name: verification
description: Verify software changes using proportionate tests and safe end-to-end observation, reporting actual evidence and gaps.
---
# Verify behavior and evidence

1. Determine scope from the user's task and actual changes, including uncommitted changes where applicable; do not assume a particular base branch. Identify the user-visible or API surface affected.
2. Run suitable focused tests, lint, type checks and builds based on repository conventions and risk. Expand to integration or regression tests when interfaces and data flows cross boundaries. Report exact commands and results.
3. When safe and feasible, exercise the real affected surface with representative input: UI, public API, CLI, or package boundary. Observe success and important failures; use disposable test data and local/test services. Avoid production writes, external side effects, costly jobs or credentials without explicit authorization.
4. Tests and runtime observation complement each other; neither substitutes automatically for the other. Do not claim an interaction was verified from a static code read.
5. Summarize observed behavior, test failures, skipped checks and reasons. Stop and ask if verification requires risky operations or inaccessible infrastructure.
