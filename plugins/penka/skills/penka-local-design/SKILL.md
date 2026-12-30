---
name: penka-local-design
description: "Design distinct screens from a local brief. تولید طرح محلی"
---
# Design distinct screens from a local brief

Start with the task and audience. Create pages with concrete copy, metrics only from the brief and optional local image paths. Compare Studio, Journal and Compact in the layout switcher. Refine hierarchy and actions for the requested product. Images are references, not automatic visual reconstruction.

Use the original project framework and trusted inputs. Follow [local input and output rules](scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 scripts/studio.py generate-design brief.json out-generate-design
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
