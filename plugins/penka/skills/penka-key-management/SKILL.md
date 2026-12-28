---
name: penka-key-management
description: "KMS secret storage, envelope encryption and key rotation"
---

Separate data encryption keys from key encryption keys. Bind unwrap policy to service identity and authenticated context. Prefer managed KMS, short-lived workload credentials and audit trails. Never write secret values in reports or source. Test denied roles and KMS outage. Rotate aliases and wrap new keys before migrating old envelopes. Measure old-key reads and restore a historical backup. Retire only after retention and recovery requirements are met. An environment variable is a local integration point, not a KMS.
