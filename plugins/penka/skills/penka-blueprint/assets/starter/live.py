"""Loopback-only notifications. No message bodies or credentials in events."""
import sqlite3,threading,time
from pathlib import Path
from http.cookies import SimpleCookie
from contextlib import closing
import guard,team

def start(path,port):
    try:
        from websockets.sync.server import serve
        from websockets.exceptions import ConnectionClosed
    except ImportError:return None
    origins=['http://'+h+':'+str(port) for h in ('localhost','127.0.0.1')]
    def listen(ws):
        try:
            jar=SimpleCookie()
            jar.load(ws.request.headers.get('Cookie',''))
            key=guard.digest(jar['sid_chat'].value)
            with closing(sqlite3.connect(path)) as db:
                last=None
                while True:
                    now=int(time.time())
                    row=db.execute("select owner from sessions where token=? and scope='chat' and expires>? and seen>?",(key,now,now-900)).fetchone()
                    if not row or not team.account(db,row[0]):break
                    state=db.execute("select max(id) from activity where kind='chat'").fetchone()
                    if last!=state:ws.send('refresh')
                    last=state
                    try:
                        ws.recv(timeout=0.5)
                        break
                    except TimeoutError:pass
        except (ConnectionClosed,ValueError,KeyError):pass
    server=serve(listen,'127.0.0.1',0,origins=origins,compression=None,max_size=256,max_queue=2)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    return server
