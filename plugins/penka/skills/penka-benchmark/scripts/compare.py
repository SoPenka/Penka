#!/usr/bin/env python3
"""Summarize measured benchmark trials without inferring quality."""
import argparse
import json
import math
import statistics
from pathlib import Path

def read(path):
    value = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(value, list) or not value:
        raise ValueError("each input must contain a nonempty array")
    result = []
    for item in value:
        if not isinstance(item, dict) or not isinstance(item.get("task"), str):
            raise ValueError("each trial requires a task string")
        duration = item.get("seconds")
        if isinstance(duration, bool) or not isinstance(duration, (int, float)) or not math.isfinite(duration) or duration < 0:
            raise ValueError("each trial requires finite nonnegative seconds")
        for field in ("passed", "failed", "changed_lines"):
            number = item.get(field)
            if isinstance(number, bool) or not isinstance(number, int) or number < 0:
                raise ValueError(f"{field} must be a nonnegative integer")
        result.append(item)
    return result

def summarize(trials):
    return {"trials": len(trials), "median_seconds": statistics.median(x["seconds"] for x in trials),
            "passed": sum(x["passed"] for x in trials), "failed": sum(x["failed"] for x in trials),
            "changed_lines": sum(x["changed_lines"] for x in trials)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("without")
    parser.add_argument("with_penka")
    args = parser.parse_args()
    try:
        baseline, treatment = read(args.without), read(args.with_penka)
        if sorted(x["task"] for x in baseline) != sorted(x["task"] for x in treatment):
            raise ValueError("task multisets must match across both inputs")
        print(json.dumps({"without": summarize(baseline), "with_penka": summarize(treatment),
                          "note": "Summaries do not measure correctness, statistical significance or causality."},
                         ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.exit(2, f"benchmark: {exc}\n")

if __name__ == "__main__":
    main()
