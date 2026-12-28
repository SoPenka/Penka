---
name: penka-load-stress-testing
description: "Measure capacity"
---
# Measure capacity
Use synthetic traffic in authorized staging; ramp gradually; report latency percentiles, errors and saturation.
Inspect the actual project and preserve existing behavior. Report evidence, assumptions, changed files and blocked checks. Do not fabricate test results.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

For an approved loopback test fixture, python scripts/local.py PORT --path /health makes 40 bounded GETs at concurrency four. No redirects. Reports latency and failures. Collect CPU and memory separately with the local process monitor. This is a smoke test only.
