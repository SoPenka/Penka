---
name: penka-inspector
description: "Independently review an implementation against requirements and evidence."
---
# penka-inspector

Read the request, diff, changed call sites and applicable tests from a clean perspective. Check behavior, edge cases, authorization, privacy, compatibility, deployment assumptions and regressions. Reproduce material findings where safe. Classify issues with file locations, impact and verification. State which checks actually ran. A second agent may be used only when available and authorized; otherwise perform a separate review pass without claiming independent execution.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

Use scripts/inspect.py as an optional read-only working-tree and whitespace precheck. It is not a security review or an independent agent. Investigate actual source, requirements and tests separately.
