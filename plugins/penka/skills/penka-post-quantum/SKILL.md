---
name: penka-post-quantum
description: "Post-quantum readiness, ML-KEM, ML-DSA, SLH-DSA and hybrid TLS. پسا کوانتومی"
---

Map information lifetime, endpoints and provider versions. Use maintained implementations of FIPS 203, 204 and 205 for their distinct key establishment and signature purposes. Run python scripts/check.py with OpenSSL 3.5+ on a trusted host. It checks ML-KEM-768 agreement, ML-DSA-65 and SLH-DSA-SHA2-128s signing and verification, and a loopback TLS 1.3 exchange restricted to X25519MLKEM768 with a traditional EC certificate. No production settings change. Distinguish hybrid key establishment from certificate authentication. Record provider errors as unverified. Check both endpoints, client coverage, message sizes and rollback before any rollout. Never implement custom cryptographic algorithms or silent downgrade.
