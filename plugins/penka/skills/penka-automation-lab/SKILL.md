---
name: penka-automation-lab
description: "Design and test safe automation workflows with synthetic inputs."
---
# penka-automation-lab

Use penka-workflow-automation and platform-specific skills. Define trigger, transformations, side effects, ownership, failure recovery and expected output. Build synthetic fixtures for success, duplicate events, invalid inputs, timeouts and partial failure. Mock external actions where available. Validate credentials and mappings without exposing secrets. Enable or publish only with appropriate authorization after actual testing.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

[Manual n8n example](assets/n8n-manual-example.json) is inactive and uses synthetic data without external services. It was executed successfully on n8n 2.50.20 in an isolated prior test. Verify compatibility and execute independently in the current target version.

Use scripts/simulate.py for local JSON fixtures with events and linear require, set and fail steps. It reports duplicate IDs and outcomes without contacting services. This is a fixture simulator, not an n8n engine or a replacement for target-platform testing.

Review expressions then run python3 scripts/validate.py assets/*.json for the inactive linear manual-trigger and Set subset. This structural check cannot certify safe expressions or platform compatibility. Import order.json and support.json separately in a disposable n8n instance. Expect total 375 and priority urgent respectively. Repeat with wait 120 for normal. Never enable live credentials during fixture tests. Run python3 scripts/simulate.py assets/events.fixture and verify success, duplicate and failed outcomes before integrating.

Simulate assets/retry.fixture for bounded exponential delays, exhaustion to a dead letter and duplicate suppression. No actual sleeps or network sends. Review quarantined payloads before replay with the same idempotency key.
