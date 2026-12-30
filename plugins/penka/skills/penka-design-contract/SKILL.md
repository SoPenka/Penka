---
name: penka-design-contract
description: "Write a portable DESIGN.md theme contract. سند طراحی"
---
# Write a portable DESIGN.md theme contract

Translate brand constraints into named tokens. Include states, typography, direction and responsive layout in DESIGN.md. Link to source evidence for exceptions. Confirm contrast using final composited colors, especially for translucent surfaces.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py design-md brief.json out-design-md
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
