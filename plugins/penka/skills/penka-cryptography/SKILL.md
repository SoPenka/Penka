---
name: penka-cryptography
description: "Encrypt sensitive files with AES-256-GCM or ChaCha20-Poly1305. رمزنگاری فایل و داده"
---

Classify plaintext, recipients, retention and recovery first. Prefer platform-managed encryption. For trusted small files use python scripts/vault.py seal SOURCE DEST --kid v1 --context UNIQUE_PURPOSE. Reverse with open using exactly the same authenticated context. Optional --chacha selects ChaCha20-Poly1305 on seal. Supply PENKA_VAULT_KEY through a secret manager as base64 of 32 random bytes, never a password. Use independent keys by environment and purpose. Never overwrite the source. Keep a recoverable encrypted backup and test decryption before retiring an old key. Random 96-bit nonces require bounded key use. Use managed key rotation for scale. This custom file envelope uses library AEAD and is specific to this sample.
Use SHA-256, SHA-512 or SHA-3 for digests against trusted references. Use HMAC-SHA-256 with a dedicated secret and constant-time verification for shared-key authentication. Do not equate output length with password security.
