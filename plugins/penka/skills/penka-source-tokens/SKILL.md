---
name: penka-source-tokens
description: "Inventory design tokens from frontend source. استخراج توکن طراحی"
---
# Inventory design tokens from frontend source

Supply sources, a small allowlist of CSS, HTML, Vue, Svelte, JSX or TypeScript paths. Check observed.json frequency against theme boundaries. Resolve dynamic variables separately. Keep observations distinct from recommendations in DESIGN.md. Never assume a frequent color is the primary action.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py extract-design-md brief.json out-extract-design-md
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
