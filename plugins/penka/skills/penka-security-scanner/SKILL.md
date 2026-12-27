---
name: penka-security-scanner
description: "Use for security scanner tasks in software projects."
---
# Workflow
Use existing Semgrep, Gitleaks and dependency audits when available; verify findings manually; never claim exhaustive security or upload secrets.
Report actual evidence and limitations. Preserve existing user changes.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

## Practical checks
Inspect tool version, configuration, target scope and data-transmission behavior before a scan. Prefer local scans with reviewed rules. Correlate findings to source and dependency versions, check false positives and redact sensitive matches. Retest after fixes and distinguish scanner failure or absence from a clean result.
