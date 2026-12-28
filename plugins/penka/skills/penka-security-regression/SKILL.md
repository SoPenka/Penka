---
name: penka-security-regression
description: "Run repeatable defensive tests on synthetic fixtures before release"
---

From a complete copy run python scripts/test_controls.py using cryptography, pyotp and optionally argon2-cffi and webauthn. Then run python -m unittest from penka-blueprint/assets/starter. Use an isolated environment and synthetic secrets. Recheck that expired credentials, revoked sessions and invalid scopes stay denied. Include active session closure after role changes and device removal. Report actual tests, skips and runtime versions.
