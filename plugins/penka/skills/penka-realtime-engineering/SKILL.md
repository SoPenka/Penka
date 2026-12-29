---
name: penka-realtime-engineering
description: "Live updates for websites, native desktop and mobile apps, dashboards, software, inventory, jobs, collaboration, messaging, services and devices. ریل تایم، ریلتایم، بلادرنگ، لحظه‌ای، بدون رفرش، همگام‌سازی زنده"
---
# Build and verify live behavior
Identify the producer, authorized viewers, durable state, latency target, connection budget and maximum offline gap. Preserve the existing runtime. Prefer genuine push after commit for active clients. Avoid periodic full-page reloads. Identify polling explicitly when unavoidable. Measure commit to visible UI separately from transport. Hard real-time control with a mandatory deadline requires a suitable runtime and scheduling analysis.

## Pick the channel
| Workload | Start with | What to verify |
|---|---|---|
| Web dashboards, order status, notification inbox, job and AI progress | SSE + HTTP commands | Disable proxy buffering. Support resume IDs, heartbeats, disconnect cancellation and bounded queues. |
| Desktop, mobile foreground, collaborative forms, auctions and team tools | WebSocket over TLS, or existing Socket.IO, SignalR or gRPC streams | Test compatibility, access, acknowledgements, idempotency, reconnect and version conflicts. Socket.IO requires compatible peers. |
| Calls, screen sharing, game state | WebRTC media or DataChannel | Authenticated signaling, ICE and TURN relay, permissions, jitter, loss and device switches. Use separate reliable control and disposable telemetry. |
| Sensors and intermittently connected devices | MQTT | Per-device topic permissions, session expiry, last will, bounded retained state and duplicate handling. |
| Multiple backend workers, CDC and integrations | Transactional outbox plus Redis Streams, NATS JetStream or Kafka | Partition by aggregate. Commit consumer checkpoints after durable application. Reconcile redelivery, poison events and lag. |
| Mobile background or sleeping laptop | Platform notification as wakeup plus authenticated sync | Reconnect on foreground, resume cursor, handle lease expiry. No sensitive payload on lock screens. |

Choose channels per data class. Coalesce obsolete telemetry. Preserve business transitions and immutable audit events. Use server authority and compare-and-swap on inventory, assignment and payment. For concurrent editing choose a document protocol with conflict resolution. Treat presence and typing as expiring signals.

## Implementation
- Use [portable feed](scripts/feed.py) for a single-process reference with aiohttp 3.x and SQLite. Pass an async authorize(request) returning a trusted, stable scope or None. Validate the session, tenant, room, role and membership on each call. Every subscriber to one scope sees every event in that scope. Give different visibility sets different scopes. Supply the exact trusted browser origin. Never accept client-selected scope, URL credentials or client-defined event permissions.
- Mount Feed.application() behind authenticated HTTPS. Use feed.publish(scope, stable_request_key, topic, JSON_data) from trusted code on its event loop. Keys must be unique within a scope. The helper owns its event log transaction. When domain data lives elsewhere, persist an outbox with the domain mutation and republish under the same key until accepted. Configure retention, snapshot fallback and deletion obligations before production. A separate app process needs a shared wake-up mechanism. SQLite operations here are synchronous.
- Browser [client](scripts/client.mjs) uses same-origin WebSocket. Supply load, save, apply and status functions. On logout stop the subscriber, cancel app work, discard old views and namespace checkpoints by account and stream. Make apply idempotent since interruption before saving can repeat it. Show stale, offline and permission errors. Retry with jitter and cap queues.
- For native and service clients read [integration recipes](INTEGRATION.md). For full applications see [six starters](../penka-blueprint/assets/starter/README.md). For WebSocket specialization use [transport reference](../websocket-engineer/SKILL.md) when relevant.
- Separate command acceptance, commit, delivery, display and read receipts. Verify the last required stage with two independent sessions. Test an offline interval, duplicate command, concurrent edits, revocation, restart, slow consumer, authorization boundaries and load. Report observed counts, p50, p95, measurement endpoints and untested environments. Never infer exactly-once behavior from a transport or a live badge.

See [local checks](VALIDATION.md). Protocol references include [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events), [Socket.IO delivery](https://socket.io/docs/v4/delivery-guarantees/), [WebRTC](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API) and [WebSocket security](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html).

## Offline and collaborative software
For live desktop, web, mobile or service work, use the [collaboration lab](lab/README.md) for executable examples. Start with lab/choose.py to match workload and platform. Use server-validated revision checks for structured business fields, explicit conflict review, a persistent per-actor operation queue, and ordered deltas. Use lab/merge.mjs for authorized shared text. Test reconnect, role loss during a write, duplicate commands and multi-tab state. Keep server state authoritative. Confirm external push and hardware support separately. Do not imply installing a guide deploys the runtime into a project.
