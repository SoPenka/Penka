---
name: penka-debugging
description: "Diagnose bugs, crashes and regressions."
---
# Diagnose bugs, crashes and regressions.

Reproduce with minimal inputs; capture sanitized logs and stack traces. Trace state across boundaries, test one hypothesis at a time, add failing regression, fix root cause, rerun adjacent tests. Never claim a fix without evidence.

Use only available tools and project-authorized actions. Preserve existing user data and changes. Report evidence, limitations and unrun tests.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

## Reproduce and verify
Record the exact route, actor, inputs, expected result and observed result. Trace the boundary where behavior diverges using available logs or tools, while masking personal data. Make the smallest root-cause fix and run a focused regression plus adjacent paths. When reproduction is blocked, report the attempted checks and distinguish hypotheses from confirmed causes.
