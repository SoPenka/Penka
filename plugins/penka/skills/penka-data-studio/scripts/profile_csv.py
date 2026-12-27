#!/usr/bin/env python3
"""Local CSV structure and quality summary; no source rows are emitted."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

def profile(path, delimiter, max_rows):
    result = {"rows": 0, "columns": [], "duplicate_headers": [], "malformed_rows": 0, "truncated": False}
    with Path(path).open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter=delimiter)
        header = next(reader, None)
        if not header:
            raise ValueError("CSV has no header")
        counts = Counter(header)
        result["duplicate_headers"] = sorted(name for name, count in counts.items() if count > 1)
        result["columns"] = [{"name": name, "empty": 0, "nonempty": 0} for name in header]
        for row in reader:
            if result["rows"] >= max_rows:
                result["truncated"] = True
                break
            result["rows"] += 1
            if len(row) != len(header):
                result["malformed_rows"] += 1
            for index, col in enumerate(result["columns"]):
                value = row[index] if index < len(row) else ""
                col["nonempty" if value.strip() else "empty"] += 1
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--delimiter", default=",")
    parser.add_argument("--max-rows", type=int, default=100000)
    args = parser.parse_args()
    if len(args.delimiter) != 1 or args.max_rows < 1:
        parser.error("delimiter must be one character and max-rows must be positive")
    try:
        print(json.dumps(profile(args.file, args.delimiter, args.max_rows), ensure_ascii=False, indent=2))
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(2, f"profile: {error}\n")

if __name__ == "__main__":
    main()
