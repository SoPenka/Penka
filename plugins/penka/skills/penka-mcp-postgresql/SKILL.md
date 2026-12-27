---
name: penka-mcp-postgresql
description: Use for postgresql tasks in software projects.
---
# PostgreSQL
Use read-only transaction and bounded queries; inspect schema and plans; require approval for writes or migrations.
Record actual evidence and limitations. Discover available tools before execution; do not claim unavailable checks passed.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

## Practical checks
Identify the intended database, schema and environment before connecting. Inspect tables and constraints with read-only queries when possible. Use parameterized statements and minimize returned records. Treat production mutations, migrations and destructive queries according to user authorization. Validate migrations on a disposable copy and plan rollback.
