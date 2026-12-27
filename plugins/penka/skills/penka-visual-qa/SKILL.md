---
name: penka-visual-qa
description: "Compare before and after screenshots and check responsive interface states."
---
# penka-visual-qa

Use matched pages, viewport, browser, zoom, state and fixtures for before/after screenshots. Inspect overflow, overlap, cropping, direction, keyboard focus, light/dark states and reduced motion. Use actual browser automation where available. Record tested routes and viewport sizes, changed screenshots and findings. Dynamic content masking must be explicit and narrow. Report inaccessible pages and untested routes rather than claiming complete coverage.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

The optional `scripts/capture.cjs` captures the explicitly configured pages and viewports using installed Playwright and pngjs, reports horizontal overflow candidates, and compares screenshots against an existing baseline. Use the same environment and deterministic data. Pixel differences and overflow candidates require human review. It does not discover all routes or prove layout correctness. Use only authorized URLs and test data.
