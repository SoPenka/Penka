---
name: penka-release-security-gate
description: "Verify security evidence and block incomplete releases"
---

Run python scripts/report.py EVIDENCE.json REVISION --level critical (or advanced/basic). Use an independently reviewed JSON object with revision and checks. Each check maps a lower-case name to file, sha256 and status. Only pass with nonempty matching local evidence qualifies. Run with an empty checks object to discover required items. Treat unsigned evidence as untrusted until an independent reviewer verifies its provenance and relevance. In CI use a trusted policy outside the submitted tree and stop on nonzero. No deployment occurs.
