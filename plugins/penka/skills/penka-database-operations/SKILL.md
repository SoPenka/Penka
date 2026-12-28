---
name: penka-database-operations
description: "Index review, transaction correctness, database scaling, monitoring, costs, backups and migrations. کارایی و بازیابی"
---

# Operating playbook
- Baseline a representative workload with dataset size, concurrency, read/write mix, throughput, p50/p95/p99, errors, lock waits, pool saturation, replication lag, disk, CPU and cache hit rates. Separate cold and warm runs. Use staging and synthetic fixtures, agreed limits and a stop threshold. Never infer unused tables or indexes from a short sample.
- Inspect plans before executing workloads. A scan on a small table may be correct. Compare estimated cardinality to fixture results. Test equality columns before the leading range and sort key. Check write amplification and storage after adding an index. Prefer keyset pagination with a unique tie breaker for deep pages. Review partial predicates, sort order and collation before calling indexes redundant.
- Guard inventory decrements with stock >= requested in one conditional update. Check affected rows. Keep ledger insert and decrement in one transaction. Rehearse simultaneous requests for the last unit. Retry only known transient failures with bounded backoff and stable idempotency keys. Validate duplicate request replay and recovery after a disconnected response.
- Version migrations with immutable IDs and checksums. Expand nullable structures first, dual-write when needed, backfill bounded stable-key batches with checkpoints. Verify counts, null rates, uniqueness, totals and actual application reads. Switch traffic gradually. Keep old paths until rollback window closes. Contract separately after approval.
- Set RPO and RTO. Restore a verified backup to a separate destination, replay logs only to the intended point, run integrity and application checks, record elapsed time and last recovered transaction. Never overwrite the source during a drill.
- Estimate monthly cost from provisioned hours, storage growth, operations, backup retention, replicas and egress using verified prices. Tune queries and connection limits before introducing read replicas or partitioning. Model stale reads, hotspots and failover impact. Deliver measured before/after evidence and an explicit rollback condition.
