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
                if not isinstance(data, dict): raise ValueError("object required")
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
    nested=[]
    scanned=0
    for folder,dirs,files in os.walk(root,followlinks=False):
        scanned+=1
        if scanned>500:
            report["warnings"].append("workspace scan truncated")
            break
        dirs[:]=sorted(d for d in dirs if not d.startswith('.') and d not in ('node_modules','vendor','dist','build','target','venv') and not (Path(folder)/d).is_symlink()) if len(Path(folder).relative_to(root).parts)<4 else []
        if Path(folder)!=root:
            for name in sorted(set(files)&MANIFESTS.keys()):
                if not (Path(folder)/name).is_symlink():
                    nested.append(dict(file=str((Path(folder)/name).relative_to(root)),technology=MANIFESTS[name]))
    report["workspaces"]=nested
    report["runtime_requirements"]={}
    for hint in (".node-version",".python-version",".nvmrc",".ruby-version"):
        f=root/hint
        if f.is_file() and not f.is_symlink() and f.stat().st_size<=100:
            import re
            version=f.read_text(errors="replace").strip()
            if re.fullmatch(r"v?[0-9]+(?:[.][0-9]+){0,2}",version):
                report["runtime_requirements"][hint]=version
    hints={v.lstrip("v").split(".")[0] for k,v in report["runtime_requirements"].items() if k in (".node-version",".nvmrc")}
    if len(hints)>1:report["warnings"].append("conflicting Node major versions")
    for marker,name in (("pnpm-lock.yaml","pnpm"),("package-lock.json","npm"),("yarn.lock","yarn")):
        if marker in lockfiles and not shutil.which(name):report["warnings"].append("missing package manager: "+name)
    if pkg.is_file() and not node_locks:report["warnings"].append("no known JS lockfile at root")
    report["health"]="review" if report["warnings"] else "no detected inventory issues"
    report["note"]="Executable lookup only. Verify tool identity and versions before use."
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
