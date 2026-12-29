"""Small local-only SQLite CRUD demonstrations. Not for production."""
import argparse
import live
import guard
import passkeys
import flows
import team
import hashlib
import hmac
import json
import os
import secrets
import sqlite3
import time
from pathlib import Path
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SCHEMAS = {
    "store": ("name", "price", "stock"),
    "crm": ("name", "email", "stage"),
    "lms": ("title", "instructor", "status"),
    "ats": ("name", "role", "stage"),
    "chat": ("conversation", "sender", "message"),
    "admin": ("title", "owner", "status"),
}

def init_db(path, password):
    if not 12<=len(password)<=256:
        raise ValueError("PENKA_STARTER_PASSWORD must contain at least 12 characters")
    with sqlite3.connect(path) as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY,owner INTEGER,kind TEXT,record INTEGER,event TEXT,created TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE INDEX IF NOT EXISTS timeline ON history(owner,kind,record,id);
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, username TEXT UNIQUE, salt BLOB NOT NULL, digest BLOB NOT NULL);
        CREATE TABLE IF NOT EXISTS records(id INTEGER PRIMARY KEY, kind TEXT NOT NULL, owner INTEGER NOT NULL, body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS sessions(token BLOB PRIMARY KEY, owner INTEGER NOT NULL, csrf TEXT NOT NULL, expires INTEGER NOT NULL);
        """)
        team.install(con)
        passkeys.install(con)
        if not con.execute("SELECT id FROM users WHERE username=?", ("admin",)).fetchone():
            salt = secrets.token_bytes(16)
            digest = guard.password_hash(password,salt)
            con.execute("INSERT INTO users(username,salt,digest) VALUES(?,?,?)", ("admin", salt, digest))

        con.commit()
        guard.migrate(con)

def handler(path, kind, *, tls_port=None, proxy_token=None):
    secure=tls_port is not None
    if secure and not proxy_token:raise ValueError('missing staging proxy token')
    trusted='https://localhost:'+str(tls_port)
    cookie_name=('__Host-' if secure else '')+'sid_'+kind
    bus=live.Hub(kind)
    class Handler(BaseHTTPRequestHandler):
        hub=bus
        def committed(self,db):
            db.commit()
            bus.publish()

        timeout=10
        def log_message(self, fmt, *args):
            pass
        def reply(self, status, value, cookie=None):
            data = json.dumps(value, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            if cookie: self.send_header("Set-Cookie", cookie)
            self.end_headers()
            self.wfile.write(data)
        def body(self):
            if self.headers.get_content_type()!='application/json':raise ValueError()
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 16384: raise ValueError("invalid length")
            value = json.loads(self.rfile.read(size))
            json.dumps(value,ensure_ascii=False).encode()
            if not isinstance(value, dict): raise ValueError("object required")
            return value
        def end_headers(self):
            self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Referrer-Policy","no-referrer")
            self.send_header("Cross-Origin-Resource-Policy","same-origin")
            super().end_headers()
        def parse_request(self):
            if not super().parse_request():return False
            host=self.headers.get('Host','')
            origin=self.headers.get('Origin')
            if len(self.headers.get_all('Host',[]))!=1 or len(self.headers.get_all('Origin',[]))>1:
                self.reply(403,{'error':'ambiguous headers'})
                return False
            if secure:
                if self.headers.get_all('X-Penka-Proxy',[])!=[proxy_token]:
                    self.reply(403,{'error':'proxy required'})
                    return False
                if 'https://'+host!=trusted or (origin is not None or self.command!='GET') and origin!=trusted:
                    self.reply(403,{'error':'origin rejected'})
                    return False
            elif host not in ('127.0.0.1:'+str(self.server.server_port),'localhost:'+str(self.server.server_port)) or (origin and origin!='http://'+host):
                self.reply(403,{'error':'origin rejected'})
                return False
            return True
        def cookie(self,value):
            return cookie_name+'='+value+'; HttpOnly; SameSite=Strict; Path=/; Max-Age='+('3600' if value else '0')+('; Secure' if secure else '')
        def key(self):
            jar=SimpleCookie()
            try:
                jar.load(self.headers.get("Cookie",""))
                return guard.digest(jar[cookie_name].value)
            except (KeyError,ValueError):return b''
        def session(self, db):
            now=int(time.time())
            key=self.key()
            current=db.execute("SELECT owner, csrf, expires, signed FROM sessions WHERE token=? AND scope=? AND expires>? AND seen>?",(key,kind,now,now-900)).fetchone()
            if not current or not team.account(db,current[0]):return None
            if kind=='admin' and not team.account(db,current[0])['admin']:return None
            if self.command!='GET' or (self.path not in ('/api/records','/api/members') and not self.path.startswith('/api/replies?')):
                db.execute('update sessions set seen=? where token=?',(now,key))
            return current
        def do_GET(self):
            if self.path=='/api/events':
                return live.stream(self,path,bus)
            if self.path in ("/", "/client.js"):
                filename = "index.html" if self.path == "/" else "client.js"
                content = Path(__file__).with_name(filename).read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8" if filename == "index.html" else "text/javascript; charset=utf-8")
                self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'; connect-src 'self'" + ("" if secure else " ws://localhost:* ws://127.0.0.1:*"))
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
                return
            with sqlite3.connect(path) as db:
                db.execute("BEGIN IMMEDIATE")
                current = self.session(db)
                if not current: return self.reply(401, {"error":"authentication required"})
                who=team.account(db,current[0])
                if self.path=='/api/auth-log' and kind=='admin' and who['admin']:
                    return self.reply(200,[dict(event=e,at=t) for e,t in db.execute('select event,stamp from auth_log order by id desc limit 50')])
                if self.path=='/api/devices':
                    return self.reply(200,[dict(device=d,scope=k,seen=t,current=h==self.key()) for d,k,t,h in db.execute('select device,scope,seen,token from sessions where owner=? and expires>? and seen>?',(current[0],int(time.time()),int(time.time())-900))])
                if self.path == "/api/members" and who['admin'] and kind=='admin':
                    return self.reply(200,[dict(name=n,enabled=bool(e)) for n,e in db.execute('select username,enabled from users join members on users.id=uid where boss=?',(current[0],))])
                if self.path == "/api/session": return self.reply(200, {"cursor":str(db.execute("SELECT coalesce(max(id),0) FROM activity WHERE kind='chat'").fetchone()[0]) if kind=='chat' else None,"live":getattr(self.server,"live_port",None),"account":{"name":who["name"],"admin":who["admin"]},"kind":kind,"action":flows.LABELS[kind],"sequence":flows.STAGES.get(kind),"fields":SCHEMAS[kind],"csrf":current[1]})
                if kind=='chat' and self.path.startswith('/api/replies?after='):
                    cursor=self.path.partition('=')[2]
                    if not cursor.isascii() or not cursor.isdigit() or len(cursor)>18:
                        return self.reply(400,{'error':'invalid cursor'})
                    rows=db.execute("""SELECT a.id,r.public_id,a.body,a.stamp FROM activity a
                        JOIN records r ON a.rid=r.id AND r.kind=a.kind
                        WHERE a.kind='chat' AND r.owner=? AND a.id>? ORDER BY a.id LIMIT 101""",
                        (who['owner'],int(cursor))).fetchall()
                    return self.reply(200,dict(more=len(rows)>100,events=[
                        dict(seq=str(i),record=pub,at=stamp,**json.loads(body)) for i,pub,body,stamp in rows[:100]]))
                if self.path == "/api/records":
                    if kind=='admin' and not who['admin']:return self.reply(403,{'error':'admin required'})
                    rows = db.execute("SELECT id, body, public_id FROM records WHERE kind=? AND owner=? ORDER BY id DESC LIMIT 100",(kind,who["owner"])).fetchall()
                    items=[]
                    for i,body,pub in rows:
                        events=db.execute("SELECT created,event FROM history WHERE owner=? AND kind=? AND record=? ORDER BY id DESC LIMIT 20",(current[0],kind,i))
                        if kind=='lms' and not who['admin'] and json.loads(body)['status']=='draft':continue
                        items.append({"id":pub,**json.loads(body),"activity":team.timeline(db,kind,i,current[0],who),"history":[dict(at=t,**json.loads(e)) for t,e in events]})
                    return self.reply(200,items)
                return self.reply(404,{"error":"not found"})
        def do_POST(self):
            try: body=self.body()
            except (ValueError, RecursionError): return self.reply(400,{"error":"invalid input"})
            with sqlite3.connect(path) as db:
                if self.path == "/api/login":
                    db.execute('BEGIN IMMEDIATE')
                    status,raw=guard.login(db,body,kind,team.account,self.key())
                    db.commit()
                    if not raw:return self.reply(status,{'error':'Try later' if status==429 else 'Invalid credentials'})
                    return self.reply(200,{'ok':True},self.cookie(raw))
                db.execute('BEGIN IMMEDIATE')
                current=self.session(db)
                if not current:return self.reply(401,{"error":"authentication required"})
                if not hmac.compare_digest(self.headers.get("X-CSRF-Token","").encode(),current[1].encode()):return self.reply(403,{"error":"invalid CSRF"})
                uid=current[0]
                if self.path in ('/api/passkey/start','/api/passkey/finish'):
                    origin=trusted if secure else 'http://localhost:'+str(self.server.server_port)
                    if self.headers.get('Origin')!=origin or not passkeys.wa:
                        return self.reply(403,{'error':'Requires localhost and webauthn dependency'})
                    if self.path.endswith('/start'):
                        if time.time()-current[3]>300 and not db.execute('select 1 from passkey where uid=?',(uid,)).fetchone():
                            return self.reply(403,{'error':'sign in again before enrollment'})
                        return self.reply(200,passkeys.begin(db,uid,team.account(db,uid)['name'],self.key()))
                    if not passkeys.finish(db,uid,self.key(),origin,body.get('credential')):
                        return self.reply(403,{'error':'Passkey verification failed'})
                    db.execute('delete from sessions where token=?',(self.key(),))
                    raw=guard.issue(db,uid,kind,current[2],int(time.time()))
                    db.execute('update sessions set step_up=? where token=?',(int(time.time()),guard.digest(raw)))
                    self.committed(db)
                    return self.reply(200,{'ok':True},self.cookie(raw))
                if self.path=='/api/password' or (kind=='admin' and self.path=='/api/team'):
                    if db.execute('select 1 from passkey where uid=?',(uid,)).fetchone() and not db.execute('select 1 from sessions where token=? and step_up>?',(self.key(),time.time()-300)).fetchone():
                        return self.reply(403,{'error':'Verify passkey first'})
                if self.path in ('/api/logout','/api/logout-all','/api/rotate','/api/revoke','/api/password'):
                    token=''
                    if self.path=='/api/revoke':
                        device=body.get('device')
                        if not isinstance(device,str):return self.reply(400,{'error':'invalid device'})
                        db.execute('delete from sessions where owner=? and device=?',(uid,device))
                        self.committed(db)
                        return self.reply(200,{'ok':True})
                    if self.path=='/api/password':
                        new=body.get('new')
                        if not isinstance(new,str) or not 12<=len(new)<=256:return self.reply(400,{'error':'use 12 to 256 characters'})
                        if time.time()-current[3]>300:return self.reply(403,{'error':'sign in again'})
                        if not isinstance(body.get('current'),str):return self.reply(403,{'error':'Current password required'})
                        stored=db.execute('select salt,digest from users where id=?',(uid,)).fetchone()
                        if not guard.valid(body['current'],*stored):
                            db.execute('delete from sessions where token=?',(self.key(),))
                            return self.reply(403,{'error':'Incorrect password. Sign in again.'},self.cookie(''))
                        salt=secrets.token_bytes(16)
                        db.execute('update users set salt=?,digest=? where id=?',(salt,guard.password_hash(new,salt),uid))
                    if self.path in ('/api/logout-all','/api/password'):
                        db.execute('delete from sessions where owner=?',(uid,))
                    else:
                        db.execute('delete from sessions where token=?',(self.key(),))
                    if self.path=='/api/rotate':token=guard.issue(db,uid,kind,current[2],current[3])
                    guard.audit(db,self.path)
                    self.committed(db)
                    return self.reply(200,{'ok':True},self.cookie(token))
                if self.path in ('/api/team','/api/action'):
                    who=team.account(db,uid)
                    if kind=='admin' and time.time()-current[3]>300:return self.reply(403,{'error':'sign in again'})
                    try:
                        if self.path=='/api/action' or kind!='admin':
                            lines=body.get('cart') if kind=='store' and self.path=='/api/team' else [body]
                            if not isinstance(lines,list) or not 1<=len(lines)<=50:raise ValueError()
                            for line in lines:
                                if not isinstance(line,dict):raise ValueError()
                                line['id']=guard.resolve(db,kind,who['owner'],line.get('id'))
                    except ValueError:return self.reply(404,{'error':'record unavailable'})
                if self.path == "/api/team":
                    try:
                        event=team.write(db,current[0],kind,body)
                        self.committed(db)
                        return self.reply(200,event)
                    except (ValueError,TypeError):
                        db.rollback()
                        return self.reply(409,{"error":"Check input, availability or permissions"})
                if self.path!="/api/logout" and not team.account(db,current[0])["admin"]:
                    return self.reply(403,{"error":"admin required"})
                if self.path == "/api/action":
                    try:
                        event=flows.execute(db,kind,current[0],body)
                        self.committed(db)
                        return self.reply(200,event)
                    except ValueError as exc:
                        db.rollback()
                        return self.reply(409,{"error":str(exc)})
                if self.path == "/api/records":
                    fields=SCHEMAS[kind]
                    if set(body)!=set(fields) or any(not isinstance(body[f],str) or not body[f].strip() or len(body[f])>500 for f in fields):return self.reply(400,{"error":"invalid fields"})
                    if not flows.validate(kind,body):return self.reply(400,{"error":"invalid price, stock, email or stage"})
                    pub=guard.opaque()
                    db.execute("INSERT INTO records(kind,owner,body,public_id) VALUES(?,?,?,?)",(kind,current[0],json.dumps(body),pub))
                    self.committed(db)
                    return self.reply(201,{"id":pub})
                return self.reply(404,{"error":"not found"})
        def modify(self, method):
            parts = self.path.split("/")
            if len(parts) != 4 or parts[:3] != ["", "api", "records"]:
                return self.reply(404, {"error":"not found"})
            with sqlite3.connect(path) as db:
                db.execute("BEGIN IMMEDIATE")
                current = self.session(db)
                if not current:
                    return self.reply(401, {"error":"authentication required"})
                if not hmac.compare_digest(self.headers.get("X-CSRF-Token", ""), current[1]):
                    return self.reply(403, {"error":"invalid CSRF"})
                if not team.account(db,current[0])["admin"]:return self.reply(403,{"error":"admin required"})
                try:record_id=guard.resolve(db,kind,current[0],parts[3])
                except ValueError:return self.reply(404,{'error':'not found'})
                if method == "PUT":
                    try:
                        data = self.body()
                    except (ValueError, RecursionError):
                        return self.reply(400, {"error":"invalid input"})
                    fields = SCHEMAS[kind]
                    if set(data) != set(fields) or any(not isinstance(data[f], str) or not data[f].strip() or len(data[f]) > 500 for f in fields):
                        return self.reply(400, {"error":"invalid fields"})
                    if not flows.validate(kind,data):return self.reply(400,{"error":"invalid price, stock, email or stage"})
                    cur = db.execute("UPDATE records SET body=? WHERE id=? AND kind=? AND owner=?", (json.dumps(data), record_id, kind, current[0]))
                else:
                    db.execute("DELETE FROM activity WHERE rid=? AND kind=? AND EXISTS(SELECT 1 FROM records WHERE id=? AND owner=? AND kind=?)",(record_id,kind,record_id,current[0],kind))
                    db.execute("DELETE FROM history WHERE record=? AND kind=? AND owner=?",(record_id,kind,current[0]))
                    cur = db.execute("DELETE FROM records WHERE id=? AND kind=? AND owner=?", (record_id, kind, current[0]))
                if cur.rowcount != 1:
                    return self.reply(404, {"error":"not found"})
                self.committed(db)
                return self.reply(200, {"ok":True})
        def do_PUT(self):
            return self.modify("PUT")
        def do_DELETE(self):
            return self.modify("DELETE")
    return Handler

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--kind",choices=SCHEMAS,required=True)
    p.add_argument("--db",default="penka-starter.sqlite3")
    p.add_argument("--port",type=int,default=8765)
    a=p.parse_args()
    init_db(a.db,os.environ.get("PENKA_STARTER_PASSWORD",""))
    print(f"API at http://127.0.0.1:{a.port}",flush=True)
    server=ThreadingHTTPServer(("127.0.0.1",a.port),handler(a.db,a.kind))
    channel=live.start(a.db,server.server_port,server.RequestHandlerClass.hub)
    if channel:server.live_port=channel.socket.getsockname()[1]
    try:server.serve_forever()
    finally:
        if channel:channel.shutdown()
        server.server_close()
