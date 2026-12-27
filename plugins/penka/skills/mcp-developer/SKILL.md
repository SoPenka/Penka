---
name: mcp-developer
description: Use when building, debugging, or extending MCP servers or clients that connect AI systems with external tools and data sources. Invoke to implement tool handlers, configure resource providers, set up stdio/HTTP/SSE transport layers, validate schemas with Zod or Pydantic, debug protocol compliance issues, or scaffold complete MCP server/client projects using TypeScript or Python SDKs.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: api-architecture
  triggers: MCP, Model Context Protocol, MCP server, MCP client, Claude integration, AI tools, context protocol, JSON-RPC
  role: specialist
  scope: implementation
  output-format: code
  upstream-docs: https://modelcontextprotocol.io/
  related-skills: fastapi-expert, typescript-pro, security-reviewer, devops-engineer
---
# Scoped workflow
Clarify tool scope and available transport/SDK version. Define typed schemas and narrow permissions; validate responses, timeouts, errors and resource access. Use test fixtures; do not connect or expose a real service without configuration and authorization.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [protocol](references/protocol.md)
- [python sdk](references/python-sdk.md)
- [resources](references/resources.md)
- [tools](references/tools.md)
- [typescript sdk](references/typescript-sdk.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
