---
name: penka-autofix
description: "Reproduce, fix and verify a specific bug with minimal changes."
---
# penka-autofix

Define the expected and actual behavior and identify affected files. Reproduce in a safe environment and add a focused failing test when feasible. Trace the root cause, make a scoped correction and rerun the failing and adjacent tests. If the test still fails, inspect the evidence and iterate. Preserve user changes, data and API contracts. Report reproduction, diff, test results and unresolved blockers. Never claim a fix from a static guess.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

## Reproducible repair
Use a trusted disposable environment. These commands execute real code with local privileges. Review every check and patch first. A temporary Git clone isolates files only. Avoid credentials, network writes, submodule dependencies and destructive tests. Use a throwaway snapshot if uncommitted work matters. Keep acceptance tests outside the editable scope, preferably external.
Run `python3 scripts/trial.py REPO config.json first.diff revised.diff`. Config example
```json
{"checks":[["python3","-m","unittest","test_bug"],["python3","-m","unittest"]],"scope":["app.py"],"failure_code":1}
```
Confirm the first failure is the expected defect by examining the original failing test. Generate a minimal unified Git diff from the diagnosed cause. Each candidate starts at HEAD. Inspect rejected cases, revise and retry. A verified index is one-based. Review the selected diff, check the actual worktree for conflicts, apply with git apply --check then git apply when authorized, and rerun checks there. The evaluator never applies to the original project.

Use --verified-copy NEW_DIRECTORY to materialize the first passing patch in a separate clean checkout. Use only immutable reviewed candidates. Failed attempts are discarded. Keep the original untouched until the user authorizes applying the result.
