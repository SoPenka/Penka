---
name: penka-ecommerce
description: "Build commerce workflows"
---
# Build commerce workflows
Model catalog, cart, inventory, order and payment states; verify idempotency and refunds using sandbox payments.
Inspect the actual project and preserve existing behavior. Report evidence, assumptions, changed files and blocked checks. Do not fabricate test results.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

## Delivery checks
Map customer, catalog, cart and order flows. Preserve the existing pricing and stock model. Treat client prices as display values and verify server-side totals, permissions and inventory. Test empty cart, unavailable stock, duplicate checkout, payment failure and order ownership using sandbox fixtures. Label simulated payment and identify any unavailable backend.
