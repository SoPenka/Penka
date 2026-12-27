---
name: penka-mcp-docker
description: Use for docker tasks in software projects.
---
# Docker
Inspect container status and logs; use isolated test environment; never mount secrets or privileged sockets unnecessarily.
Record actual evidence and limitations. Discover available tools before execution; do not claim unavailable checks passed.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

## Practical checks
Inspect the project Dockerfile, compose configuration, image provenance and container state. Build and run only project-relevant services with bounded ports and storage. Avoid exposing secrets, privileged containers or host volumes unnecessarily. Distinguish an unavailable daemon from a successful build, and report any services started or stopped.
