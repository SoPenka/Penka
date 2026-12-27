---
name: penka-tool-eslint
description: "JavaScript lint using eslint when available."
---
Check project configuration and installed tool version first. Use existing project scripts when available. Example command: `npx --no-install eslint .`. Replace placeholders with verified values. Do not install packages, transmit source or scan production without appropriate authorization. Capture exit code and sanitized findings; distinguish tool unavailable from passing. For failures identify actionable file paths and rerun targeted checks after fixes.
