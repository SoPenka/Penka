---
name: penka-static-snapshot
description: "Create a static offline HTML snapshot. خروجی مستقل صفحه"
---
# Create a static offline HTML snapshot

Use a scrubbed rendered HTML file in html, local CSS and relative raster paths. Inspect the result with networking off. Verify labels and image counts. Scripts, form values, SVG and remote embeds are omitted. Flatten imports beforehand. This does not execute or capture a live app.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py extract-static-html brief.json out-extract-static-html
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
