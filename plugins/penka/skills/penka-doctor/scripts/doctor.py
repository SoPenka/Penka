#!/usr/bin/env python3
"""Read-only, bounded project inventory. No package scripts are executed."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess

MANIFESTS = {
    "package.json": "JavaScript/TypeScript", "pyproject.toml": "Python",
    "requirements.txt": "Python", "composer.json": "PHP",
    "Cargo.toml": "Rust", "go.mod": "Go", "pubspec.yaml": "Flutter/Dart",
    "pom.xml": "Java/Maven", "build.gradle": "JVM/Gradle",
    "build.gradle.kts": "JVM/Gradle", "Package.swift": "Swift",
    "global.json": ".NET", "docker-compose.yml": "Docker Compose",
    "compose.yaml": "Docker Compose", "Dockerfile": "Docker",
}
TOOLS = ("git", "node", "npm", "pnpm", "python3", "php", "composer",
         "dotnet", "java", "mvn", "gradle", "go", "cargo", "rustc",
         "flutter", "dart", "swift", "docker", "n8n", "playwright",
         "semgrep", "gitleaks")

def inspect(root):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("project path must be a directory")
    indicators = [{"file": name, "technology": tech} for name, tech in MANIFESTS.items()
                  if (root / name).is_file() and not (root / name).is_symlink()]
    for name in ("index.html", "dist/index.html"):
        candidate = root / name
        if candidate.is_file() and not candidate.is_symlink() and (name == "index.html" or not candidate.parent.is_symlink()):
            indicators.append({"file": name, "technology": "HTML"})
    for path in sorted(root.glob("*.csproj"))[:50]:
        if path.is_file() and not path.is_symlink():
            indicators.append({"file": path.name, "technology": ".NET/C#"})
    report = {"project": str(root), "indicators": indicators,
              "tools": {name: bool(shutil.which(name)) for name in TOOLS},
              "scripts": [], "warnings": [], "git": {"available": False}}
    pkg = root / "package.json"
    if pkg.is_file() and not pkg.is_symlink():
        if pkg.stat().st_size <= 524288:
            try:
                data = json.loads(pkg.read_text(encoding="utf-8-sig"))
                scripts = data.get("scripts", {})
                if isinstance(scripts, dict):
                    report["scripts"] = sorted(k for k in scripts if isinstance(k, str))
            except (ValueError, UnicodeError, OSError):
                report["warnings"].append("package.json could not be parsed")
        else:
            report["warnings"].append("package.json exceeds 512 KiB")
    lockfiles = [name for name in ("package-lock.json", "pnpm-lock.yaml", "yarn.lock",
                 "poetry.lock", "uv.lock", "Cargo.lock", "composer.lock", "go.sum")
                 if (root / name).is_file() and not (root / name).is_symlink()]
    report["lockfiles"] = lockfiles
    node_locks = [name for name in lockfiles if name in ("package-lock.json", "pnpm-lock.yaml", "yarn.lock")]
    if len(node_locks) > 1:
        report["warnings"].append("multiple JavaScript package-manager lockfiles detected")
    needed = {"package.json": "node", "composer.json": "php", "go.mod": "go",
              "Cargo.toml": "cargo", "pubspec.yaml": "flutter"}
    for manifest, executable in needed.items():
        if (root / manifest).is_file() and not report["tools"].get(executable, False):
            report["warnings"].append(f"{manifest} detected but {executable} was not found on PATH")
    if shutil.which("git"):
        try:
            run = subprocess.run(["git", "-C", str(root), "status", "--porcelain"],
                                 capture_output=True, text=True, timeout=5, check=False)
            if run.returncode == 0:
                report["git"] = {"available": True, "changed_entries": len(run.stdout.splitlines())}
        except (OSError, subprocess.TimeoutExpired):
            report["warnings"].append("git status unavailable")
    report["warnings"].append("Tool presence is not a version check or a test result")
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.project), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"doctor: {exc}\n")

if __name__ == "__main__":
    main()
