# Penka 10.6 • Live collaboration lab

Run in a private local terminal. Use disposable data only. Python 3.12 and aiohttp 3.14 were used for this example. Create a fresh private directory for the database outside the plugin and version control.

~~~sh
python board.py --db /absolute/private/path/demo.sqlite
~~~

Open http://127.0.0.1:8790 in two different browser profiles, using the owner and editor codes printed to that terminal. Use a second tab of the same profile to share a login. Leave a field to commit. A yellow cell has an outstanding local edit. A green edge marks a peer's selection. Turn off networking in one tab, edit the same cell in both sessions, reconnect and choose which value to keep. Enter a revision to reconstruct an older board without changing the present one. The owner can monitor activity and set editor access to write, read or off.

## Reuse in apps
- Run python choose.py collaboration desktop or python choose.py dashboard web. Adapt the recommendation to the existing stack. The live board prefers WebSocket and alternates to SSE on connection failure. Both use the same HTTP write contract and stream only changed fields. A fresh snapshot and its sequence are read together. A heartbeat refreshes presence every six seconds and entries expire after fifteen. Stream notifications carry effective permissions.
- Use this revision check for stock counts, forms, schedules, ticket states and cells. Submit the last read revision and a stable operation ID. The server verifies write access inside a transaction, rejects stale writes and deduplicates retries. Triggered insert and update events are committed with their data. Represent cleared values with an empty string. Direct deletes and arbitrary schema changes are outside the contract. Replay only on the owning board. Separate event logs and access policies for unrelated teams.
- Free text has a separate Yjs example in merge.mjs. Use it with Yjs 13.6.33 in a project that already authorizes access to each document. Exchange state vectors on reconnect, cap update size and validate identity before merging. This example does not automatically merge financial amounts or entire spreadsheets.
- IndexedDB persists pending edits per board and actor. The UI shows pending values immediately. A cell with a pending edit stays locked until confirmation or conflict review. A failed network attempt schedules a retry. The worker attempts Background Sync where supported. Reopening the app requires connectivity. Do not retain sensitive data in this demo profile. Clear the browser's site data after the exercise.
- The worker accepts push events and displays generic notices. A production sender, subscription registration, consent, revocation and delivery provider must be integrated separately. Mobile background execution depends on the platform. For screen sharing call shareDisplay(sender) from a user click with a negotiated video sender and expose its returned stop function in the UI. Do not auto-request camera, microphone or screen permission.
- The loopback server uses process-local demo credentials and one shared board. Stop the process to invalidate its startup keys. The codes are valid throughout that process lifetime. No public hosting, real accounts, sensitive data, long-term storage guarantees or tenant isolation are implied. Production requires normal authentication, TLS, per-tenant authorization, retention and monitoring. Keep private data out of events and logs.
- Same-process writes wake subscribers immediately. A lightweight SQLite data_version check every 75 ms detects commits on other processes on the same host. For separate machines use a transactional outbox and a durable broker. Do not place SQLite WAL on a shared network drive. The metrics panel counts active connections and errors locally. Change totals span the shared database.

## Reproduce the local checks

From this directory use python -m unittest test_board, python check_ui.py and python check_worker.py. The browser tests require Playwright with Chromium or PENKA_CHROMIUM pointing to a compatible binary. Run python scale.py 100 before python scale.py 1000 on an isolated machine with enough file descriptors. Both start their own loopback targets. Use node merge_test.mjs with Yjs, python media.py with aiortc 1.18 and aioice 0.15.1, and python check_capture.py for synthetic display testing.

## Evidence • 2026-12-29

- 43 existing Python tests and 6 new lab unit tests passed. Browser checks covered two identities, three tabs, WebSocket and SSE, peer selection, pending edits after reconnection and reload, a same-cell conflict, explicit resolution, historical reconstruction and role downgrade, restoration and revocation.
- Two local processes sharing one SQLite database delivered one event to 1,000 of 1,000 WebSocket connections. Median 204.92 ms, p95 256.83 ms and maximum 261.58 ms from before submission through client receipt. This was a single fan-out run with one subscriber identity. No sustained throughput, internet latency or native-device inference.
- Yjs merged two independently edited copies of Persian text and survived a duplicate update and restore. The worker test dispatched synthetic sync and push events. A queued edit reached the server. Chromium denied native notifications, so the notification call used a test double. No external push delivery was attempted.
- Local WebRTC received eight silent audio frames and eight synthetic video frames with loopback discovery fixed for the test. A canvas replaced a display picker to verify track switching and cleanup. No personal screen, hardware, TURN or live remote call was tested.

References include [Yjs updates](https://docs.yjs.dev/api/document-updates), [Background Sync](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API) and [Push API](https://developer.mozilla.org/en-US/docs/Web/API/Push_API).
