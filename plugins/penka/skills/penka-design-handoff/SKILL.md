---
name: penka-design-handoff
description: "Package an offline design handoff with integrity inventory. بسته تحویل طراحی"
---
# Package an offline design handoff with integrity inventory

List only approved local files under assets. Remove personal data and review image metadata, executable markup and licenses. Check inventory.json inside handoff.zip against each file. No uploads, implicit recursive copies or access tokens.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py local-bundle brief.json out-local-bundle
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
