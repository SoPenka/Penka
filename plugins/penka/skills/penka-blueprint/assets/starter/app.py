"""Small local-only SQLite CRUD demonstrations. Not for production."""
import argparse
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
    if len(password) < 12:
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
        if not con.execute("SELECT id FROM users WHERE username=?", ("admin",)).fetchone():
            salt = secrets.token_bytes(16)
            digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 310000)
            con.execute("INSERT INTO users(username,salt,digest) VALUES(?,?,?)", ("admin", salt, digest))

def handler(path, kind):
    class Handler(BaseHTTPRequestHandler):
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
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 16384: raise ValueError("invalid length")
            value = json.loads(self.rfile.read(size))
            if not isinstance(value, dict): raise ValueError("object required")
            return value
        def session(self, db):
            jar = SimpleCookie()
            try:
                jar.load(self.headers.get("Cookie", ""))
                token = jar["sid"].value
            except (KeyError, ValueError):
                return None
            current=db.execute("SELECT owner, csrf FROM sessions WHERE token=? AND expires>?", (hashlib.sha256(token.encode()).digest(), int(time.time()))).fetchone()
            return current if current and team.account(db,current[0]) else None
        def do_GET(self):
            if self.path in ("/", "/client.js"):
                filename = "index.html" if self.path == "/" else "client.js"
                content = Path(__file__).with_name(filename).read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8" if filename == "index.html" else "text/javascript; charset=utf-8")
                self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
                return
            with sqlite3.connect(path) as db:
                current = self.session(db)
                if not current: return self.reply(401, {"error":"authentication required"})
                who=team.account(db,current[0])
                if self.path == "/api/members" and who['admin'] and kind=='admin':
                    return self.reply(200,[dict(name=n,enabled=bool(e)) for n,e in db.execute('select username,enabled from users join members on users.id=uid where boss=?',(current[0],))])
                if self.path == "/api/session": return self.reply(200, {"account":who,"kind":kind,"action":flows.LABELS[kind],"sequence":flows.STAGES.get(kind),"fields":SCHEMAS[kind],"csrf":current[1]})
                if self.path == "/api/records":
                    if kind=='admin' and not who['admin']:return self.reply(403,{'error':'admin required'})
                    rows = db.execute("SELECT id, body FROM records WHERE kind=? AND owner=? ORDER BY id DESC LIMIT 100",(kind,who["owner"])).fetchall()
                    items=[]
                    for i,body in rows:
                        events=db.execute("SELECT created,event FROM history WHERE owner=? AND kind=? AND record=? ORDER BY id DESC LIMIT 20",(current[0],kind,i))
                        if kind=='lms' and not who['admin'] and json.loads(body)['status']=='draft':continue
                        items.append({"id":i,**json.loads(body),"activity":team.timeline(db,kind,i,current[0],who),"history":[dict(at=t,**json.loads(e)) for t,e in events]})
                    return self.reply(200,items)
                return self.reply(404,{"error":"not found"})
        def do_POST(self):
            try: body=self.body()
            except (ValueError, json.JSONDecodeError): return self.reply(400,{"error":"invalid input"})
            with sqlite3.connect(path) as db:
                if self.path == "/api/login":
                    row=db.execute("SELECT id,salt,digest FROM users WHERE username=?", (str(body.get("username","")),)).fetchone()
                    candidate=hashlib.pbkdf2_hmac("sha256",str(body.get("password","")).encode(),row[1] if row else b"0"*16,310000)
                    if not row or not hmac.compare_digest(candidate,row[2]) or not team.account(db,row[0]) or (kind=="admin" and not team.account(db,row[0])["admin"]): return self.reply(401,{"error":"invalid credentials"})
                    token,csrf=secrets.token_urlsafe(32),secrets.token_urlsafe(24)
                    db.execute("INSERT INTO sessions VALUES(?,?,?,?)",(hashlib.sha256(token.encode()).digest(),row[0],csrf,int(time.time())+3600))
                    return self.reply(200,{"ok":True},"sid="+token+"; HttpOnly; SameSite=Strict; Path=/; Max-Age=3600")
                current=self.session(db)
                if not current:return self.reply(401,{"error":"authentication required"})
                if not hmac.compare_digest(self.headers.get("X-CSRF-Token",""),current[1]):return self.reply(403,{"error":"invalid CSRF"})
                if self.path == "/api/team":
                    try:
                        event=team.write(db,current[0],kind,body)
                        db.commit()
                        return self.reply(200,event)
                    except (ValueError,TypeError):
                        db.rollback()
                        return self.reply(409,{"error":"Check input, availability or permissions"})
                if self.path!="/api/logout" and not team.account(db,current[0])["admin"]:
                    return self.reply(403,{"error":"admin required"})
                if self.path == "/api/action":
                    try:
                        event=flows.execute(db,kind,current[0],body)
                        db.commit()
                        return self.reply(200,event)
                    except ValueError as exc:
                        db.rollback()
                        return self.reply(409,{"error":str(exc)})
                if self.path == "/api/logout":
                    jar=SimpleCookie()
                    jar.load(self.headers.get("Cookie", ""))
                    token=jar["sid"].value
                    db.execute("DELETE FROM sessions WHERE token=?",(hashlib.sha256(token.encode()).digest(),))
                    return self.reply(200,{"ok":True},"sid=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0")
                if self.path == "/api/records":
                    fields=SCHEMAS[kind]
                    if set(body)!=set(fields) or any(not isinstance(body[f],str) or not body[f].strip() or len(body[f])>500 for f in fields):return self.reply(400,{"error":"invalid fields"})
                    if not flows.validate(kind,body):return self.reply(400,{"error":"invalid price, stock, email or stage"})
                    cur=db.execute("INSERT INTO records(kind,owner,body) VALUES(?,?,?)",(kind,current[0],json.dumps(body)))
                    return self.reply(201,{"id":cur.lastrowid})
                return self.reply(404,{"error":"not found"})
        def modify(self, method):
            parts = self.path.split("/")
            if len(parts) != 4 or parts[:3] != ["", "api", "records"] or not parts[3].isdigit():
                return self.reply(404, {"error":"not found"})
            record_id = int(parts[3])
            if record_id > 9223372036854775807:
                return self.reply(404, {"error":"not found"})
            with sqlite3.connect(path) as db:
                current = self.session(db)
                if not current:
                    return self.reply(401, {"error":"authentication required"})
                if not hmac.compare_digest(self.headers.get("X-CSRF-Token", ""), current[1]):
                    return self.reply(403, {"error":"invalid CSRF"})
                if not team.account(db,current[0])["admin"]:return self.reply(403,{"error":"admin required"})
                if method == "PUT":
                    try:
                        data = self.body()
                    except (ValueError, json.JSONDecodeError):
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
    ThreadingHTTPServer(("127.0.0.1",a.port),handler(a.db,a.kind)).serve_forever()
