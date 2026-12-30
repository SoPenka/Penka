---
name: penka-page-loop
description: "Build linked local pages with consistent navigation. ساخت سایت چندصفحه‌ای"
---
# Build linked local pages with consistent navigation

Start from SITE.md. Assign unique slugs and build each approved route. Compare routes.json with generated files, follow every link and check keyboard traversal. Revise only failing pages in the brief, regenerate in a fresh directory, and inspect diffs before merging.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py site-loop brief.json out-site-loop
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
