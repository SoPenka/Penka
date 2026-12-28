---
name: penka-database
description: "Design SQL schemas, PostgreSQL, MySQL, Redis and migrations."
---
# Design SQL schemas, PostgreSQL, MySQL, Redis and migrations.

Establish keys, constraints, cardinality and access policy. Parameterize queries; inspect query plans before indexing. Use additive migrations, backup and rollback, verify counts and invariants. Test transaction isolation and concurrent writes; define cache invalidation and TTL.

Use only available tools and project-authorized actions. Preserve existing user data and changes. Report evidence, limitations and unrun tests.

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.

## Local database lab
For a trusted SQLite snapshot on SQLite 3.37+ use Python 3.10+ and scripts/lab.py. Before use verify owner approval, free disk, path isolation and private storage. Use a disposable staging copy. Reports include names and counts. Keep them private. Start with health and map. The scan covers ordinary tables, may be expensive, and skips virtual table details. Stop on timeout. Review quick_check and foreign_errors before suggesting changes. PK and leftmost FK index flags are candidates, not prescriptions.

```sh
python3 scripts/lab.py sample.sqlite health
python3 scripts/lab.py sample.sqlite map
python3 scripts/lab.py sample.sqlite plan notes owner
python3 scripts/lab.py sample.sqlite profile notes body
python3 scripts/lab.py sample.sqlite copy backup.sqlite
python3 scripts/lab.py backup.sqlite copy restored.sqlite
python3 scripts/lab.py sample.sqlite normalize notes body cleaned.sqlite
```

Profile counts missing, repeated and affected entries without emitting row values. Normalization trims, NFC normalizes, converts Arabic and Persian decimal digits to ASCII and Arabic kaf and yeh to Persian. Only use on explicitly selected human text fields after reviewing possible meaning changes. Never normalize tokens, hashes, secrets, dates or raw evidence. A new copy is mandatory. Triggers, reference keys and repeated normalized values block the operation. No automatic deletion or merging. Reopen the result and compare business totals and representative behavior before proposing a separate cutover. A verified copy tests structural consistency, not business equivalence.

For a new project start with penka-database-selector. Use penka-database-operations for versioning, performance, cost and recovery, penka-database-guardian for security, penka-database-modeling for design and reverse engineering. For engine specifics consult only the relevant local guide. For remote systems use a compatible authorized connector, otherwise request sanitized DDL and plans. Do not copy production data into demos.

For an approved PostgreSQL service use python scripts/metadata.py --postgres-service PROFILE with psycopg 3, a restricted reporting account and verified TLS. The script counts visible tables, foreign keys and candidate missing PKs in the current schema. Limited grants can hide constraints. Confirm with the owner before changing anything. For an existing trusted connection use metadata.relational(connection, 'mysql'), metadata.mongo(database) or metadata.redis(client). The latter adapters expect an already authenticated, time-bounded, read-only client with verified transport. Redis INFO covers the instance. Use only if this scope is permitted. Never paste connection secrets into prompts.

For synthetic connection tests see scripts/verify_connections.py. In an isolated SQL schema prepare a parent with integer primary key and a child with one foreign key and no primary key. Use a read-only transaction and expect counts of 2, 1, 1. In a separate MongoDB database prepare two ordinary collections and one extra secondary index. Expect 2 collections and 3 indexes including both default indexes. The adapter stops after 101 entries and refuses scopes above 100. For Redis only read memory information on an authorized instance and check that used_memory is positive. Do not initialize fixtures on live databases.
