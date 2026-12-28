---
name: penka-secure-identifiers
description: "Opaque public IDs and server-side object authorization. شناسه غیرقابل پیش‌بینی"
---

Prefer 32 random bytes encoded URL-safe with a unique database constraint. Keep relational keys internal. Backfill existing rows transactionally and verify cardinality. Resolve every public reference against authenticated owner, tenant, operation and resource type. Verify all children in bulk requests. Test stale, unknown and different-owner identifiers using local fixtures. Change session and capability IDs on lifecycle events. Preserve stable object IDs unless revocation requires a new link. See penka-blueprint/assets/starter/guard.py.
