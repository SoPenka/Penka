---
name: penka-wordpress-engineering
description: "Use hooks and REST APIs with capability and object checks, nonces, prepared queries and escaping"
---
# Workflow
Use hooks and REST APIs with capability and object checks, nonces, prepared queries and escaping; preserve plugin data; test supported PHP and WP versions.
Use the existing project stack and authorized tools. Report evidence, unrun checks and remaining risks. Do not claim successful execution without results.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

## WordPress verification
Inspect hooks, plugin bootstrap and supported WordPress/PHP versions. On every mutation verify capability and object ownership, use nonces where appropriate, validate input, escape output and use prepared queries. Exercise anonymous, lower-privilege and owner cases on staging. Preserve data across activation and updates and document rollback.
