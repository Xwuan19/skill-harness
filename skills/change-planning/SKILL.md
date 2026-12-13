---
name: change-planning
description: Plan substantial changes across modules, APIs, data and deployment in an established codebase.
---
# Plan changes against real constraints

Use after inspecting the relevant code; avoid elaborate plans for trivial edits.

1. Define desired behavior, acceptance criteria and non-goals. Confirm ambiguity that would change the design or risk data.
2. Map affected components and contracts, callers, authorization, persistent data, async work, external integrations and existing tests. Separate observed facts from assumptions.
3. Compare practical approaches against existing architecture and operations. Choose the smallest coherent change; explain meaningful tradeoffs.
4. Sequence implementation, migration and deployment, including backward compatibility, feature flags, mixed versions, observability and rollback when relevant. Never assume rollback can undo data loss.
5. Define test and runtime verification evidence for success, failure, concurrency and edge cases proportional to the risk. Call out access, credentials or environments that are unavailable. Obtain approval before destructive, externally visible or production actions.
