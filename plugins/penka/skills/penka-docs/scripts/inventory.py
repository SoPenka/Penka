#!/usr/bin/env python3
"""List project files without reading source contents or emitting secrets."""
import argparse
import json
import os
from pathlib import Path

SKIP = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next", "coverage"}
EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".php", ".go", ".rs", ".cs", ".java", ".kt", ".swift", ".dart", ".html", ".css", ".md"}
def inventory(directory, maximum=3000):
    root = Path(directory).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("project path must be a directory")
    result = []
    truncated = False
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith(".") and not (Path(current)/d).is_symlink())
        for name in sorted(files):
            p = Path(current)/name
            if p.is_symlink() or p.suffix.lower() not in EXTENSIONS:
                continue
            if len(result) >= maximum:
                truncated = True
                break
            result.append(str(p.relative_to(root)))
        if truncated:
            break
    return {"project": str(root), "files": result, "truncated": truncated,
            "note": "Filenames only. Architecture, endpoints and behavior require source inspection."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("--max-files", type=int, default=3000)
    args = parser.parse_args()
    if not 1 <= args.max_files <= 10000:
        parser.error("max-files must be between 1 and 10000")
    try:
        print(json.dumps(inventory(args.project, args.max_files), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        parser.exit(2, f"inventory: {error}\n")

if __name__ == "__main__":
    main()
