"""In-process change notifications after COMMIT. Only authorized clients get hints."""
import sqlite3,threading,time
from pathlib import Path
from http.cookies import SimpleCookie
from contextlib import closing
import guard,team

class Hub:
    def __init__(self,kind):
        self.kind=kind
        self.condition=threading.Condition()
        self.version=0
        self.slots=threading.BoundedSemaphore(64)

    def publish(self):
        with self.condition:
            self.version+=1
            self.condition.notify_all()

    def changes(self,path,key):
        last=None
        with closing(sqlite3.connect(path)) as db:
            while True:
                with self.condition:
                    self.condition.wait_for(lambda:self.version!=last,timeout=10)
                    current=self.version
                now=int(time.time())
                row=db.execute("select owner from sessions where token=? and scope=? and expires>? and seen>?",(key,self.kind,now,now-900)).fetchone()
                account=team.account(db,row[0]) if row else None
                if not account or (self.kind=='admin' and not account['admin']):return
                yield current!=last
                last=current

def stream(handler,path,hub):
    if not hub.slots.acquire(False):return handler.reply(503,{'error':'stream limit'})
    try:
        updates=hub.changes(path,handler.key())
        if not next(updates,False):return handler.reply(401,{'error':'sign in'})
        handler.send_response(200)
        handler.send_header('Content-Type','text/event-stream')
        handler.send_header('Cache-Control','no-store, no-transform')
        handler.send_header('X-Accel-Buffering','no')
        handler.end_headers()
        handler.wfile.write(b'data: refresh\n\n')
        handler.wfile.flush()
        for changed in updates:
            handler.wfile.write(b'data: refresh\n\n' if changed else b': heartbeat\n\n')
            handler.wfile.flush()
    except OSError:pass
    finally:hub.slots.release()

def start(path,port,hub):
    try:
        from websockets.sync.server import serve
        from websockets.exceptions import ConnectionClosed
    except ImportError:return None
    origins=['http://'+h+':'+str(port) for h in ('localhost','127.0.0.1')]
    def listen(ws):
        if not hub.slots.acquire(False):return ws.close(1013)
        try:
            jar=SimpleCookie()
            jar.load(ws.request.headers.get('Cookie',''))
            key=guard.digest(jar['sid_'+hub.kind].value)
            for changed in hub.changes(path,key):
                if ws.close_code is not None:return
                if changed:ws.send('refresh')
            ws.close(1008)
        except (ConnectionClosed,ValueError,KeyError,OSError):pass
        finally:hub.slots.release()
    server=serve(listen,'127.0.0.1',0,origins=origins,compression=None,max_size=256,max_queue=2,close_timeout=2)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    return server
