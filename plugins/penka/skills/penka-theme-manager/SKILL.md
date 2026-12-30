---
name: penka-theme-manager
description: "Apply synchronized semantic themes across local pages. مدیریت تم سایت"
---
# Apply synchronized semantic themes across local pages

Set paper, ink and accent as six-digit hex. Give gap and radius in whole CSS pixels. Update tokens.css once and inspect all generated pages. Recheck focus, selected and disabled states after changes. Use scoped equivalents for an existing app and compare before migration.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py manage-design-system brief.json out-manage-design-system
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
