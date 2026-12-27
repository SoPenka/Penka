# Penka local API demonstrations

Choose a type from store, crm, lms, ats, chat or admin. Set PENKA_STARTER_PASSWORD to at least 12 characters and run python app.py --kind store. The server binds to localhost and creates a SQLite database. Open http://127.0.0.1:8765 for the simple UI. Sign in through POST /api/login using username admin, then use GET /api/session and /api/records. POST /api/records creates a record. PUT and DELETE /api/records/{id} update or remove owned records. All write operations require the CSRF token. POST /api/records requires the returned X-CSRF-Token and the exact fields listed by the session endpoint.

POST /api/action takes id and value. For store pass positive integer units for an atomic stock decrement and order total in minor units. For chat pass reply text. For CRM, ATS, LMS and admin pass the displayed stage or status for the next transition. The session returns ordered choices. History shows the latest 20 events per record. Deleting a record clears its history. Admin edits can override stages.

Local single-operator starters only. No payments, learner accounts, actual access grants, live multiuser delivery, immutable audit, TLS or throttling. Use synthetic data, separate database files per demonstration and never expose the server. Run python -m unittest before adapting.
