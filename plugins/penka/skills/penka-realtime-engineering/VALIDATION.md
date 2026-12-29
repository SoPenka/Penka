# Penka 10.5.0 • Local evidence

2026-12-29. Synthetic data only. Run these commands from this directory. Use Python 3.12 with websockets 16 and aiohttp 3.14, Playwright with Chromium, or the optional aiortc 1.18 with aioice 0.15.1 for the peer check.

| Command | Observation |
|---|---|
| python scripts/test_feed.py | WebSocket and SSE delivered an inventory event and replayed 70 ordered job events after reopening SQLite. Scope separation, duplicate key, wrong origin, revocation and invalid cursor checked. |
| node scripts/client_test.mjs | Mock socket verified queue order, cursor deduplication and same-origin constraint. |
| python scripts/apps.py | Chromium, two sessions per app. Stock, deal stage, course state, candidate stage, admin status and member toggle changed across sessions. |
| python scripts/browser.py | Three browser contexts and two accounts. Checked WebSocket, SSE, a forced disconnection, recovery and logout. Set PENKA_CHROMIUM when using a custom browser binary. |
| python scripts/measure.py | 8 WebSocket connections × 24 sequential writes. All 192 authenticated reply reads matched. Median 33.53 ms, p95 57.68 ms, max 118.24 ms. Timing starts before HTTP POST and ends after reading the matching reply on loopback. Browser paint and WAN latency excluded. |
| python scripts/peer.py --loopback | Real local WebRTC data channel echoed 20 messages. Only network interface discovery was replaced with a fixed loopback address. Chromium did not complete ICE gathering in the separate peer.html experiment. |
| python -m unittest discover -s ../penka-blueprint/assets/starter | Checks include SSE updates across six apps, 103 ordered replies, deletion followed by new events, authentication and revocation. |

The browser WebRTC experiment in assets/peer.html uses two peers in one browser without external signaling or relay. Native device builds, WAN, TURN, media calls, MQTT, gRPC, enterprise brokers and clustered deployments were not exercised. Starter streams send change hints then read scoped snapshots. The standalone feed also carries durable JSON events. Neither sample provides hard scheduling deadlines or production capacity guarantees.
