---
name: penka-database-selector
description: "Explain databases, compare engines and choose storage. دیتابیس چیست و کدام پایگاه داده مناسب پروژه است؟"
---

# Storage decisions
A database is organized persistent information. A DBMS manages concurrent access, integrity, queries and recovery. A schema defines shapes and rules. Demonstrate with customers and orders: a customer identifier is unique, orders reference a customer, a transaction keeps order and stock consistent, an index speeds a chosen lookup at a write cost. For beginners show one example row per entity, a join, and the effect of deleting a referenced customer.

Collect top reads and writes, peak concurrency, offline needs, consistency, geography, retention, team operations, budget and acceptable data loss/downtime. Rank two candidates against measured workload and name a disqualifier for each. Prefer one primary store when sufficient.

| Need | Candidates | Decision test |
|---|---|---|
| Local embedded | SQLite, Turso, IndexedDB for browser state | concurrent writes, sync conflicts, offline restore |
| Transactional joins | PostgreSQL, MySQL, MariaDB, Oracle, SQL Server | constraints, locking and hosting support |
| Managed SQL | Supabase, Neon, PlanetScale | connection limits, region, export and restore |
| Documents | MongoDB, CouchDB, Firestore in Firebase | bounded aggregate size and cross-document writes |
| Hot state | Redis, Valkey, Memcached | cold misses, eviction, stale reads and fallback |
| Traversals | Neo4j, ArangoDB | multi-hop relationship latency vs joins |
| Time series | TimescaleDB, InfluxDB | retention, late events, downsampling |
| Analytics | DuckDB, ClickHouse, BigQuery, Snowflake | scan cost, concurrency, refresh delay |
| Distributed writes | Cassandra, DynamoDB, CockroachDB | partition skew, consistency, failover |
| Text search | OpenSearch, Elasticsearch, Meilisearch | relevance and index rebuild time |
| Vectors | pgvector, Qdrant, Pinecone, Milvus, Weaviate | tenant filtering, recall, latency, cost |

For RAG record embedding model version, dimensions, distance metric, tenant ID, document ID and chunk hash. Test retrieval against a small labeled set with recall at k and empty-result cases. Apply permission filters before returning candidates. Verify delete propagation and isolate re-embedding in a new index until verified.
