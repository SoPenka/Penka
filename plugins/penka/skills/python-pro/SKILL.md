---
name: python-pro
description: Use when building Python 3.11+ applications requiring type safety, async programming, or robust error handling. Generates type-annotated Python code, configures mypy in strict mode, writes pytest test suites with fixtures and mocking, and validates code with black and ruff. Invoke for type hints, async/await patterns, dataclasses, dependency injection, logging configuration, and structured error handling.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: language
  triggers: Python development, type hints, async Python, pytest, mypy, dataclasses, Python best practices, Pythonic code
  role: specialist
  scope: implementation
  output-format: code
  upstream-docs: https://docs.python.org/3/
  baseline: Python 3.11
  related-skills: fastapi-expert, devops-engineer
---
# Scoped workflow
Match Python version and dependencies. Prefer explicit contracts, readable type hints, structured errors, resource cleanup and deterministic fixtures. Run focused tests and supported lints; avoid upgrading dependencies unnecessarily.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [async patterns](references/async-patterns.md)
- [packaging](references/packaging.md)
- [standard library](references/standard-library.md)
- [testing](references/testing.md)
- [type system](references/type-system.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
