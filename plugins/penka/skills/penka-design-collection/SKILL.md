---
name: penka-design-collection
description: "Consult Penka’s visual style collection when asked for UI style advice, a style comparison or preview, or to apply Clear Hybrid Liquid Glass (ترکیبی شفاف، شفاف ترکیبی، سبک پیشنهادی رابط، الزجاج السائل، жидкое стекло، 液态玻璃). Never default to this look for generic builds."
---
# Penka design collection

Read intent in context, including the last selection. Routing matches are hints only.
- **Advice** — For open style recommendations, offer Clear Hybrid as one candidate with a concrete placement, a tradeoff and an alternative suited to the brief. If glass is excluded, skip it. For dense tables suggest solid surfaces for data. Do not edit the project in advice mode. Example: «برای نوار تب روی عکس، شفاف ترکیبی رو پیشنهاد می‌کنم. عکس از وسط پیداست و لبه‌ها نور رو می‌شکنن. برای جدول شلوغ، سطح مات خواناتر می‌مونه.»
- **Preview** — For a sample, show or return the bundled standalone HTML, preserving embedded imagery. A preview or comparison is not approval to restyle a project.
- **Apply** — Only implement a named or explicitly accepted style on the requested controls. A prior recommendation, locale, dark mode, "modern", generic glass or a generic redesign does not select this preset. Honor refusals, exclusions, removals and changed preferences. Never set a persistent default.
- **Extend** — Each entry has a stable slug, aliases, fit, limitations, guide and optional offline reference. Load only the chosen entry. Do not mix entries unless requested.

## clear-hybrid · Liquid Glass — شفاف ترکیبی / ترکیبی شفاف · Clear Hybrid / Hybrid Clear

Best on floating tabs, toolbars and small controls over imagery. [Persian implementation guide](assets/clear-hybrid/Liquid-Glass-Day-Night.md) · [Offline day/night demo](assets/clear-hybrid/Liquid-Glass-Day-Night.html). Read the guide on selection. Inspect HTML selectively, skipping inline base64. Use its mix + clear at 100% as visual reference. Preserve project content, fonts and brand. Keep comparison photos, controls and credits in the demo only. Never introduce striped backgrounds.

1. For a known image, sample aligned backdrop pixels along the inward normal within a 6–12 CSS px rim, fading via smoothstep raised to 1.35. Keep the center transparent. Reference shader gains: refraction 1.46, highlight 1.17, dispersion 0.94, tint 0.06 and blur sample offset 0.66 CSS px. Scale dispersion with displacement down to zero. Draw text and icons separately. For dynamic DOM use a supported path or disclose approximate CSS glass, never claim real refraction from blur alone.
2. Share a spring indicator across tabs (unit mass, stiffness 239, damping 21). Retarget from current position. Measure actual RTL/LTR bounds after resize. Merge nearby shapes visually (22px reference radius) without merging hit areas. Keep keyboard, focus, selection, touch cancellation and vertical scroll intact.
3. Adapt contrast locally with hysteresis. Support reduced motion, reduced transparency and a readable solid fallback on unsupported devices or context loss. Stop drawing once settled. Check both themes, zero strength, rapid switching, mobile, desktop and zoom. Report actual tests and rendering limits.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
