import app, unittest, secrets, sqlite3, http.client, json, tempfile, threading
from pathlib import Path
from http.server import ThreadingHTTPServer

class SessionTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name)/'test'
        self.pw=secrets.token_urlsafe(24)
        app.init_db(self.path,self.pw)
        server=ThreadingHTTPServer(('127.0.0.1',0),app.handler(self.path,'store'))
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        self.port=server.server_port
    def request(self,path,session=None,body=None):
        headers={'Content-Type':'application/json'}
        if session:headers.update({'Cookie':session[0],'X-CSRF-Token':session[1]})
        client=http.client.HTTPConnection('127.0.0.1',self.port,timeout=10)
        try:
            client.request('GET' if body is None else 'POST','/api/'+path,None if body is None else json.dumps(body),headers)
            res=client.getresponse()
            return res.status,res.getheader('Set-Cookie','').split(';')[0],json.loads(res.read())
        finally:client.close()
    def login(self):
        status,ck,_=self.request('login',body=dict(username='admin',password=self.pw))
        self.assertEqual(status,200)
        return ck,self.request('session',(ck,''))[2]['csrf']
    def test_rotation_and_revoke(self):
        first=self.login()
        second=self.login()
        status,ck,_=self.request('rotate',first,{})
        self.assertEqual(status,200)
        self.assertNotEqual(first[0],ck)
        self.assertEqual(self.request('session',first)[0],401)
        self.assertEqual(self.request('logout-all',(ck,first[1]),{})[0],403)
        self.assertEqual(self.request('logout-all',second,{})[0],200)
        self.assertEqual(self.request('session',(ck,''))[0],401)
    def test_password_change(self):
        session=self.login()
        other=self.login()
        new=secrets.token_urlsafe(24)
        self.assertEqual(self.request('password',session,dict(current=self.pw,new=new))[0],200)
        self.assertEqual(self.request('session',other)[0],401)
        self.pw=new
        self.login()
    def test_idle(self):
        session=self.login()
        with sqlite3.connect(self.path) as db:db.execute('update sessions set seen=0')
        self.assertEqual(self.request('session',session)[0],401)
