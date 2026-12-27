---
name: penka-patch-generator
description: "Use for patch generator tasks in software projects."
---
# Workflow
Create baseline using scan before editing; use project_tools.py patch with baseline; review manifest and changed files; secret-scan before sharing; removals are manifest-only.
Report actual evidence and limitations. Preserve existing user changes.

Use scanner tool `patch PROJECT --baseline baseline.json --output OUTSIDE_ROOT/patch.zip`. Output includes only modified/added files and hash manifest; deleted paths require explicit manual review. Generate a reverse patch by scanning a retained, authorized pre-change snapshot against the new baseline. Never claim automatic rollback or backup.

Run `python3 scripts/project_tools.py verify-archive PATCH.zip` from the scanner skill directory before delivery; it validates member names and hashes without extraction. A successful integrity check is not a signature, malware scan or deployment approval.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
