---
name: penka-benchmark
description: "Compare measured paired AI coding trials with and without Penka. بنچمارک پنکا"
---
# Benchmark

Use the same model, repository snapshot, task, available tools and acceptance tests in isolated workspaces. Record versions, timing boundaries, test outcomes, changes and limitations. Repeat trials where feasible and blind reviewers to the treatment. Do not equate lines changed with unnecessary changes or tests passed with overall quality. Record tokens and costs only if measured.

Run `python3 scripts/compare.py baseline.json penka.json` for paired summaries. Each file is a JSON array with objects containing task, seconds, passed, failed and changed_lines. It checks matching task counts and basic data types, then reports medians and totals. Review the diffs and quality independently. Report the full trial setup and avoid unsupported causal claims.

Run `python3 scripts/paired.py REPO config.json NEW_DIR --pairs 3` then compare NEW_DIR/baseline.json and NEW_DIR/penka.json. Use the AutoFix trial configuration (checks and exact scope), plus task and model strings and baseline and penka argv arrays invoking reviewed local drivers. Each must leave uncommitted edits and use separate fresh profiles with the same prompt and tool limits. Only treatment should load Penka. Review costs and authorize model calls beforehand. Use trusted disposable environments and immutable external checks. Clones are not sandboxes. Timing excludes checkout and checks. Inspect driver status and binary counts, compare scope violations and have reviewers score maintainability separately. No model or provider is bundled.

Supply independently measured tokens and cost_usd plus a blind review_score from 0 to 100 per trial if available. Missing usage stays null. Compare only matching model, task and revision. Driver failures invalidate the comparison.

See VALIDATION.md for the 10.2 trial, test setup and limitations.
