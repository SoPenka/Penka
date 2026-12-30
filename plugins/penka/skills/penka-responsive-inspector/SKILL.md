---
name: penka-responsive-inspector
description: "Build and verify responsive layouts, grid alignment, spacing, clipping and RTL reflow. ریسپانسیو، تراز بندی، فاصله و هم‌پوشانی در موبایل و دسکتاپ"
---
# Responsive layout and alignment

Start by reproducing the failing route and state. Record viewport, direction, text scale, theme and the intended shared edges. Do not straighten intentional asymmetric compositions. Keep the product's typography and spacing scale.

1. Inspect at 320, 360, 390, 768, 1024 and 1440 CSS pixels. Add landscape, the smallest supported window, and one pixel either side of each affected breakpoint. Resize the actual container too, including a collapsed sidebar and split view. At 200% zoom check navigation and form access. Include 320 CSS pixel reflow and enlarged text. Resizing alone does not test browser zoom.
2. Use real font loading, long translations, Persian and Arabic joined letters, mixed identifiers, empty/loading/error states and large values. Isolate IDs with bdi. Check logical start/end padding, focus order and content mirroring. Test both directions where supported. Compare label baselines visually. A bounding box center is not a typographic baseline.
3. Share container tracks for headings, rows and nested actions. Prefer logical padding, min-inline-size:0, minmax(0,1fr), wrapping action groups, gap and intrinsic sizing. Align labels to baseline, icon buttons to center and numeric columns to their logical end. Allow multi-line labels and equalize card footers using flex auto margins. Avoid fixed content heights and page-level overflow hiding. Preserve scroll on intentional wide grids in a labeled keyboard-accessible region.
4. Inspect drawers, sticky bars, dialogs, focus indicators, notches, virtual keyboard and touch spacing. Keep primary actions visible or reachable by scrolling. Test tab navigation, dismissal, rotation and return focus. Verify device-only behavior on hardware or mark it untested.

## Measure only elements that should match

Run the [visual QA capture](../penka-visual-qa/SKILL.md) on authorized test pages. Supply geometry globally or on individual pages. Use a selector scoped to one group per rule. Example config for a toolbar whose controls stack below 640px:

```json
{
  "strictLayout": true,
  "pages": [{"name":"editor","url":"http://127.0.0.1:8080/editor","ready":".actions button"}],
  "viewports":[{"width":360,"height":800},{"width":639,"height":800},{"width":640,"height":800},{"width":1440,"height":900}],
  "geometry":[
    {"selector":".actions button","axis":"start","maxWidth":639},
    {"selector":".actions button","axis":"centerY","minWidth":640},
    {"selector":".actions button","axis":"gapX","minWidth":640,"minCount":3},
    {"selector":".actions button","axis":"clip"}
  ]
}
```

Choose start/end (first parent direction), left/right/top/bottom, centerX/centerY, width/height, gapX/gapY or clip. Default tolerance is 2 CSS pixels. Gaps need at least three items in a single row or column and detect unequal or negative space. Clip checks hidden or clipped scroll excess. Exclude intentional truncation. Missing visible matches fail active rules. Inspect report.json, geometry, geometryChecks, screenshots and interaction states. Report measured deviations before and after with route and width. If browser tooling is unavailable, inspect CSS and provide exact unrun steps. Never claim rendered alignment from source alone.

Run `node ../penka-visual-qa/scripts/geometry-test.cjs` here with Playwright and Chromium for the local fixture suite.
