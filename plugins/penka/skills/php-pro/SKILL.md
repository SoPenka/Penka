---
name: php-pro
description: Use when building PHP applications with modern PHP 8.3+ features, Laravel, or Symfony frameworks. Invokes strict typing, PHPStan level 9, async patterns with Swoole, and PSR standards. Creates controllers, configures middleware, generates migrations, writes PHPUnit/Pest tests, defines typed DTOs and value objects, sets up dependency injection, and scaffolds REST/GraphQL APIs. Use when working with Eloquent, Doctrine, Composer, Psalm, ReactPHP, or any PHP API development.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: language
  triggers: PHP, Laravel, Symfony, Composer, PHPStan, PSR, PHP API, Eloquent, Doctrine
  role: specialist
  scope: implementation
  output-format: code
  upstream-docs: https://www.php.net/manual/en/
  baseline: PHP 8.3, Laravel 13, Symfony 7.4
  related-skills: fullstack-guardian, fastapi-expert
---
# Scoped workflow
Match PHP/runtime constraints and framework. Use explicit types as supported, parameterized queries, safe error handling and validation; inspect Composer lock and run available static checks and focused tests, including legacy behavior.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [async patterns](references/async-patterns.md)
- [laravel patterns](references/laravel-patterns.md)
- [modern php features](references/modern-php-features.md)
- [symfony patterns](references/symfony-patterns.md)
- [testing quality](references/testing-quality.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
