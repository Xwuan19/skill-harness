---
name: architecture-and-operations
description: Design and modify APIs, databases, storage and background processing in large existing systems without breaking contracts.
---
# Architecture and operational reliability

1. Trace existing ownership, domain boundaries, contracts and dependencies before suggesting a new abstraction or service. Favor established patterns unless there is evidence they are inadequate.
2. For APIs and integrations, evaluate compatibility, pagination, validation, errors, timeouts, retries and idempotency. Explicitly consider consumers and version skew.
3. For databases and cloud storage, examine access control, consistency, transactions, indexes, pagination, object lifecycle, retention and recovery as applicable. Consider large datasets and memory use; avoid assumptions about scale without measurements.
4. For queues and background jobs, consider duplicate delivery, ordering, partial failure, retries, dead letters and monitoring. For deployments, plan feature flags, backward compatibility and rollback where appropriate.
5. Identify concrete observability and testing needs, performance risks and tradeoffs. Do not provision, deploy, modify infrastructure or run expensive operations without user authorization.
