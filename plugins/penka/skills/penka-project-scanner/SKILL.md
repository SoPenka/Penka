---
name: penka-project-scanner
description: "Use for project scanner tasks in software projects."
---
# Workflow
Inventory paths and SHA-256 using project_tools.py scan; inspect manifests, entrypoints and tests; report exclusions and unknowns.
Report actual evidence and limitations. Preserve existing user changes.

Use `python3 scripts/project_tools.py scan PROJECT --output OUTSIDE_ROOT/baseline.json`. Excludes common secret paths, symlinks, dependencies and build outputs; unknown secrets can still exist in normal files. Do not share without independent secret review. Oversize or unreadable files fail the scan. Verify baseline authenticity separately.

Hashes stream in 1 MiB chunks; unreadable directories fail instead of silently omitting data. On POSIX directory descriptors constrain path traversal; Windows fallback is not adversarial-race-proof. Use a stable source tree and verify packed files with verify-archive.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
