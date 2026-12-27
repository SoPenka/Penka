---
name: web-asset-generator
description: "Generate web assets including favicons, app icons (PWA), and social media meta images (Open Graph) for Facebook, Twitter, WhatsApp, and LinkedIn. Use when users need icons, favicons, social sharing images, or Open Graph images from logos or text slogans. Handles image resizing, text-to-image generation, and provides proper HTML meta tags."
---
Adapted for Penka. Reject irrelevant landing-page patterns for admin dashboards. Use the current project's architecture and user instructions first. Resolve local resources relative to this skill. If the host exposes only text, materialize needed files in scratch or use equivalent native tooling. Do not assume Claude paths or tools. Avoid global installs, external uploads and unrelated rewrites. Skip optional questions when context suffices.
For Persian interfaces use lang=fa and dir=rtl at the appropriate boundary, logical spacing, bdi for mixed text and LTR for code. Preserve identifiers, use licensed fonts with Persian glyphs, and check shaping, keyboard focus, 360px and desktop layouts. Respect reduced motion. Verify actual output and report untested paths.
# Site icon and social preview delivery
Inspect existing icon links, manifest, public root and base URL. Use the approved logo. Preserve aspect ratio and clear space. If none exists design a simple original vector mark readable at 16px. Use a separate approved 1200x630 social composition with real shaped Persian text. Never stretch a square logo to cover the card.
Use scripts/export.sh input-icon.png card.png NEW_DIR with ImageMagick for local raster exports. It expects two finished inputs. Inspect small icons at 1x, verify dimensions, test the ICO frames. Keep maskable icons separate until safe zone is verified.
Integrate /favicon.ico, /icon-32.png, apple-touch-icon.png and manifest entries for 192 and 512 using project base paths. Merge existing metadata. Set og:image and twitter:image to absolute public URLs only when the origin is known. Add alt text, verify actual MIME and HTTP status when accessible. Never upload private previews to validators.

## Best Practices

### Image Requirements
- **Logos**: Should be square or nearly square for best results
- **High resolution**: Provide largest available version (scripts will downscale)
- **Transparent backgrounds**: PNG with transparency works best for favicons
- **Solid backgrounds**: Recommended for app icons and social images

### Text Content
- **Manually fit type before exporting. Suggested starting sizes**:
  - Short text (≤20 chars): 144px font - Large and impactful
  - Medium text (21-40 chars): 120px font - Standard readable size
  - Long text (41-60 chars): 102px font - Reduced for fit
  - Very long text (>60 chars): 84px font - Minimal size
- Keep text concise for maximum impact
- Use 2-3 lines of text maximum for social images
- Avoid special characters that may not render well

### Color Choices
- Ensure sufficient contrast (4.5:1 minimum for readability)
- Use brand colors consistently
- Consider both light and dark mode contexts
For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
