---
name: penka-database-guardian
description: "Database security, privacy, audit, access controls and tenant isolation. امنیت دیتابیس"
---

# Defensive review
Build a role × operation × resource matrix. Separate runtime, migration, reporting and backup identities. Grant only the required schemas and operations. Keep administrative credentials outside application config. Review secret rotation, private network exposure, verified TLS, encrypted backups and retention with the platform owner. Never log connection strings.
Test authorization on synthetic fixtures, including same-account, other-account, absent tenant, delegated operator and revoked role. Scope reads and mutations by tenant and actor. Apply row policies where supported and test with the actual restricted role. Parameterize values, allowlist identifiers, bound result sizes and set timeouts. Review exemptions such as privileged owners.
Log actor, timestamp, operation, scoped resource reference, outcome and correlation ID without recording sensitive fields. Set review ownership and tamper-resistant retention. Verify deletion also covers derived indexes and exports. Report observable evidence, failed controls and the smallest correction with negative tests. Follow OWASP Database Security Cheat Sheet and current vendor documentation. If only source is available mark runtime grants, TLS and backup state unknown.
