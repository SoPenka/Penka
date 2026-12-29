---
name: penka-workflow-automation
description: "Design, implement, test, troubleshoot and maintain workflow automation, n8n, Make, Zapier, Node-RED and similar tools. اتوماسیون، گردش کار، n8n، میک، زپیر"
---
# Workflow automation

Identify the user's target platform, existing workflow, triggers, inputs, outputs, data owners, schedule and side effects. Preserve existing behavior and record any assumptions. For platform-specific actions inspect current documentation and live tool schemas. Discover available integrations and ask for access only when needed. Use the user's authorized instance and avoid exporting credentials.

For n8n, consult the official n8n skills included alongside this skill. They are documentation and do not install n8n, its MCP server, hooks or configure connections. Use only actual host tools and verified instance capabilities. User instructions and host rules take precedence over upstream defaults. For other platforms apply native capabilities and current documentation rather than assuming n8n syntax.

Map trigger, transformations, branches, external actions, errors and recovery. Check permissions, input validation, secret storage, retry safety, idempotency, rate limits, pagination, time zones, execution history, observability and retention. Use representative synthetic fixtures and mocked side effects where possible. Before any real external message, payment, destructive change or publication follow user authorization and host controls.

Inspect an existing automation before modifying it. Preserve identifiers, connection mappings and credential bindings. Prepare a diff and rollback plan for consequential changes. Test success, invalid input, retry, duplicate events and partial failures in an authorized environment. Report exactly what was created, executed and not verified.

## Version and deployment awareness
Confirm the target platform version and current official documentation. For n8n 3.x, use a supported distribution for that release. The npm package currently provides the 2.x line, so a successful npm test does not establish 3.x compatibility. Never copy or redistribute n8n's application as part of this skill bundle. Respect the license for the user's deployment model.

When state must propagate live, use [real-time engineering](../penka-realtime-engineering/SKILL.md). Choose the transport for this workload, preserve authorization and verify across independent sessions after disconnect.
