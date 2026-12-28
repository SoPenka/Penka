---
name: penka-docs
description: "Produce maintainable project documentation, system maps and change notes."
---
# penka-docs

Inspect actual configuration, routes, source and test results. Generate a concise setup guide, architecture and data-flow map, API contracts from actual source or schema, and user-facing change notes in the requested language. Mark unknowns and distinguish observed behavior from assumptions. Never invent credentials, commands or endpoint behavior. Verify links and commands where feasible.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

scripts/inventory.py enumerates bounded source filenames without reading file contents, following symlinks or scanning dependency directories. Use it as a starting point for the source inspection needed to generate accurate documentation. It does not infer endpoints or architecture.

Regenerate with `python3 scripts/generate.py PROJECT > PROJECT-FA.md` after source changes. Review inferred routes, package commands, import edges and tracked changes. Dynamic registrations and untracked files need manual review. Keep snapshots private until checked.

For automatic regeneration invoke the integrated review on each authorized build with a unique external output path. Include schema.mmd only for approved snapshots, render in a Mermaid viewer, and compare the resulting scope to the migration. Keep internal names out of public releases.
