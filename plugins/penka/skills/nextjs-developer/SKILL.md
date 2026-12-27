---
name: nextjs-developer
description: 'Use when building Next.js 16+ applications with App Router, server components, or server actions. Invoke to configure route handlers, implement proxy, set up API routes, add streaming SSR, write generateMetadata for SEO, scaffold loading.tsx/error.tsx boundaries, or deploy to Vercel. Triggers on: Next.js, Next.js 16, App Router, RSC, use server, Server Components, Server Actions, React Server Components, generateMetadata, loading.tsx, Next.js deployment, Vercel, Next.js performance.'
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: frontend
  triggers: Next.js, Next.js 16, App Router, Server Components, Server Actions, React Server Components, Next.js deployment, Vercel, Next.js performance
  role: specialist
  scope: implementation
  output-format: code
  upstream-docs: https://nextjs.org/docs
  baseline: Next.js 16
  related-skills: typescript-pro, nuxt-expert, firebase-expert
---
# Scoped workflow
Match Next version and router. Choose server/client boundaries intentionally; protect server actions and route handlers, cache only safe data, handle loading/error and metadata. Test build, navigation, auth and rendering.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [app router](references/app-router.md)
- [data fetching](references/data-fetching.md)
- [deployment](references/deployment.md)
- [server actions](references/server-actions.md)
- [server components](references/server-components.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
