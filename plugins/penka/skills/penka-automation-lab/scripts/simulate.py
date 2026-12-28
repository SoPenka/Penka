#!/usr/bin/env python3
"""Simulate linear transformations over JSON fixtures without external effects."""
import argparse
import copy
import json
from pathlib import Path

def simulate(config):
    if not isinstance(config, dict) or not isinstance(config.get("steps"), list) or not isinstance(config.get("events"), list):
        raise ValueError("config must contain steps and events arrays")
    if len(config["steps"]) > 50 or len(config["events"]) > 10000:
        raise ValueError("fixture limit exceeded")
    seen = set()
    outcomes = []
    for source in config["events"]:
        if not isinstance(source, dict) or not isinstance(source.get("id"), str):
            raise ValueError("each event needs a string id")
        identifier = source["id"]
        if identifier in seen:
            outcomes.append({"id": identifier, "status": "duplicate"})
            continue
        seen.add(identifier)
        current = copy.deepcopy(source)
        try:
            delays=[]
            for step in config["steps"]:
                if not isinstance(step, dict): raise ValueError("step must be an object")
                operation = step.get("op")
                if operation == "retry":
                    failures=current.get('failures',0)
                    budget=step.get('retries',3)
                    if type(failures)!=int or failures<0 or type(budget)!=int or not 0<=budget<=8:
                        raise ValueError('invalid retry bounds')
                    delays.extend(min(2**i,60) for i in range(min(failures,budget)))
                    if failures>budget:raise ValueError('retry exhausted')
                elif operation == "require":
                    field = step.get("field")
                    if not isinstance(field, str): raise ValueError("require needs field")
                    if field not in current or current[field] is None or current[field] == "":
                        raise ValueError("required field is missing")
                elif operation == "set":
                    field = step.get("field")
                    if not isinstance(field, str) or field == "id": raise ValueError("invalid set field")
                    current[field] = copy.deepcopy(step.get("value"))
                elif operation == "fail":
                    raise ValueError("simulated failure")
                else:
                    raise ValueError("unsupported operation")
            outcomes.append({"id": identifier, "status": "success", "output": current,"delay_seconds":delays})
        except ValueError as error:
            outcomes.append({"id": identifier, "status": "failed", "error": str(error),"dead_letter":True,"delay_seconds":delays})
    return {"outcomes": outcomes, "note": "Fixture simulation only. No platform or external service was executed."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture")
    args = parser.parse_args()
    try:
        p = Path(args.fixture)
        if p.stat().st_size > 2_000_000: raise ValueError("fixture too large")
        print(json.dumps(simulate(json.loads(p.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.exit(2, f"simulate: {error}\n")

if __name__ == "__main__":
    main()
