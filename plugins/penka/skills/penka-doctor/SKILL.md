---
name: penka-doctor
description: "Inspect project structure, installed tools and environment health with a read-only bounded diagnostic. تشخیص ساختار پروژه و ابزارها"
---
# Project diagnosis

Run `python3 scripts/doctor.py /absolute/project/path` from this skill directory. It only inspects root manifests, executable availability and Git status counts. It does not execute project scripts, enumerate user data or check a live deployment. A detected executable may be broken, incompatible or lack credentials. For the actual task inspect configuration, versions, test commands and host capabilities, then run authorized checks. Explain evidence, untested paths and next actions in the user's language. For monorepos select the actual application root. Keep secrets out of reports.

Review health, nested workspaces (depth four, 500 folders) and warnings. Resolve tool versions independently.
