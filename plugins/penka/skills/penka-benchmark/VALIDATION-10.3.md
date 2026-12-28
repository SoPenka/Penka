# Penka 10.3.0 • Verification record

2026-12-28 · Synthetic inputs only. Paths below start in skills/.

| Check | Observed | Reproduce |
|---|---|---|
| Google Apps Script | Live, two orders, zero blanks and duplicates. Whole-sheet detection included two extra summary rows. | Bind penka-data-studio/assets/audit.gs to a disposable sheet. Use =PENKAKEYS(A2:A3) with the two order IDs. Use text cells for leading zeros. The range function trims whitespace and reacts to edits. penkaQA() counts all rows below the header across the active sheet. |
| ClamAV 1.4.6 | FreshClam tested daily 28224, main 63 and bytecode 339. Generated PNG passed. A separate local test signature blocked the designated harmless fixture. | Update with freshclam, then run python penka-security-hardening/scripts/check_official.py DIRECTORY with Pillow installed. Default and directory scans require official signatures and reject databases over two days old. Explicit signature files are for offline fixtures only. |
| Six starters | Local nginx 1.26.3, TLS, invalid host and origin, direct backend denial, login, CSRF, write, SQLite backup and restore, session removal. | Run python rehearse.py from penka-blueprint/assets/starter on Linux as a non-root user with nginx and openssl on PATH. Use a disposable environment without inherited application secrets. |
| AWS KMS | Moto simulation only. No live key used. | With boto3 and cryptography, approved test IAM identity, explicit billing approval and PENKA_TEST_KEY_ARN for an existing symmetric test key, run python penka-key-management/scripts/check_kms.py --live. Requires GenerateDataKey and Decrypt. No key creation. |
| Power BI | Mock HTTP responses only. No live tenant result. | Import penka-data-studio/assets/orders.csv as Orders with text IDs and numeric amounts. Add the three measures from orders.dax separately. Provide PENKA_POWERBI_TOKEN via a secure process environment and run python penka-data-studio/scripts/powerbi.py DATASET_UUID against the approved test model. Expect 2, 30 and 0.30. |

## Deployment boundary

The drill creates temporary loopback ports, a one-day local certificate, a proxy secret and a separate temporary database for each variant. Chat uses polling. No public listener, customer data, permanent TLS trust, or hosted deployment. Do not copy the temporary configuration to production.

Before public traffic, select a host and region, provision managed certificates and secrets, replace the demonstration HTTP server with a supported application server, configure the exact WebAuthn relying party and origins, isolate tenants and test authorization. Verify encrypted off-host backups, expiry and recovery with a timed restore. Review logs, rate limits and data retention, test expected load, then canary with a rollback target. Roll back traffic before reverting incompatible schema changes. Block release on any missing evidence.
