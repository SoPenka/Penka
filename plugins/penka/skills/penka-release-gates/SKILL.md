---
name: penka-release-gates
description: Use for release gates tasks in software projects.
---
# Evidence gate
Define acceptance criteria per affected route, role and state. Record baseline and changed behavior. For each criterion record command or manual procedure, observed result, artifact path and status PASS/FAIL/BLOCKED/NOT_RUN. A missing or failed critical check prevents a verified release claim. Distinguish code inspection, unit test, browser test and production verification. Never fabricate results. For UI cover navigation, dialogs, keyboard, empty/loading/error, responsive and RTL when relevant. For backend cover authorization, persistence, concurrency and negative cases. Preserve unrelated changes and data. Report deployment separately; do not deploy without authorization.

Create an explicitly reviewed JSON array of checks with name, category, argv (array), timeout (seconds). Run `python3 scripts/check_release.py run PROJECT plan.json OUTSIDE_ROOT/evidence`, then `python3 scripts/check_release.py verify OUTSIDE_ROOT/evidence`. Only run trusted commands; no shell expansion by default. Local logs may contain secrets; redact before sharing. All listed checks must pass; manually ensure plan covers every applicable critical criterion. Hash verification is integrity, not signed proof or a guarantee of production readiness.

8.3: each local log is limited to 1 MiB; excessive output fails. Verification checks the expected ordered plan against every result. Prefer `verify OUTSIDE_ROOT/evidence --plan original-plan.json` with independently retained plan. POSIX timed-out process groups are terminated; Windows descendant cleanup is not guaranteed. Prior v2 evidence requires rerunning checks for v3.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
