---
name: implementation-and-debugging
description: Implement or debug changes in existing software with targeted tests, root-cause analysis and minimal disruption.
---
# Implement and debug

1. Read relevant implementations, callers, tests and local conventions first. Preserve unrelated changes and public behavior unless the task calls for changing it.
2. For bugs, establish expected versus actual behavior and reproduce safely when feasible. Trace evidence to the root cause; distinguish an observed cause from a hypothesis. Never log secrets or use production data without authorization.
3. For behavior changes, add or adjust a focused regression test when feasible. Prefer a failing test before the fix when practical, then make the smallest correct change and refactor without unnecessary rewrites.
4. Check error handling, input validation, authorization, concurrency, retries, idempotency, resource cleanup and backward compatibility where relevant. Do not weaken tests to make a change pass.
5. Run relevant checks and use verification skill. Report what changed, evidence, failures and remaining uncertainty. Do not claim an unrun test passed.
