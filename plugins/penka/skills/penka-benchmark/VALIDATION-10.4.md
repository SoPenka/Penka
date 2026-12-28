# Penka 10.4.0 • Local verification

2026-12-28 · The public package retains 270 entrypoints. No hosted account, deployment or new upstream dependency was required.

| Area | Result and boundary |
|---|---|
| Routing | Reproduced duplicate database results in 10.3.0. The updated rule and stable deduplication prevent simultaneous selection and deferral. Design and security now reserve a slot within the mode limit. Byte limits are soft and count UTF-8 guide text only. |
| Health | Checked 270 headers, direct sibling skill links, router references, Python syntax and identical bodies. One pair of duplicated bodies now shares acceptance criteria through a link. Semantic conflicts and upstream freshness require separate review. |
| Regression | 40 Python tests passed across router, project discovery, release gates and demo applications. |
| UI Lab | 8 styles × 4 widths (320, 360, 768, 1440) × 2 directions × 2 themes. Chromium checked page width, card collisions and exported style selection. CSS download verified. No claim about every website or browser. |
| Local notes | Approved synthetic feedback appended to a disposable file. A sensitive keyword was rejected. Filters cannot replace a privacy review. |
| Load smoke | 40 successful GETs against a disposable loopback fixture. A separate 503 fixture produced 40 correctly reported failures. No production capacity claim. |

## Repeat after updates

Run from the skills directory with a trusted checkout, Python 3.10+, PyYAML and the starter dependencies. Run node with Playwright and Chromium installed.

```sh
python -B penka-skill-validator/scripts/health.py --test --previous OLD.zip --current NEW.zip
python -B penka-modes/scripts/plan.py "security database migration" --bytes 12000
node penka-ui-lab/scripts/matrix.cjs
```

Use absolute archive paths. Check the generated file list and review failures before publishing. The commands run locally when invoked. They do not install background jobs. For rollback, retain the previous verified public ZIP and extract it to a new clean location. Re-run the version-specific tests and switch the local installation back. Do not overlay a newer tree or assume a local rollback changes hosted installations.
