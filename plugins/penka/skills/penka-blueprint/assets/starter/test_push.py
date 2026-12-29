"""Loopback integration with actual sockets, synthetic accounts and a disposable database."""
import json,secrets,sqlite3,tempfile,threading,unittest,http.client
from pathlib import Path
import app,live,team
try:
    from websockets.sync.client import connect
except ImportError:
    connect=None

class Push(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path=Path(folder.name)/'test.db'
        password=secrets.token_urlsafe(24)
        app.init_db(self.path,password)
        with sqlite3.connect(self.path) as db:
            team.write(db,1,'admin',dict(name='member',password=password))
            db.execute("INSERT INTO records(kind,owner,body,public_id) VALUES('chat',1,'{}',?)",(secrets.token_urlsafe(32),))
            self.pub=db.execute('SELECT public_id FROM records').fetchone()[0]
        self.server=app.ThreadingHTTPServer(('127.0.0.1',0),app.handler(self.path,'chat'))
        self.port=self.server.server_port
        self.addCleanup(self.server.server_close)
        threading.Thread(target=self.server.serve_forever,daemon=True).start()
        self.addCleanup(self.server.shutdown)
        self.headers={}
        for user in ('admin','member'):
            r=self.http('POST','/api/login',{},dict(username=user,password=password))
            self.assertEqual(r.status,200)
            h={'Cookie':r.getheader('Set-Cookie').split(';')[0]}
            r.read()
            h['X-CSRF-Token']=json.load(self.http('GET','/api/session',h))['csrf']
            self.headers[user]=h

    def http(self,method,path,headers,data=None):
        c=http.client.HTTPConnection('127.0.0.1',self.port,timeout=4)
        c.request(method,path,json.dumps(data) if data else None,{'Content-Type':'application/json',**headers})
        return c.getresponse()

    def send(self,value,key,status=200):
        r=self.http('POST','/api/team',self.headers['admin'],dict(id=self.pub,value=value,request=key))
        self.assertEqual(r.status,status)
        return json.load(r)

    def test_delivery(self):
        member=self.headers['member']
        self.assertEqual(self.http('GET','/api/events',{}).status,401)
        self.assertEqual(self.http('GET','/api/replies?after=0',{}).status,401)
        events=self.http('GET','/api/events',member)
        self.addCleanup(events.close)
        self.assertEqual(events.readline(),b'data: refresh\n')
        events.readline()
        key=secrets.token_urlsafe(24)
        self.send('hello',key)
        self.assertEqual(events.readline(),b'data: refresh\n')
        self.assertTrue(self.send('hello',key)['replayed'])
        self.send('different',key,409)
        def page(cursor):
            return json.load(self.http('GET','/api/replies?after='+cursor,member))
        first=page('0')['events']
        self.assertEqual(len(first),1)
        with sqlite3.connect(self.path) as db:
            for i in range(103):
                team.write(db,1,'chat',dict(id=1,value=str(i)))
        result=page(first[0]['seq'])
        self.assertTrue(result['more'])
        next_page=page(result['events'][-1]['seq'])
        self.assertEqual([x['reply'] for x in result['events']+next_page['events']],[str(i) for i in range(103)])
        last=next_page['events'][-1]['seq']
        with sqlite3.connect(self.path) as db:db.execute('DELETE FROM activity')
        self.send('new',secrets.token_urlsafe(24))
        self.assertEqual(page(last)['events'][0]['reply'],'new')

    @unittest.skipUnless(connect,'requires websockets 16')
    def test_socket(self):
        server=live.start(self.path,self.port,self.server.RequestHandlerClass.hub)
        self.addCleanup(server.shutdown)
        uri='ws://127.0.0.1:'+str(server.socket.getsockname()[1])
        member=self.headers['member']
        with connect(uri,origin='http://127.0.0.1:'+str(self.port),additional_headers={'Cookie':member['Cookie']}) as ws:
            self.assertEqual(ws.recv(timeout=3),'refresh')
            self.send('connected',secrets.token_urlsafe(24))
            self.assertEqual(ws.recv(timeout=3),'refresh')
            self.assertEqual(self.http('POST','/api/logout',member,dict(action='logout')).status,200)
            from websockets.exceptions import ConnectionClosed
            with self.assertRaises(ConnectionClosed):ws.recv(timeout=3)
            self.assertEqual(ws.close_code,1008)
