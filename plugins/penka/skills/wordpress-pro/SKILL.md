---
name: wordpress-pro
description: Develops custom WordPress themes and plugins, creates and registers Gutenberg blocks and block patterns, configures WooCommerce stores, implements WordPress REST API endpoints, applies security hardening (nonces, sanitization, escaping, capability checks), and optimizes performance through caching and query tuning. Use when building WordPress themes, writing plugins, customizing Gutenberg blocks, extending WooCommerce, working with ACF, using the WordPress REST API, applying hooks and filters, or improving WordPress performance and security.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: platform
  triggers: WordPress, WooCommerce, Gutenberg, WordPress theme, WordPress plugin, custom blocks, ACF, WordPress REST API, hooks, filters, WordPress performance, WordPress security
  role: expert
  scope: implementation
  output-format: code
  upstream-docs: https://developer.wordpress.org/
  baseline: WordPress 6.4, PHP 8.3
  related-skills: php-pro, laravel-specialist, fullstack-guardian, security-reviewer
---
# Scoped workflow
Inspect installed WordPress/PHP versions and plugin/theme structure. Use hooks and APIs, capability and object ownership checks, nonces for writes, parameterized SQL and escaped output. Preserve user data and unrelated plugins; test AJAX/REST, permissions, upgrade and rollback.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [gutenberg blocks](references/gutenberg-blocks.md)
- [hooks filters](references/hooks-filters.md)
- [performance security](references/performance-security.md)
- [plugin architecture](references/plugin-architecture.md)
- [theme development](references/theme-development.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
