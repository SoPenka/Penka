"""Single event-loop reference feed for web, desktop, mobile and service clients.
Inject a trusted server-side authorizer. Never take scope from the request body.
"""
import asyncio,contextlib,json,re,sqlite3
from aiohttp import web,WSMsgType

class Feed:
    def __init__(self,path,authorize,origin):
        self.db=sqlite3.connect(path)
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS changes(
          seq INTEGER PRIMARY KEY AUTOINCREMENT, scope TEXT NOT NULL,
          request TEXT NOT NULL, topic TEXT NOT NULL, payload TEXT NOT NULL,
          UNIQUE(scope,request));
        CREATE INDEX IF NOT EXISTS feed_scope ON changes(scope,seq);
        """)
        self.authorize=authorize
        self.origin=origin
        self.waiters={}

    def publish(self,scope,key,topic,payload):
        """Trusted producer only. Invoke on the owning loop after the domain commit."""
        if not scope or not re.fullmatch('[a-z0-9._-]{1,80}',topic) or not 1<=len(key)<=128:
            raise ValueError('scope, key and topic required')
        body=json.dumps(payload,allow_nan=False,sort_keys=True,separators=(',',':'))
        if len(body)>16384:raise ValueError('oversize')
        with self.db:
            row=self.db.execute('select seq,topic,payload from changes where scope=? and request=?',(scope,key)).fetchone()
            if row:
                if row[1:]!=(topic,body):raise ValueError('key conflict')
                return str(row[0])
            seq=self.db.execute('insert into changes(scope,request,topic,payload) values(?,?,?,?)',
                                (scope,key,topic,body)).lastrowid
        for waiter in self.waiters.get(scope,()):waiter.set()
        return str(seq)

    async def stream(self,req):
        if req.headers.get('Origin',self.origin)!=self.origin:raise web.HTTPForbidden()
        scope=await self.authorize(req)
        if not scope:raise web.HTTPUnauthorized()
        if 'Cookie' in req.headers and 'Origin' not in req.headers and req.path=='/ws':
            raise web.HTTPForbidden()
        raw=req.headers.get('Last-Event-ID',req.query.get('after','0'))
        if not re.fullmatch('[0-9]{1,18}',raw):raise web.HTTPBadRequest()
        cursor=int(raw)
        ws=req.path=='/ws'
        if ws:out=web.WebSocketResponse(heartbeat=15,max_msg_size=1024,compress=False)
        else:out=web.StreamResponse(headers={'Content-Type':'text/event-stream','Cache-Control':'no-store','X-Accel-Buffering':'no'})
        if sum(map(len,self.waiters.values()))>=128:raise web.HTTPServiceUnavailable()
        ready=asyncio.Event()
        self.waiters.setdefault(scope,set()).add(ready)
        async def watch():
            async for msg in out:
                if msg.type in (WSMsgType.TEXT,WSMsgType.BINARY):break
            ready.set()
        reader=None
        try:
            await out.prepare(req)
            if ws:reader=asyncio.create_task(watch())
            while True:
                ready.clear()
                if reader and reader.done():break
                if scope!=await self.authorize(req):
                    if ws:await out.close(code=1008)
                    break
                rows=self.db.execute('SELECT seq,topic,payload FROM changes WHERE scope=? AND seq>? ORDER BY seq LIMIT 32',
                                     (scope,cursor)).fetchall()
                for seq,topic,body in rows:
                    if scope!=await self.authorize(req):return out
                    data=json.dumps(dict(id=str(seq),topic=topic,data=json.loads(body)),separators=(',',':'))
                    op=out.send_str(data) if ws else out.write(('id: '+str(seq)+'\ndata: '+data+'\n\n').encode())
                    await asyncio.wait_for(op,5)
                    cursor=seq
                if rows:
                    await asyncio.sleep(0)
                    continue
                try:await asyncio.wait_for(ready.wait(),10)
                except asyncio.TimeoutError:
                    if not ws:await asyncio.wait_for(out.write(b': keepalive\n\n'),5)
        except (ConnectionError,asyncio.TimeoutError):pass
        finally:
            self.waiters[scope].discard(ready)
            if not self.waiters[scope]:del self.waiters[scope]
            if reader:
                reader.cancel()
                with contextlib.suppress(asyncio.CancelledError,ConnectionError):await reader
        return out

    def application(self):
        app=web.Application()
        app.router.add_get('/ws',self.stream,allow_head=False)
        app.router.add_get('/events',self.stream,allow_head=False)
        return app
