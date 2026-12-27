---
name: animation-performance
description: Keep web animations inside the frame budget — animate composite-only properties, keep motion off the main thread when the page is busy, and find the cause when an animation drops frames. Use when an animation is janky, choppy, stutters, or drops frames; when choosing which property to animate; when deciding between CSS and JS animation on performance grounds; or when reaching for `will-change` or GPU layers. For choosing easing, duration, or whether to animate at all use animate; for reviewing motion as a whole use review-animations.
license: MIT
---
# Scoped workflow
Profile before changing animation. Inspect frame timing and paint/layout cost; favor compositor-friendly transform/opacity where appropriate, avoid gratuitous layers and verify reduced motion. Correct the measured bottleneck, not just duration.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.


For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
