---
name: penka-inspector
description: "Independently review an implementation against requirements and evidence."
---
# penka-inspector

Read the request, diff, changed call sites and applicable tests from a clean perspective. Check behavior, edge cases, authorization, privacy, compatibility, deployment assumptions and regressions. Reproduce material findings where safe. Classify issues with file locations, impact and verification. State which checks actually ran. A second agent may be used only when available and authorized; otherwise perform a separate review pass without claiming independent execution.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

Use scripts/inspect.py as an optional read-only working-tree and whitespace precheck. It is not a security review or an independent agent. Investigate actual source, requirements and tests separately.

Use `python3 scripts/gate.py REPO TRUSTED_POLICY.json` in a clean disposable checkout. Write your own policy outside the submitted tree, e.g.
```json
{"base":"HEAD~1","allowed":["app.py"],"required":["app.py"],"checks":{"regression":["python3","-B","-m","unittest"]}}
```
Review commands first. They execute with host permissions. Pin the approved base SHA. Verify test discovery and inspect logs independently. Exit status, output hashes, scope and whitespace do not prove test quality. Require separate review of migrations, environment secrets, restore path and post-deploy health before deployment.

For database changes require migration ID, before/after counts and invariants, owner/other-role tests, rollback rehearsal and a verified independent restore. Block on failed evidence. Distinguish extraction of a static policy from testing enforcement with actual restricted credentials.
