---
name: penka-key-management
description: "KMS secret storage, envelope encryption and key rotation"
---

Separate data encryption keys from key encryption keys. Bind unwrap policy to service identity and authenticated context. Prefer managed KMS, short-lived workload credentials and audit trails. Never write secret values in reports or source. Test denied roles and KMS outage. Rotate aliases and wrap new keys before migrating old envelopes. Measure old-key reads and restore a historical backup. Retire only after retention and recovery requirements are met. An environment variable is a local integration point, not a KMS.

For AWS KMS use scripts/envelope.py with a restricted boto3 KMS client, a trusted symmetric key ARN from configuration and a stable nonsecret scope. Use a purpose and opaque resource reference. Context fields can appear in audit logs. Keep authorization independent of the envelope. Caller must enforce object ownership, limit request rates, handle service outages and verify old records after rotation. Never accept a key ARN from the object. Plaintext data keys exist briefly in process memory and Python does not guarantee erasure. Test locally using scripts/test_envelope.py with moto[kms], boto3 and cryptography. This emulator test cannot confirm live IAM, costs or regional policy.

For live checks, local drills and deployment limits, consult [verification instructions](../penka-benchmark/VALIDATION-10.3.md).
