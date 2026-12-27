#!/usr/bin/env python3
"""Read-only, bounded inspection of a Git working tree."""
import argparse
import json
from pathlib import Path
import subprocess

def run(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=10, check=False)

def inspect(root):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("project must be a directory")
    status = run(root, "status", "--porcelain")
    if status.returncode:
        raise ValueError("not a Git working tree or status unavailable")
    unstaged = run(root, "diff", "--check")
    staged = run(root, "diff", "--cached", "--check")
    entries = status.stdout.splitlines()
    return {
        "project": str(root),
        "changed_entries": len(entries),
        "staged_entries": sum(len(line)>1 and line[0] not in " ?" for line in entries),
        "unstaged_entries": sum(len(line)>1 and line[1] not in " ?" for line in entries),
        "untracked_entries": sum(line.startswith("??") for line in entries),
        "staged_whitespace_check": "pass" if staged.returncode == 0 else "issues_or_error",
        "unstaged_whitespace_check": "pass" if unstaged.returncode == 0 else "issues_or_error",
        "note": "Git status and whitespace checks only. Requirements, security, correctness and tests require separate inspection."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.project), ensure_ascii=False, indent=2))
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(2, f"inspector: {error}\n")
