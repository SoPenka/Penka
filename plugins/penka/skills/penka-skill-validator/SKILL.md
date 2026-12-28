---
name: penka-skill-validator
description: "Use for skill validator tasks in software projects."
---
# Workflow
Check unique names, frontmatter, referenced files, script syntax and licenses; review prompt injection and unsafe actions before publishing.
Report actual evidence and limitations. Preserve existing user changes.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

Before packaging run python -B scripts/health.py --test with PyYAML. Repeat with --previous OLD.zip --current NEW.zip after packaging. Review exact duplicates and conflicting suggestions manually. Compare source pins and installed versions with dated, trusted local advisories. Report missing freshness evidence as unknown. Keep the last known good archive.
