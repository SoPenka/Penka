---
name: penka-vite-dashboard
description: "Generate a local React Vite dashboard scaffold. داشبورد وایت"
---
# Generate a local React Vite dashboard scaffold

Use pages for views and cards for validated metric values with units. Integrate main.tsx, App.tsx and vite-entry.html into a compatible local Vite project. Preserve the existing build configuration. Test small widths and long labels, and treat generated values as snapshots.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py react-vite-dashboard brief.json out-react-vite-dashboard
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
