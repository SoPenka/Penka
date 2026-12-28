"""Isolated staging drill. No listener on public interfaces or persistent state."""
import http.client,json,os,secrets,socket,sqlite3,ssl,subprocess
import tempfile,threading,time
from pathlib import Path
from contextlib import closing
import app

def require(condition):
    if not condition: raise RuntimeError('staging assertion failed')

def proxy(port,backend,token):
    return """
daemon off;
worker_processes 1;
pid nginx.pid;
error_log stderr warn;
events { worker_connections 128; }
http {
 access_log off;
 client_body_temp_path body;
 proxy_temp_path proxy;
 fastcgi_temp_path fastcgi;
 uwsgi_temp_path uwsgi;
 scgi_temp_path scgi;
 limit_req_zone $binary_remote_addr zone=api:1m rate=10r/s;
 server {
  listen 127.0.0.1:PORT ssl;
  server_name localhost;
  ssl_certificate cert.pem;
  ssl_certificate_key key.pem;
  ssl_protocols TLSv1.2 TLSv1.3;
  client_max_body_size 64k;
  server_tokens off;
  if ($http_host != "localhost:PORT") { return 403; }
  location / {
   limit_req zone=api burst=20 nodelay;
   proxy_set_header X-Penka-Proxy TOKEN;
   proxy_set_header Host $http_host;
   proxy_set_header Connection close;
   proxy_set_header X-Forwarded-For "";
   proxy_set_header X-Forwarded-Proto "";
   proxy_pass http://127.0.0.1:BACKEND;
  }
 }
}
""".replace('PORT',str(port)).replace('BACKEND',str(backend)).replace('TOKEN',token)

def probe(port,password):
    ctx=ssl.create_default_context(cafile='cert.pem')
    origin='https://localhost:'+str(port)
    def request(method,url,body=None,**headers):
        conn=http.client.HTTPSConnection('localhost',port,context=ctx,timeout=6)
        try:
            conn.request(method,url,json.dumps(body) if body else None,{'Content-Type':'application/json',**headers})
            res=conn.getresponse()
            return res.status,res.getheader('Set-Cookie'),res.read()
        finally:conn.close()
    require(request('GET','/')[0]==200)
    require(request('GET','/',Host='example.invalid')[0]==403)
    require(request('GET','/api/session')[0]==401)
    payload=dict(username='admin',password=password)
    for h in [{},dict(Origin='https://example.invalid')]:
        require(request('POST','/api/login',payload,**h)[0]==403)
    status,cookie,_=request('POST','/api/login',payload,Origin=origin)
    require(status==200 and cookie.startswith('__Host-') and all(x in cookie for x in ('Secure','Path=/','HttpOnly','SameSite=Strict')))
    headers=dict(Cookie=cookie.split(';')[0],Origin=origin)
    status,_,data=request('GET','/api/session',**headers)
    require(status==200)
    session=json.loads(data)
    require(session['live'] is None)
    row={k:'example' for k in session['fields']}
    if session['kind']=='store':row.update(price='125',stock='3')
    if session['kind']=='crm':row.update(email='a@example.invalid')
    if session['sequence']:
        field,steps=session['sequence']
        row[field]=steps[0]
    require(request('POST','/api/records',row,**headers)[0]==403)
    headers['X-CSRF-Token']=session['csrf']
    require(request('POST','/api/records',row,**headers)[0] in (200,201))
    require(len(json.loads(request('GET','/api/records',**headers)[2]))==1)

def drill(kind):
    password=secrets.token_urlsafe(32)
    app.init_db('sample.db',password)
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0))
        port=sock.getsockname()[1]
    cmd=['nginx','-p',str(Path.cwd())+'/', '-c','nginx.conf','-e','stderr']
    token=secrets.token_urlsafe(32)
    with app.ThreadingHTTPServer(('127.0.0.1',0),app.handler('sample.db',kind,tls_port=port,proxy_token=token)) as server:
        Path('nginx.conf').write_text(proxy(port,server.server_port,token))
        subprocess.run(cmd+['-t','-q'],check=True)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        with subprocess.Popen(cmd) as child:
            try:
                for _ in range(100):
                    if child.poll() is not None:raise RuntimeError('nginx stopped')
                    try:
                        with socket.create_connection(('127.0.0.1',port),timeout=.2):break
                    except OSError:time.sleep(.03)
                with closing(http.client.HTTPConnection('127.0.0.1',server.server_port,timeout=5)) as backend:
                    backend.request('GET','/',headers={'Host':'localhost:'+str(port)})
                    require(backend.getresponse().status==403)
                probe(port,password)
            finally:
                child.terminate()
                server.shutdown()
    with closing(sqlite3.connect('sample.db')) as db,closing(sqlite3.connect('backup.db')) as backup:
        db.backup(backup)
        backup.execute('DELETE FROM sessions')
        backup.commit()
    with closing(sqlite3.connect('backup.db')) as backup,closing(sqlite3.connect('restored.db')) as restored:
        backup.backup(restored)
        require(restored.execute('pragma integrity_check').fetchall()==[('ok',)])
        require(restored.execute('select kind from records').fetchall()==[(kind,)])
        require(not restored.execute('select 1 from sessions').fetchall())
    print(kind,'PASS HTTPS, access, write and restore')

if __name__=='__main__':
    root=Path.cwd()
    for kind in app.SCHEMAS:
        with tempfile.TemporaryDirectory() as folder:
            try:
                os.chdir(folder)
                import re
                require(re.fullmatch(r'/[A-Za-z0-9_./-]+',str(Path.cwd())))
                subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=localhost','-addext','subjectAltName=DNS:localhost','-keyout','key.pem','-out','cert.pem'],check=True,stderr=subprocess.PIPE)
                drill(kind)
            finally:os.chdir(root)
