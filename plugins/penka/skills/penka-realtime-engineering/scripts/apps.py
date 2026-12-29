"""Cross-session smoke tests using one reusable browser and disposable databases."""
import os,sys,threading,tempfile,secrets,sqlite3
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'penka-blueprint/assets/starter'))
import app,live,team
def verify(browser,kind,folder):
    db=Path(folder)/(kind+'.db')
    password=secrets.token_urlsafe(24)
    app.init_db(db,password)
    with sqlite3.connect(db) as con:
        team.write(con,1,'admin',dict(name='member',password=password))
    with app.ThreadingHTTPServer(('127.0.0.1',0),app.handler(db,kind)) as server:
        port=server.server_port
        ws=live.start(db,port,server.RequestHandlerClass.hub)
        server.live_port=ws.socket.getsockname()[1]
        threading.Thread(target=server.serve_forever,daemon=True).start()
        writer,reader=browser.new_page(),browser.new_page()
        try:
            for page in [writer,reader]:
                page.set_default_timeout(7000)
                if page==reader:page.add_init_script('window.WebSocket=undefined')
                page.goto('http://127.0.0.1:'+str(port))
                page.fill('#loginForm [name=username]','admin')
                page.fill('#loginForm [name=password]',password)
                page.click('#loginForm button')
                page.get_by_text('Live / '+('WebSocket' if page==writer else 'SSE'),exact=False).wait_for()
            for field in app.SCHEMAS[kind]:
                el=writer.locator('#recordForm [name='+field+']')
                if el.evaluate('e=>e.tagName')=='SELECT':continue
                el.fill(dict(price='50',stock='9',email='demo@example.invalid').get(field,'sample'))
            writer.click('#recordForm button')
            reader.locator('#records li').first.wait_for()
            expected={'lms':'published','crm':'qualified','ats':'screening','admin':'approved','store':' · 7'}
            if kind=='store':writer.once('dialog',lambda dialog:dialog.accept('2'))
            writer.get_by_role('button',name=app.flows.LABELS[kind],exact=True).click()
            reader.locator('#records li span').filter(has_text=expected[kind]).first.wait_for()
            if kind=='admin':
                writer.get_by_role('button',name='Disable member').click()
                reader.get_by_role('button',name='Enable member').wait_for()
            print(kind,'live record and state passed')
        finally:
            writer.close()
            reader.close()
            ws.shutdown()
            server.shutdown()
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as folder,sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv('PENKA_CHROMIUM'))
        for kind in ('store','crm','lms','ats','admin'):verify(browser,kind,folder)
        browser.close()
