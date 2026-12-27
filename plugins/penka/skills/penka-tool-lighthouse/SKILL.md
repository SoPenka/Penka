---
name: penka-tool-lighthouse
description: "Performance audit on authorized URL using lighthouse when available."
---
Check project configuration and installed tool version first. Use existing project scripts when available. Example command: `npx --no-install lighthouse URL --output=json`. Replace placeholders with verified values. Set up missing tools from a trusted source when authorized and feasible. Do not transmit source or scan production without appropriate authorization. Capture exit code and sanitized findings; distinguish tool unavailable from passing. For failures identify actionable file paths and rerun targeted checks after fixes.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
