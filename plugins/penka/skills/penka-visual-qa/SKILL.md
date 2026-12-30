---
name: penka-visual-qa
description: "Compare before and after screenshots and check responsive interface states."
---
# penka-visual-qa

Use matched pages, viewport, browser, zoom, state and fixtures for before/after screenshots. Inspect overflow, overlap, cropping, direction, keyboard focus, light/dark states and reduced motion. Use actual browser automation where available. Record tested routes and viewport sizes, changed screenshots and findings. Dynamic content masking must be explicit and narrow. Report inaccessible pages and untested routes rather than claiming complete coverage.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

The optional `scripts/capture.cjs` captures the explicitly configured pages and viewports using installed Playwright and pngjs, reports horizontal overflow candidates, and compares screenshots against an existing baseline. Use the same environment and deterministic data. Pixel differences and overflow candidates require human review. It does not discover all routes or prove layout correctness. Use only authorized URLs and test data.

The optional PENKA_BROWSER_EXECUTABLE environment variable selects a compatible installed Chromium binary. Overlap candidates are geometric signals limited to rendered controls across the document, capped at 300 elements. They can include intentional overlays and require manual review.

Use distinct fresh directories. Run node scripts/capture.cjs config.json BEFORE and repeat with config.json AFTER BEFORE after edits. Include all approved pages explicitly. Example baseline config
```json
{"pages":[{"name":"home","url":"http://127.0.0.1:8080/"}],"viewports":[{"width":390,"height":844},{"width":1440,"height":900}],"strictLayout":true}
```
For comparisons add maxChangedRatio between 0 and 1. Review diff PNG highlights and report.json. Strict mode blocks overflow or candidate overlaps. Confirm intentional changes manually.

Set locale, theme (dark or light), click (an ordered array of reviewed, non-mutating selectors) and ready (a visible selector) per page. Use unique names for states. Review same-origin link candidates in the private report and add authorized routes explicitly. No automatic navigation to unknown paths.

For measurable edge, center, size, gap and clipping assertions see [geometry rules](../penka-responsive-inspector/SKILL.md). Review geometryChecks per viewport. Zero active rules means alignment was not tested.
