---
name: penka-token-security
description: "Single-use reset and download tokens, short-lived access and rotating refresh credentials"
---

See scripts/tokens.py Store for an isolated SQLite example. Issue only after authorization. Supply actor and resource from server-side context and bind purpose. Store only digests. Deliver reset secrets through a verified channel. Redeem once under a transaction. Couple the final business operation and authorization within the same transaction in the target application. Concurrent refresh reuse revokes the family. Access tokens remain separate and need explicit actor revocation. Set absolute expiry. Clean up expired rows without deleting replay evidence early. Never place tokens in logs, analytics or referrers. Use a standard identity provider for OAuth.
