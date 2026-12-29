# Portable feed contract

One authorized scope per subscription. Keep a separate cursor for each environment, principal and scope. Data is JSON. GET /events streams SSE with id and data. A reconnect uses Last-Event-ID. GET /ws upgrades to WebSocket and accepts ?after=ID. Use string IDs, compare numerically and allow gaps when other scopes consume sequence numbers. Each message contains id, topic and data. Only the producer writes. Send user commands via the app's validated HTTP endpoint and supply a stable operation ID on retries.

## Browser
Serve client.mjs on your own origin. Build a separate view per account. The following in-memory example replays from zero after a reload.

~~~js
import {subscribe} from './client.mjs';
let checkpoint='0';
const stop=subscribe({
  url:'/ws',load:()=>checkpoint,save:id=>{checkpoint=id},
  apply:({topic,data})=>{
    if(topic==='inventory.changed')document.querySelector('#stock').textContent=String(data.qty);
    if(topic==='job.progress')document.querySelector('progress').value=data.value;
  },
  status:s=>document.querySelector('#connection').textContent=s
});
window.addEventListener('pagehide',stop,{once:true});
~~~

On restored pages reinitialize at pageshow. Native EventSource reconnects automatically, but a last received ID may precede successful application processing. Use an application checkpoint when acknowledgement matters.

## Desktop / mobile / services
- .NET desktop can use ClientWebSocket, Kotlin can use OkHttp, Swift can use URLSessionWebSocketTask and Flutter can use WebSocketChannel. Use WSS, normal certificate verification, an authorized session and a bounded message queue. Supply a short-lived access header for native clients if the server supports one. Browser WebSocket uses the same-origin session.
- Load a local snapshot with a high-water cursor from one consistent transaction. Connect with after set to that cursor. On each event atomically update local state and its checkpoint. On duplicate skip work. On schema mismatch or a cursor outside retention reconcile a new snapshot. The included feed retains its history and starts at zero. Snapshot generation and retention belong to the host app.
- Apply list changes on the UI thread, preserve focused edits and flag conflicts. For background suspension close the channel and resume on wake. Use platform push only as a hint. For organizational status changes, revoke subscriptions on role change and clear cached views before reauthenticating.
- On backends consume a durable queue in a worker. For a dashboard publish absolute totals by version. For payments store an idempotency receipt first. For automation report queued, running, retrying and terminal states. Avoid emitting credentials, raw stack traces or personal data in events.
- For scale run a broker-backed dispatcher on each gateway. Bound per-subscriber backlog and drop obsolete telemetry only. Disconnect overloaded durable subscribers so they can replay from a checkpoint. Monitor oldest pending event, active clients, reconnect rate, dropped messages, per-scope backlog and event-loop delay.
