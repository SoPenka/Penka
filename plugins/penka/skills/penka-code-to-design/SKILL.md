---
name: penka-code-to-design
description: "Convert rendered markup to a local design board. تبدیل کد به طرح"
---
# Convert rendered markup to a local design board

Supply html and sources. Reconcile snapshot.html, board.html and structure.json with observed.json. Match rendered states to source components. Replace the proposed semantic colors only after checking actual contrast. The board is an editable HTML file, not a cloud canvas.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py code-to-design brief.json out-code-to-design
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
