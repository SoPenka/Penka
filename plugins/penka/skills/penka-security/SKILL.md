---
name: penka-security
description: "Perform defensive application security review, authentication and authorization checks."
---
# Perform defensive application security review, authentication and authorization checks.

Map trust boundaries and assets. Check object-level access, CSRF, XSS, injection, SSRF, session expiry, secret storage and dependency risks. Use least privilege, redact evidence, test denied access in authorized environments. Report severity, evidence, remediation and retest. Never run unapproved intrusive scans.

Use only available tools and project-authorized actions. Preserve existing user data and changes. Report evidence, limitations and unrun tests.

For specialized checks select relevant penka skills for secure code review, web APIs, access control, secrets, supply chain, cloud, AI/MCP, WordPress, ecommerce, threat modeling, incident response and security testing.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

## Evidence and boundaries
For each finding identify the entry point, trust boundary, affected resource, preconditions and concrete evidence. Classify severity with context and distinguish confirmed issues from hypotheses. Use synthetic data for verification. After remediation run targeted negative and positive regression tests. Report tools used and checks that could not run.

Default to penka-secure-by-default. Select penka-cryptography for authenticated encryption, penka-crypto-agility and penka-post-quantum for provider transitions, penka-key-management for rotation, penka-token-security for reset and refresh flows, penka-zero-trust for service boundaries, penka-security-hardening for uploads, and penka-data-privacy for retention. Run penka-security-regression on disposable data and report unverified controls with penka-release-security-gate and penka-security-report.
