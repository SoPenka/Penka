---
name: penka-ui-adapter
description: "Map an offline prototype to existing shadcn buttons. تبدیل به شادسی‌ان"
---
# Map an offline prototype to existing shadcn buttons

Compare WithUI.tsx against App.tsx. Resolve the local Button import to the actual alias. Retain accessible labels and pressed state. Map other controls to installed project primitives and verify focus. If missing, use the semantic HTML preview. Never install a registry implicitly.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py shadcn-ui brief.json out-shadcn-ui
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
