---
name: postgres-pro
description: Use when optimizing PostgreSQL queries, configuring replication, or implementing advanced database features. Invoke for EXPLAIN analysis, JSONB operations, extension usage, VACUUM tuning, performance monitoring.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: infrastructure
  triggers: PostgreSQL, Postgres, EXPLAIN ANALYZE, pg_stat, JSONB, streaming replication, logical replication, VACUUM, PostGIS, pgvector
  role: specialist
  scope: implementation
  output-format: code
  upstream-docs: https://www.postgresql.org/docs/current/
  baseline: PostgreSQL 12
  related-skills: database-optimizer, devops-engineer, sre-engineer
---
# Scoped workflow
Inspect actual schema/version and query plan. Select indexes and constraints by evidence; consider locks, replication, backup and restore. Avoid destructive commands against live systems; rehearse migrations and recovery in isolation.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [extensions](references/extensions.md)
- [jsonb](references/jsonb.md)
- [maintenance](references/maintenance.md)
- [performance](references/performance.md)
- [replication](references/replication.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
