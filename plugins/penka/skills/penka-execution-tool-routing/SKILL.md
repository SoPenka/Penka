---
name: penka-execution-tool-routing
description: "Use authorized engineering tools"
---
# Use authorized engineering tools
Discover available GitHub, browser, Figma, Context7, Sentry, database, Docker and Lighthouse capabilities; use least privilege; do not claim unavailable connections or results.
Inspect the actual project and preserve existing behavior. Report evidence, assumptions, changed files and blocked checks. Do not fabricate test results.

GitHub: use host repository/file read tools if exposed, or authorized local git. Browser: use host browser or installed Playwright on test URLs. DB: use approved read-only credentials and parameterized queries; never invent endpoints. Missing services are BLOCKED; switch to offline analysis and state what needs connection. Do not install an unreviewed MCP or send project content outside approved scope.
