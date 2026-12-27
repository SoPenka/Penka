---
name: penka-benchmark
description: "Compare measured paired AI coding trials with and without Penka. بنچمارک پنکا"
---
# Benchmark

Use the same model, repository snapshot, task, available tools and acceptance tests in isolated workspaces. Record versions, timing boundaries, test outcomes, changes and limitations. Repeat trials where feasible and blind reviewers to the treatment. Do not equate lines changed with unnecessary changes or tests passed with overall quality. Record tokens and costs only if measured.

Run `python3 scripts/compare.py baseline.json penka.json` for paired summaries. Each file is a JSON array with objects containing task, seconds, passed, failed and changed_lines. It checks matching task counts and basic data types, then reports medians and totals. Review the diffs and quality independently. Report the full trial setup and avoid unsupported causal claims.
