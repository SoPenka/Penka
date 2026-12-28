---
name: penka-crypto-agility
description: "Cryptographic inventory and migration planning"
---

Inventory the asset, confidentiality lifetime, algorithm, purpose, key identifier, certificate chain, provider version, environment, client support and owner. Keep a policy allowlist separate from the untrusted envelope. Reject unknown versions. Write new records using the selected version, read legacy formats only for a bounded migration window. Count old records, rotate on read or in bounded batches, check restoration of old backups, test downgrade refusal and document rollback before retiring keys.
