---
name: fastapi-expert
description: 'Use when building high-performance async Python APIs with FastAPI and Pydantic V2. Invoke to create REST endpoints, define Pydantic models, implement authentication flows, set up async SQLAlchemy database operations, add JWT authentication, build WebSocket endpoints, or generate OpenAPI documentation. Trigger terms: FastAPI, Pydantic, async Python, Python API, REST API Python, SQLAlchemy async, JWT authentication, OpenAPI, Swagger Python.'
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: backend
  triggers: FastAPI, Pydantic, async Python, Python API, REST API Python, SQLAlchemy async, JWT authentication, OpenAPI, Swagger Python
  role: specialist
  scope: implementation
  output-format: code
  upstream-docs: https://fastapi.tiangolo.com/
  baseline: FastAPI 0.165, Pydantic V2
  related-skills: fullstack-guardian, django-expert, test-master, flask-expert, legacy-modernizer
---
# Scoped workflow
Match installed Python/FastAPI/Pydantic versions. Define request and response schemas, async resource lifetimes, auth, database transaction and error boundaries. Test endpoint contracts, denied access, timeouts and validation.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [async sqlalchemy](references/async-sqlalchemy.md)
- [authentication](references/authentication.md)
- [endpoints routing](references/endpoints-routing.md)
- [migration from django](references/migration-from-django.md)
- [pydantic v2](references/pydantic-v2.md)
- [testing async](references/testing-async.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
