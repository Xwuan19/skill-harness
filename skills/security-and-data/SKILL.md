---
name: security-and-data
description: Assess security, privacy, authorization and data migration risks for changes in production-oriented applications.
---
# Protect boundaries and data

1. Identify trust boundaries, assets, actors, tenant isolation and threat-relevant data flows. Trace authentication and server-side authorization for each affected operation, not just UI visibility.
2. Check validation, injection, output handling, secrets, sensitive logs, file uploads, object storage access and signed URLs as relevant. Avoid exposing credentials or real customer data in tests and reports.
3. For schema or data changes, assess mixed-version compatibility, migrations, locks, backfills, idempotency, integrity, backup and recovery. Separate reversible deployment rollback from irreversible data transformations.
4. Consider failure and abuse cases, least privilege, auditability and safe defaults. Use isolated test data and scoped security tests. Never perform exploitation against systems without explicit authorization.
5. Explain impact and evidence, prioritized fixes and unverified assumptions. Ask before destructive migrations, production operations or external transmission of sensitive data.
