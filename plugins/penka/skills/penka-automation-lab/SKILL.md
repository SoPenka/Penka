---
name: penka-automation-lab
description: "Design and test safe automation workflows with synthetic inputs."
---
# penka-automation-lab

Use penka-workflow-automation and platform-specific skills. Define trigger, transformations, side effects, ownership, failure recovery and expected output. Build synthetic fixtures for success, duplicate events, invalid inputs, timeouts and partial failure. Mock external actions where available. Validate credentials and mappings without exposing secrets. Enable or publish only with appropriate authorization after actual testing.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

[Manual n8n example](assets/n8n-manual-example.json) is inactive and uses synthetic data without external services. It was executed successfully on n8n 2.50.20 in an isolated prior test. Verify compatibility and execute independently in the current target version.

Use scripts/simulate.py for local JSON fixtures with events and linear require, set and fail steps. It reports duplicate IDs and outcomes without contacting services. This is a fixture simulator, not an n8n engine or a replacement for target-platform testing.
