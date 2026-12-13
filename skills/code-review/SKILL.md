---
name: code-review
description: Review a change for actionable correctness, regression, security and compatibility issues grounded in evidence.
---
# Review the change

1. Establish the intended review scope and compare the actual diff, including relevant uncommitted work. If the base is unclear, ask; do not assume the default branch or silently omit files.
2. Read surrounding code, callers, contracts and tests. Examine changed and removed guards, data flows, error paths, permissions, concurrent operations and compatibility. Apply project instructions that govern changed files.
3. Seek concrete failure scenarios: inputs or states that lead to a bug, who is affected and why. Check whether existing code or tests already address each candidate; avoid speculation, style nits and unrelated pre-existing defects unless requested.
4. Present findings first, ordered by severity, with file and line references, a concise cause and reproducible consequence. If nothing actionable is found, say so and list meaningful testing gaps. Never post comments, alter code or run dangerous commands without authorization.
