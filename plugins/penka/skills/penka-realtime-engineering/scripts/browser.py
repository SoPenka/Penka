import os,sys,threading,tempfile,secrets,time,sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"penka-blueprint/assets/starter"))
import app,live,team
from playwright.sync_api import sync_playwright
with tempfile.TemporaryDirectory() as d,sync_playwright() as pw:
 path=d+'/test.db'
 password=secrets.token_urlsafe(24)
 app.init_db(path,password)
 with sqlite3.connect(path) as db:
  team.write(db,1,'admin',dict(name='member',password=password))
  db.execute('insert into records(kind,owner,body,public_id) values(?,?,?,?)',('chat',1,'{"conversation":"room","sender":"test","message":"hello"}',secrets.token_urlsafe(32)))
 server=app.ThreadingHTTPServer(('127.0.0.1',0),app.handler(path,'chat'))
 port=server.server_port
 ws=live.start(path,port,server.RequestHandlerClass.hub)
 server.live_port=ws.socket.getsockname()[1]
 threading.Thread(target=server.serve_forever,daemon=True).start()
 b=pw.chromium.launch(executable_path=os.getenv('PENKA_CHROMIUM'))
 def login(name,sse=False):
  p=b.new_page();p.set_default_timeout(6000)
  p.on('pageerror',lambda e: print('ERR',e))
  p.add_init_script('window.WebSocket=class extends WebSocket {constructor(...args){super(...args);window.testSocket=this}}')
  if sse:p.add_init_script('window.WebSocket=undefined')
  p.goto('http://127.0.0.1:'+str(port))
  p.fill('#loginForm [name=username]',name)
  p.fill('#loginForm [name=password]',password)
  p.click('#loginForm button')
  p.get_by_text('Live / '+('SSE' if sse else 'WebSocket'),exact=False).wait_for(timeout=6000)
  return p
 a=login('admin')
 m=login('member')
 s=login('member',True)
 def send(value):
  a.once('dialog',lambda dialog:dialog.accept(value))
  a.get_by_text('Send message',exact=True).click()
 def visible(p,value):p.locator('#records').get_by_text(value,exact=False).first.wait_for(timeout=5000)
 send('دریافت اول')
 for p in (m,s):visible(p,'دریافت اول')
 print('3 browsers WS and SSE OK')
 m.context.set_offline(True)
 m.evaluate("window.testSocket.close()")
 m.get_by_text('Reconnecting',exact=False).wait_for(timeout=4000)
 send('recovery')
 visible(s,'recovery')
 m.context.set_offline(False)
 visible(m,'recovery')
 m.locator('details p[data-record]').filter(has_text='recovery').first.wait_for(state='attached')
 print('resync passed')
 m.click('#logout')
 m.locator('#login').wait_for()
 b.close()
 ws.shutdown()
 server.shutdown()
