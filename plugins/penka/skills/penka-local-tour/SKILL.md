---
name: penka-local-tour
description: "Record a silent walkthrough from ordered JPEG screens. ویدیوی معرفی سایت"
---
# Record a silent walkthrough from ordered JPEG screens

Supply frames as 1–30 same-size local JPEG paths, under 32 MB combined. Remove private fields and metadata first. Check tour.avi at two seconds per slide. For an existing Remotion project use Tour.tsx and the step files in public, with durationInFrames equal to 2 × fps × count. No music, network or remote renderer.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py walkthrough brief.json out-walkthrough
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
