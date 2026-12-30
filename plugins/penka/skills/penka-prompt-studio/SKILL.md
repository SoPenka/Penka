---
name: penka-prompt-studio
description: "Expand a short UI request into a design brief. بهبود پرامپت طراحی"
---
# Expand a short UI request into a design brief

Keep the original intent verbatim in brief. Add audience, direction, headings and constraints. Review PROMPT.md for unsupported assumptions. Replace unresolved copy, scope and edge cases before generation. Output prompt only if the user requests it.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py enhance-prompt brief.json out-enhance-prompt
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
