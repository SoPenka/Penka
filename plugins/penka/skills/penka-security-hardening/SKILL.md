---
name: penka-security-hardening
description: "Harden servers, inputs, uploaded files and HTTP boundaries"
---

Use maintained runtimes, TLS, narrowly scoped CSP and CORS, verified host and origin, bounded requests, safe errors and structured redacted logs. For uploads, isolate decoding, set total account quota and per-file limits. scripts/image_store.py put accepts only static JPEG and PNG, checks dimensions, re-encodes without metadata and writes an opaque filename. Use a trusted private directory outside the web root. Default scan requires clamscan and fails closed. Bind ownership before serving via short-lived access grants. Serve as attachment where appropriate. Apply expiry and deletion jobs with audit evidence. Treat documents and archives as separate workflows.

Use python scripts/test_scan.py with ClamAV and Pillow to verify the local scanner path. The fixture creates a synthetic signature for one harmless PNG and checks both rejection and admission. Never select signature_db from user input. Leave it unset for normal operation with the administrator-maintained default database. Check database freshness and update availability separately. This fixture is not malware coverage evidence.

For live checks, local drills and deployment limits, consult [verification instructions](../penka-benchmark/VALIDATION-10.3.md).
