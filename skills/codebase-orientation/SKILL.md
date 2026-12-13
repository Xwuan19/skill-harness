---
name: codebase-orientation
description: Map an existing codebase, its instructions, architecture, ownership and constraints before making substantial coding changes.
---
# Understand before changing

Use for unfamiliar projects, large changes and investigations. Follow the user's task and existing project instructions; do not infer facts from folder names alone.

1. Establish project root, relevant workspace, task scope and current working-tree changes without modifying them. Respect user changes.
2. Read applicable project instructions and manifests. Identify languages, commands, dependency manager, entry points and relevant tests. Avoid reading secrets or dumping environment variables.
3. Trace the actual request or data flow across boundaries: UI, API, authorization, services, persistence, queues, storage and external systems as applicable. Locate callers, schemas and existing conventions.
4. Identify invariants, ownership/tenant boundaries, compatibility requirements, generated files and deployment constraints. Search selectively rather than loading the entire codebase.
5. State evidence, uncertainty, and relevant files; ask when an ambiguity affects safety or scope. Use the change-planning skill for multi-component or high-risk work.
