---
name: penka-database-modeling
description: "Design schemas, ERDs, migrations, data cleanup, ORM mappings and fixture sets. طراحی و پاکسازی دیتابیس"
---

# Model from invariants
1. Define the grain, owner, lifetime, natural key, generated key and allowed transitions for every entity. Map one-to-many with foreign keys and many-to-many with a constrained junction. Show a Mermaid diagram from actual metadata. Mark inferred links separately.
2. Start normalized. Move repeating items into child rows and attributes depending on other non-key attributes into separate entities. Preserve immutable historical snapshots such as purchased price. Only denormalize against measured latency with a rebuild and drift check.
3. Example order lines need primary key (order_id,line_no), a non-null product reference, units constrained positive, price in integer minor units with currency, and explicit deletion policy. A unique tenant and idempotency key pair prevents duplicate checkout. Use composite tenant references to block cross-tenant links.
4. For existing systems reconcile ORM models against DDL, actual constraints, migration checksums, triggers and views. Look for N+1 by counting statements at 1 and 50 parents. Batch or prefetch, then remeasure rows, memory and pagination. Avoid unbounded eager joins.
5. Produce a dictionary of type, nullability, key, classification and owner. Profile nulls, blank strings, normalized duplicates and orphans. Record conflicting records by opaque identifiers in a restricted review queue. Never guess winners. Preserve raw values and map approved transformations in staging. Date conversion requires explicit calendar, timezone, leap-year fixtures and round-trip tests.
6. Seed deterministic synthetic records for empty, boundary, Unicode, duplicate, orphan and concurrent writes. Assert valid writes succeed and impossible states fail. Deliver migration, validation, rollback, fixtures and plans. See penka-database for the SQLite lab and penka-prisma-client-api for Prisma.
