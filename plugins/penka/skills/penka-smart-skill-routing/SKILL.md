---
name: penka-smart-skill-routing
description: Use for smart skill routing tasks in software projects.
---
# Scoped routing
Start with penka-engineering. Choose one primary workflow and at most three specialists initially; expand only for a concrete uncovered risk. Explicit user scope overrides defaults. Never load all skills. For UI select design-critique for audit, frontend-design for new design, penka-persian-rtl-advanced for technical direction checks in Persian, Arabic, bilingual and mixed direction UI when applicable, visual-regression for comparison. For bugs select debugging and regression-prevention; for auth/security select security and authentication-engineering. For release use release-gates. Role skills are perspectives, not independent agents. Tool skills are conditional on availability. Resolve overlaps by using the most specific workflow, not repeating generic checks. Record selected skills and why; do not claim token savings without measurement.

Run `python3 scripts/route.py "task" --measure` from this skill directory if shell exists. Selected names are suggestions, deferred matches must be reviewed, not discarded. Markdown byte counts are not billed tokens or automatic activation.

Base visual style on the brief and product identity. Language alone does not select a theme.

Prefer stack-specific workflow(s) from [specialist map](../penka-engineering/references/stack-specialists.md) when a concrete technology is named or identified in manifests. Use the existing general skills for project-specific constraints. Do not load all imported guidance.

Review `covered` suggestions as redundant starting points, not permanent exclusions. Use `followup` for project-specific constraints and `deferred_risks` before final release. A scoped suggestion is not automatic host activation. Many specialist skills now offer concise entrypoints and full WORKFLOW.md on demand.

When the request is brief and an existing project is available, use the penka-smart-skill-routing helper from its own directory with python3 scripts/route.py "task" --project /path/to/app. Select the affected app directory in a monorepo. The optional profile reads only root manifests up to 512 KiB each and checks lockfile names. Review evidence and warnings, confirm the actual runtime and inspect script bodies and lifecycle hooks before running relevant checks. Candidates are suggestions. Never infer test success from script names. Without a shell, inspect the same manifests manually.

For UI style advice, comparisons or an explicit Clear Hybrid request, consult [Penka design collection](../penka-design-collection/SKILL.md). Suggest the preset during relevant consultations. Only apply it on explicit selection. Never infer consent from a generic build, generic glass request, style discussion or language.

For security work, select penka-security plus task-specific defensive skills such as penka-web-api-security, penka-access-control-security, penka-wordpress-security-review, penka-ai-mcp-security or penka-security-testing-remediation. Apply the smallest relevant set and expand for uncovered risks.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

For workflow automation, n8n, Make, Zapier or Node-RED choose [workflow automation](../penka-workflow-automation/SKILL.md) and relevant platform-specific skills. Verify actual tools and capabilities before use.

Use the adjacent mode planner for optional byte limits. Treat repeated matches as one skill. Preserve deferred risks even if a specialist fills the first slot.

Prioritize explicit skill IDs. For alignment, breakpoint and reflow work start with penka-responsive-inspector. Open penka-visual-qa when measuring rendered results. Keep permission and data risks in scope even when a byte budget defers checks.

For local UI workflows see [offline design](../penka-local-design/SKILL.md). Choose just the requested operation. Prefer local HTML when a target framework is unavailable. Never upload assets to a design service implicitly.
