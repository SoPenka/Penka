import http.client
import json
import tempfile
import threading
import unittest
from pathlib import Path
from http.server import ThreadingHTTPServer
import app

class StarterTests(unittest.TestCase):
    def test_six_variants_authorization_and_persistence(self):
        for kind, fields in app.SCHEMAS.items():
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as folder:
                db=str(Path(folder)/"test.sqlite")
                app.init_db(db, "test-password-123")
                server=ThreadingHTTPServer(("127.0.0.1",0), app.handler(db,kind))
                thread=threading.Thread(target=server.serve_forever,daemon=True)
                thread.start()
                try:
                    con=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=10)
                    def request(method,url,body=None,headers=None):
                        raw=None if body is None else json.dumps(body)
                        con.request(method,url,raw,{"Content-Type":"application/json",**(headers or {})})
                        res=con.getresponse()
                        return res.status,dict(res.getheaders()),json.loads(res.read())
                    self.assertEqual(request("GET","/api/records")[0],401)
                    self.assertEqual(request("POST","/api/login",{"username":"admin","password":"wrong"})[0],401)
                    status,headers,_=request("POST","/api/login",{"username":"admin","password":"test-password-123"})
                    self.assertEqual(status,200)
                    cookie=headers["Set-Cookie"].split(";",1)[0]
                    _,_,session=request("GET","/api/session",headers={"Cookie":cookie})
                    data={field:"example" for field in fields}
                    if kind=='store': data.update(price='125',stock='3')
                    if kind=='crm': data.update(email='a@example.invalid')
                    if session['sequence']:
                        field,steps=session['sequence']
                        data[field]=steps[0]
                    self.assertEqual(request("POST","/api/records",data,{"Cookie" :cookie})[0],403)
                    headers={"Cookie":cookie,"X-CSRF-Token":session["csrf"]}
                    stream=http.client.HTTPConnection('127.0.0.1',server.server_port,timeout=4)
                    stream.request('GET','/api/events',headers={'Cookie':cookie})
                    events=stream.getresponse()
                    def hint():
                        self.assertEqual(events.readline(),b'data: refresh\n')
                        self.assertEqual(events.readline(),b'\n')
                    hint()
                    self.assertEqual(request("POST","/api/records",{"invalid":"x"},headers)[0],400)
                    self.assertEqual(request("POST","/api/records",data,headers)[0],201)
                    hint()
                    rows=request("GET","/api/records",headers={"Cookie":cookie})[2]
                    self.assertEqual(len(rows),1)
                    record_id=rows[0]["id"]
                    self.assertEqual(request("PUT",f"/api/records/{record_id}",data,{"Cookie":cookie})[0],403)
                    action=dict(id=record_id,value=2 if kind=='store' else 'hello' if kind=='chat' else data[field])
                    self.assertEqual(request('POST','/api/action',action,{'Cookie':cookie})[0],403)
                    status,_,event=request('POST','/api/action',action,headers)
                    self.assertEqual(status,200)
                    hint()
                    if kind=='store': self.assertEqual(event['total'],250)
                    elif kind=='chat': self.assertEqual(event['message'],'hello')
                    else: self.assertEqual(event['current'],steps[1])
                    if kind!='chat': self.assertEqual(request('POST','/api/action',action,headers)[0],409)
                    self.assertEqual(len(request('GET','/api/records',headers=headers)[2][0]['history']),1)
                    updated={**data,fields[0]:"updated"}
                    self.assertEqual(request("PUT",f"/api/records/{record_id}",updated,headers)[0],200)
                    hint()
                    self.assertEqual(request("GET","/api/records",headers={"Cookie":cookie})[2][0][fields[0]],"updated")
                    self.assertEqual(request("DELETE",f"/api/records/{record_id}",headers=headers)[0],200)
                    hint()
                    events.close()
                    stream.close()
                    self.assertEqual(request("DELETE",f"/api/records/{record_id}",headers=headers)[0],404)
                    self.assertEqual(request("POST","/api/logout",{},headers)[0],200)
                    self.assertEqual(request("GET","/api/records",headers={"Cookie":cookie})[0],401)
                    con.close()
                finally:
                    server.shutdown()
                    server.server_close()
                    thread.join()
if __name__=="__main__":unittest.main()
