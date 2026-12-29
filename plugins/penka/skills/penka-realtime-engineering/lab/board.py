"""Loopback collaboration lab. Launch only with synthetic data."""
import argparse,asyncio,contextlib,hashlib,json,os,re,secrets,sqlite3,time
from pathlib import Path
from aiohttp import web,WSMsgType

def digest(s):return hashlib.sha256(s.encode()).hexdigest()

class Board:
    def __init__(self,path,keys,port):
        self.origin=f'http://127.0.0.1:{port}'
        self.keys={digest(v):k for k,v in keys.items()}
        self.cookie='penka_lab_'+str(port)
        self.db=sqlite3.connect(path,timeout=2)
        self.db.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS meta(id TEXT);
        INSERT INTO meta SELECT lower(hex(randomblob(16))) WHERE NOT EXISTS(SELECT 1 FROM meta);
        CREATE TABLE IF NOT EXISTS roles(actor TEXT PRIMARY KEY,role TEXT);
        CREATE TABLE IF NOT EXISTS presence(client TEXT PRIMARY KEY,actor TEXT,cell TEXT,expires REAL);
        CREATE TABLE IF NOT EXISTS cells(cell TEXT PRIMARY KEY,value TEXT,rev INTEGER,actor TEXT,op TEXT);
        CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY AUTOINCREMENT,cell TEXT,value TEXT,rev INTEGER,actor TEXT,op TEXT,UNIQUE(actor,op));
        CREATE TRIGGER IF NOT EXISTS created AFTER INSERT ON cells BEGIN
          INSERT INTO events(cell,value,rev,actor,op) VALUES(new.cell,new.value,new.rev,new.actor,new.op);
        END;
        CREATE TRIGGER IF NOT EXISTS changed AFTER UPDATE ON cells BEGIN
          INSERT INTO events(cell,value,rev,actor,op) VALUES(new.cell,new.value,new.rev,new.actor,new.op);
        END;
        CREATE TRIGGER IF NOT EXISTS check_rev BEFORE UPDATE ON cells WHEN new.rev!=old.rev+1 OR new.cell!=old.cell BEGIN
          SELECT RAISE(ABORT,'invalid revision');
        END;
        """)
        with self.db:
            for name in keys:self.db.execute("INSERT OR IGNORE INTO roles VALUES(?,'write')",(name,))
        self.identity=self.one('SELECT id FROM meta')[0]
        self.listeners=set()
        self.conflicts=0
        self.failures=0
        self.sent=0
        self.peak=0
        self.bad={}
    def one(self,q,args=()):return self.db.execute(q,args).fetchone()
    def notify(self):
        for event in self.listeners:event.set()
    async def watch(self,app):
        async def watch_db():
            last=None
            while True:
                version=self.one('PRAGMA data_version')[0]
                if version!=last:self.notify()
                last=version
                await asyncio.sleep(.075)
        task=asyncio.create_task(watch_db())
        yield
        task.cancel()
        with contextlib.suppress(asyncio.CancelledError):await task
        self.db.close()
    def role(self,user):
        row=self.one('SELECT role FROM roles WHERE actor=?',(user,))
        return row[0] if row else 'off'
    def set_role(self,user,role):
        if user=='owner' or user not in self.keys.values() or role not in ('read','write','off'):raise web.HTTPBadRequest()
        with self.db:
            self.db.execute('UPDATE roles SET role=? WHERE actor=?',(role,user))
            if role=='off':self.db.execute('DELETE FROM presence WHERE actor=?',(user,))
        self.notify()
    def mutate(self,user,data):
        cell,value,rev,op=[data.get(k) for k in ('cell','value','base','op')]
        if not (isinstance(cell,str) and re.fullmatch('[A-D][1-8]',cell) and isinstance(value,str) and len(value)<=256
                and type(rev) is int and 0<=rev<2**53 and isinstance(op,str) and re.fullmatch('[a-zA-Z0-9_-]{16,80}',op)):
            raise web.HTTPBadRequest()
        try:value.encode()
        except UnicodeError:raise web.HTTPBadRequest()
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            if self.role(user)!='write':raise web.HTTPForbidden()
            old=self.one('SELECT cell,value,rev,seq FROM events WHERE actor=? AND op=?',(user,op))
            if old:
                if old[:3]!=(cell,value,rev+1):raise web.HTTPConflict()
                return dict(seq=old[3],rev=old[2],duplicate=True)
            row=self.one('SELECT value,rev FROM cells WHERE cell=?',(cell,)) or ('',0)
            if row[1]!=rev:
                self.conflicts+=1
                return dict(conflict=True,value=row[0],rev=row[1])
            self.db.execute('''INSERT INTO cells VALUES(?,?,?,?,?) ON CONFLICT(cell)
              DO UPDATE SET value=excluded.value,rev=excluded.rev,actor=excluded.actor,op=excluded.op''',(cell,value,rev+1,user,op))
            seq=self.one('SELECT seq FROM events WHERE actor=? AND op=?',(user,op))[0]
        self.notify()
        return dict(seq=seq,rev=rev+1)
    def rebuild(self,until):
        state={}
        for k,v,r in self.db.execute('SELECT cell,value,rev FROM events WHERE seq<=? ORDER BY seq',(until,)):
            state[k]=[v,r]
        return state
    def user(self,r):
        key=r.cookies.get(self.cookie,'')
        name=self.keys.get(digest(key))
        if not name or self.role(name)=='off':raise web.HTTPUnauthorized()
        return name
    async def api(self,r):
        if r.host!=self.origin[7:]:raise web.HTTPForbidden()
        action=r.match_info['name']
        if r.method=='POST':
            if r.headers.get('Origin')!=self.origin or r.content_type!='application/json':raise web.HTTPForbidden()
            try:data=await r.json()
            except (ValueError,UnicodeError):raise web.HTTPBadRequest()
            if not isinstance(data,dict):raise web.HTTPBadRequest()
            if action=='login':
                now=time.monotonic()
                if self.bad.get('until',0)>now:raise web.HTTPTooManyRequests()
                key=data.get('key')
                if not isinstance(key,str) or not re.fullmatch('[A-Za-z0-9_-]{32,100}',key) or digest(key) not in self.keys:
                    self.bad['count']=self.bad.get('count',0)+1
                    if self.bad['count']>=8:self.bad=dict(until=now+15)
                    raise web.HTTPUnauthorized()
                res=web.json_response(dict(ok=True))
                res.set_cookie(self.cookie,key,httponly=True,samesite='Strict',max_age=3600)
                return res
            user=self.user(r)
            if data.get('scope')!=self.identity+'.'+user:raise web.HTTPForbidden()
            if action=='edit':
                result=self.mutate(user,data)
                return web.json_response(result,status=409 if result.get('conflict') else 200)
            if action=='role' and user=='owner':self.set_role(data.get('actor'),data.get('role'))
            elif action=='presence':
                cell=data.get('cell','')
                client=data.get('client','')
                if not isinstance(cell,str) or not re.fullmatch('[A-D][1-8]|',cell) or not isinstance(client,str) or not re.fullmatch('[a-z0-9-]{36}',client):raise web.HTTPBadRequest()
                now=time.time()
                with self.db:
                    self.db.execute('DELETE FROM presence WHERE expires<=?',(now,))
                    if not self.one('SELECT 1 FROM presence WHERE client=?',(user+client,)) and self.one('SELECT count(*) FROM presence WHERE actor=?',(user,))[0]>=16:raise web.HTTPTooManyRequests()
                    self.db.execute('INSERT OR REPLACE INTO presence VALUES(?,?,?,?)',(user+client,user,cell,now+15))
                self.notify()
            else:raise web.HTTPForbidden()
            return web.json_response(dict(ok=True))
        user=self.user(r)
        if action=='state':
            with self.db:
                self.db.execute('BEGIN')
                cells={k:[v,n] for k,v,n in self.db.execute('SELECT cell,value,rev FROM cells')}
                seq=self.one('SELECT coalesce(max(seq),0) FROM events')[0]
                return web.json_response(dict(user=user,scope=self.identity+'.'+user,role=self.role(user),cells=cells,seq=seq))
        if action=='metrics' and user=='owner':
            return web.json_response(dict(active=len(self.listeners),peak=self.peak,frames=self.sent,conflicts=self.conflicts,errors=self.failures,
                changes=dict(self.db.execute('SELECT actor,count(*) FROM events GROUP BY actor'))))
        if action=='history':
            raw=r.query.get('at','')
            if not re.fullmatch('[0-9]{1,16}',raw):raise web.HTTPBadRequest()
            return web.json_response(self.rebuild(int(raw)))
        if action in ('ws','events'):return await self.subscribe(r,user,action=='ws')
        raise web.HTTPNotFound()
    async def subscribe(self,r,user,ws):
        raw=r.headers.get('Last-Event-ID',r.query.get('after','0'))
        if not re.fullmatch('[0-9]{1,16}',raw):raise web.HTTPBadRequest()
        if r.headers.get('Origin',None if ws else self.origin)!=self.origin:raise web.HTTPForbidden()
        if len(self.listeners)>=1200:raise web.HTTPServiceUnavailable()
        cursor=int(raw)
        out=web.WebSocketResponse(heartbeat=15,max_msg_size=256,compress=False) if ws else web.StreamResponse(headers={'Content-Type':'text/event-stream','Cache-Control':'no-store','X-Accel-Buffering':'no'})
        wake=asyncio.Event()
        self.listeners.add(wake)
        self.peak=max(self.peak,len(self.listeners))
        reader=None
        async def watch():
            try:
                async for msg in out:
                    if msg.type in (WSMsgType.TEXT,WSMsgType.BINARY):break
            finally:wake.set()
        try:
            await out.prepare(r)
            if ws:reader=asyncio.create_task(watch())
            previous=None
            expires=time.monotonic()+3600
            while True:
                wake.clear()
                if reader and reader.done():break
                role=self.role(user)
                if role=='off' or time.monotonic()>expires:
                    if ws:await out.close(code=1008)
                    break
                rows=self.db.execute('SELECT seq,cell,value,rev,actor FROM events WHERE seq>? ORDER BY seq LIMIT 64',(cursor,)).fetchall()
                peers=self.db.execute('SELECT DISTINCT actor,cell FROM presence WHERE expires>? ORDER BY actor,cell',(time.time(),)).fetchall()
                snapshot=(role,peers)
                if rows or snapshot!=previous:
                    previous=snapshot
                    if rows:cursor=rows[-1][0]
                    msg=json.dumps(dict(role=role,peers=peers,events=rows),separators=(',',':'))
                    op=out.send_str(msg) if ws else out.write(('id: '+str(cursor)+'\ndata: '+msg+'\n\n').encode())
                    await asyncio.wait_for(op,5)
                    self.sent+=1
                if len(rows)==64:continue
                try:await asyncio.wait_for(wake.wait(),5)
                except asyncio.TimeoutError:
                    if not ws:await asyncio.wait_for(out.write(b': ping\n\n'),5)
        except (ConnectionError,asyncio.TimeoutError):self.failures+=1
        finally:
            self.listeners.discard(wake)
            if reader:
                reader.cancel()
                with contextlib.suppress(asyncio.CancelledError,ConnectionError):await reader
        return out
    def app(self):
        app=web.Application(client_max_size=4096)
        app.cleanup_ctx.append(self.watch)
        app.router.add_get('/api/{name}',self.api,allow_head=False)
        app.router.add_post('/api/{name}',self.api)
        async def asset(r):
            if r.host!=self.origin[7:]:raise web.HTTPForbidden()
            return web.FileResponse(Path(__file__).with_name(r.path[1:] or 'index.html'),headers={'Cache-Control':'no-store','Content-Security-Policy':"default-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; connect-src 'self' ws://127.0.0.1:"+self.origin.rsplit(':',1)[1]})
        for url in ('/','/client.js','/queue.js','/worker.js'):app.router.add_get(url,asset)
        return app

if __name__=='__main__':
    os.umask(0o077)
    parser=argparse.ArgumentParser()
    parser.add_argument('--port',type=int,default=8790)
    parser.add_argument('--db',required=True)
    args=parser.parse_args()
    keys={u:secrets.token_urlsafe(32) for u in ('owner','editor')}
    if not os.isatty(1):raise SystemExit('Run in a private interactive terminal')
    board=Board(args.db,keys,args.port)
    print('Private test codes, do not share or log',keys)
    web.run_app(board.app(),host='127.0.0.1',port=args.port,access_log=None)
