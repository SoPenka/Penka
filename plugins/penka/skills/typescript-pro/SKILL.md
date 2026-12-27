---
name: typescript-pro
description: Implements advanced TypeScript type systems, creates custom type guards, utility types, and branded types, and configures tRPC for end-to-end type safety. Use when building TypeScript applications requiring advanced generics, conditional or mapped types, discriminated unions, monorepo setup, or full-stack type safety with tRPC.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: language
  triggers: TypeScript, generics, type safety, conditional types, mapped types, tRPC, tsconfig, type guards, discriminated unions
  role: specialist
  scope: implementation
  output-format: code
  upstream-docs: https://www.typescriptlang.org/docs/
  baseline: TypeScript 5.0
  related-skills: fullstack-guardian, api-designer
---
# Scoped workflow
Inspect tsconfig and dependencies. Preserve runtime validation at trust boundaries, use narrow types, discriminated unions and safe generics; avoid unchecked casts and unnecessary abstraction. Type-check and test public contracts.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [advanced types](references/advanced-types.md)
- [configuration](references/configuration.md)
- [patterns](references/patterns.md)
- [type guards](references/type-guards.md)
- [utility types](references/utility-types.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
