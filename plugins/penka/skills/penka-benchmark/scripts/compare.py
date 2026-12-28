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
        if item.get('driver',{}).get('code',0)!=0:raise ValueError('driver error')
        for field in ('tokens','cost_usd','review_score'):
            if field not in item:continue
            v=item[field]
            if type(v) not in (int,float) or not math.isfinite(v) or v<0 or (field=='tokens' and type(v)!=int) or (field=='review_score' and v>100):
                raise ValueError('invalid metric '+field)
        result.append(item)
    return result

def summarize(trials):
    optional={k:sum(t[k] for t in trials) if all(k in t for t in trials) else None for k in ('tokens','cost_usd')}
    if all('review_score' in t for t in trials):optional['median_review_score']=statistics.median(t['review_score'] for t in trials)
    if all('outside_scope' in t for t in trials):optional['out_of_scope_trials']=sum(bool(t['outside_scope']) for t in trials)
    return {**optional,"trials": len(trials), "median_seconds": statistics.median(x["seconds"] for x in trials),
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
        def identity(items):
            return sorted((t['task'],str(t.get('revision')),str(t.get('model'))) for t in items)
        if identity(baseline)!=identity(treatment):raise ValueError('model or revision mismatch')
        print(json.dumps({"without": summarize(baseline), "with_penka": summarize(treatment),
                          "note": "Summaries do not measure correctness, statistical significance or causality."},
                         ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.exit(2, f"benchmark: {exc}\n")

if __name__ == "__main__":
    main()
