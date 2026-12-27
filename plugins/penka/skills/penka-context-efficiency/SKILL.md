---
name: penka-context-efficiency
description: "Load only relevant skill and files"
---
Keep a checkpoint of scope, files, decisions, tests and blockers. Read manifests and targeted paths first; expand for dependency impact. Invalidate cached conclusions after source changes. Never omit necessary security or regression checks to save tokens.
# Scoped routing
Start with penka-engineering. Choose one primary workflow and at most two specialists initially; expand only for a concrete uncovered risk. Explicit user scope overrides defaults. Never load all skills. For UI select design-critique for audit, frontend-design for new design, Persian RTL when applicable, visual-regression for comparison. For bugs select debugging and regression-prevention; for auth/security select security and authentication-engineering. For release use release-gates. Role skills are perspectives, not independent agents. Tool skills are conditional on availability. Resolve overlaps by using the most specific workflow, not repeating generic checks. Record selected skills and why; do not claim token savings without measurement.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
