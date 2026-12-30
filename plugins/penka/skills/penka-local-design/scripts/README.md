# Penka Local Design · طراحی محلی پنکا

با یک فایل مشخصات پروژه، نمونهٔ چندصفحه‌ای بساز. برای تغییر چیدمان از منوی بالای صفحه استفاده کن. دستورها فایل‌ها را به سرویس بیرونی نمی‌فرستند. برای بازسازی خودکار طرح از تصویر یا اجرای برنامهٔ واقعی، نمونهٔ خروجی را به‌عنوان نقطهٔ شروع در نظر بگیر.

Use Python 3.10+ without pip, an API key, account or server. From this folder, use a fresh destination outside the installed plugin. Copy the example files into your project before editing. The input directory is the file boundary.

```sh
python3 studio.py site-loop example.json preview
python3 studio.py code-to-design example.json board
python3 studio.py taste-design example.json review
```

Open preview/index.html directly. Every preview has Studio, Journal and Compact layouts. Use the same command with a new output directory to rebuild. This is a deterministic toolkit. Have the host agent interpret natural language and prepare the model. The commands themselves never contact an AI service.

## Inputs

Use [example.json](example.json) and [example.html](example.html) as working fixtures. Set title, brief, audience, tone, language and direction. In pages, use a unique lowercase slug per route, title, body, optional cards (label to value) and optional image (local raster path). Use index for the landing page. Colors are six-digit hex. Gap and radius use integer px. Scripts enforce a 4.5:1 minimum between ink or accent and paper. Check the final interface independently.

| Action | Output or extra input |
|---|---|
| enhance-prompt | PROMPT.md from a brief and page tasks |
| site-md | SITE.md with page map |
| design-md | DESIGN.md and tokens.css |
| extract-design-md | sources array → observed.json and proposed roles, literal values only |
| manage-design-system | One shared token stylesheet linked to generated pages |
| generate-design | Three selectable compositions for each page |
| taste-design | Variants plus REVIEW.md with contrast and hierarchy checks |
| site-loop | Linked HTML pages and routes.json, no automatic deployment |
| extract-static-html | html path → static filtered HTML with local CSS and raster images |
| code-to-design | html + sources → board, snapshot, structure, observed values and contract |
| local-bundle | assets array → handoff.zip of explicitly selected files and integrity hashes |
| react-components | App.tsx using the page model |
| react-native | Native.tsx with native controls |
| shadcn-ui | WithUI.tsx using an existing Button alias |
| react-vite-dashboard | App.tsx, main.tsx and vite-entry.html for an existing React Vite host |
| walkthrough | frames array of equal-size JPEG paths → silent tour.avi and optional Tour.tsx |

Framework actions also produce standalone HTML. TSX files are integration starters requiring the matching local framework to run. The native and web starters map titles, copy and metrics. They do not reconstruct arbitrary app behavior. For a tour, set frames to paths such as ["home.jpg","details.jpg"]. The AVI uses two-second stills, no external encoder. Use a local player supporting MJPEG.

## Boundaries

Work with approved, scrubbed local files. The archive and video can retain original metadata. Inspect before sharing. Snapshot input must be trusted static markup, not an untrusted site or app shell. CSS imports, remote media, embedded scripts, SVG and live interactions are outside snapshot support. No assets are sent to Stitch. All modules were independently implemented for Penka. The feature categories were inspired by [Google Labs Stitch Skills](https://github.com/google-labs-code/stitch-skills). No upstream runtime, plugin or credentials are bundled.
