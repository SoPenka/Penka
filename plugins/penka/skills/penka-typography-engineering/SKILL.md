---
name: penka-typography-engineering
description: Choose and package Persian fonts for accessible Persian and multilingual interfaces, typography, Farsi numerals and RTL dashboards.
---
# Persian typography
Choose the project brand font when the user has rights to use it. The public package includes fonts listed in assets/catalog.json, including Vazirmatn, Vazir, Sahel, Shabnam, Samim, Parastoo and Tanha. Check each font license and keep its copyright notices.
For restricted or user-owned fonts, use only files the user supplies with permission. Do not fetch or reconstruct unavailable font files.
Run python3 export_fonts.py Vazirmatn /absolute/output/fonts 400 700 from this skill directory. Link the emitted CSS. Preserve the licenses and test Persian joining, half-spaces, mixed-direction labels, digits, zoom and mobile wrapping.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
