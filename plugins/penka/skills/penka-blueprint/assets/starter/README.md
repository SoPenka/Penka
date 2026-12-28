# Penka local API demonstrations

Choose a type from store, crm, lms, ats, chat or admin. Set PENKA_STARTER_PASSWORD to at least 12 characters and run python app.py --kind store. The server binds to localhost and creates a SQLite database. Open http://127.0.0.1:8765 for the simple UI. Sign in through POST /api/login using username admin, then use GET /api/session and /api/records. POST /api/records creates a record. PUT and DELETE /api/records/{id} update or remove owned records. All write operations require the CSRF token. POST /api/records requires the returned X-CSRF-Token and the exact fields listed by the session endpoint.

POST /api/action takes id and value. For store pass positive integer units for an atomic stock decrement and order total in minor units. For chat pass reply text. For CRM, ATS, LMS and admin pass the displayed stage or status for the next transition. The session returns ordered choices. History shows the latest 20 events per record. Deleting a record clears its history. Admin edits can override stages.

Local team demos. Use only synthetic fixtures. No production payments, TLS, throttling or institutional identity. Never expose the server. Run python -m unittest before adapting.

For team mode run admin first with --kind admin --db team.sqlite and create a member. Stop the process and start a different kind with the same database. Use separate browser profiles for admin and member. Cookies on localhost can span ports. Do not mix unrelated projects or use actual personal data. Disable a member via admin to revoke sessions. Members cannot edit or delete base records. The shared demo team sees CRM and ATS records and the chat room, so never use this for private conversations or candidate data.

The team endpoint supports simulated multi-line checkout with replay protection, dated follow-ups and interviews, shared chat with 3-second polling, and quiz scores. In LMS publish the course before setting Question|Answer. The newest quiz is current. Activity shows 25 entries and is removed with a record. This local app does not implement a production audit log, payment provider, message broker, resume hosting or multi-tenant access control.
