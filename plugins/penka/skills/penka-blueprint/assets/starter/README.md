# Penka local API demonstrations

Choose a type from store, crm, lms, ats, chat or admin. Set PENKA_STARTER_PASSWORD to at least 12 characters and run python app.py --kind store. The server binds to localhost and creates a SQLite database. Open http://127.0.0.1:8765 for the simple UI. Sign in through POST /api/login using username admin, then use GET /api/session and /api/records. POST /api/records creates a record. PUT and DELETE /api/records/{id} update or remove owned records. All write operations require the CSRF token. POST /api/records requires the returned X-CSRF-Token and the exact fields listed by the session endpoint.

These are minimal API examples, not full product templates. They do not include payment processing, course delivery, candidate pipeline, realtime chat, role management, TLS or rate limiting. A new database is required to change the initial password. Never deploy them to production.
