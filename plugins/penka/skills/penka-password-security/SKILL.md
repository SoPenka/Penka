---
name: penka-password-security
description: "Argon2id, scrypt and password upgrades"
---

Use Argon2id through an established library with independent salts. The starter uses 64 MiB, 3 iterations, parallelism 1. Benchmark latency, peak memory and concurrent verification. For new stores without the library the fallback is scrypt N=131072 r=8 p=1. Fail closed if stored hashes require unavailable support. Preserve existing hashes until verified, then upgrade in a transaction and revoke sessions. Avoid single-pass hashes, silent truncation and reversible password storage. Add generic errors, rate controls and account recovery with verified ownership. See OWASP Password Storage Cheat Sheet.
