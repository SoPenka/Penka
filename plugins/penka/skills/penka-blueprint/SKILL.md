---
name: penka-blueprint
description: "Select and adapt runnable application starter templates for store, CRM, LMS, ATS, chat and admin."
---
# penka-blueprint

First inspect the project, desired stack, licensing and deployment environment. Use an existing verified runnable template when available and adapt its data model, authentication, permissions, migrations, tests and README. Review third-party license and initialization steps. If no verified template exists, build the requested app with working code and tests in the chosen stack. Never claim a template is included or production-ready without inspecting and executing it.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

The bundled local examples are in [assets/starter](assets/starter/README.md). Six variants demonstrate SQLite, password-based sign-in, session and CSRF controls and dedicated workflows with event history. They include a small shared UI and are not full product templates. Run the provided tests and never deploy them as production services. Build the actual requested features and security controls on the chosen project stack.

Start with the admin variant for member onboarding. See the team mode instructions and test_team.py for the permission boundaries, transactional checkout, quiz scoring and scheduling. Use single-purpose disposable data.

Read the starter migration and account-security notes before upgrading. Existing session cookies are invalidated during migration. Raw numeric record identifiers are no longer accepted by the public API. The new session controls, optional TOTP, passkey step-up and WebSocket notifications are local demonstrations only.

For live checks, local drills and deployment limits, consult [verification instructions](../penka-benchmark/VALIDATION-10.3.md).

When state must propagate live, use [real-time engineering](../penka-realtime-engineering/SKILL.md). Choose the transport for this workload, preserve authorization and verify across independent sessions after disconnect.
