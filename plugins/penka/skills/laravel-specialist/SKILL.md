---
name: laravel-specialist
description: Build and configure Laravel 12+ applications, including creating Eloquent models and relationships, implementing Sanctum authentication, configuring Horizon queues, designing RESTful APIs with API resources, and building reactive interfaces with Livewire. Use when creating Laravel models, setting up queue workers, implementing Sanctum auth flows, building Livewire components, optimising Eloquent queries, or writing Pest/PHPUnit tests for Laravel features.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: backend
  triggers: Laravel, Eloquent, PHP framework, Laravel API, Artisan, Blade templates, Laravel queues, Livewire, Laravel testing, Sanctum, Horizon
  role: specialist
  scope: implementation
  output-format: code
  upstream-docs: https://laravel.com/docs
  baseline: Laravel 12, PHP 8.3
  related-skills: fullstack-guardian, test-master, devops-engineer, security-reviewer
---
# Scoped workflow
Match existing PHP and Laravel versions. Review routes, policies, request validation, Eloquent queries, transactions, queues and retries. Authenticate and authorize server-side; regression-test existing migrations and feature paths.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [eloquent](references/eloquent.md)
- [livewire](references/livewire.md)
- [queues](references/queues.md)
- [routing](references/routing.md)
- [testing](references/testing.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
