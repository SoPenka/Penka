import os,secrets,asyncio,socket,tempfile
from pathlib import Path
from aiohttp import web
from playwright.async_api import async_playwright
from board import Board

async def main():
    with tempfile.TemporaryDirectory() as d:
        keys={u:secrets.token_urlsafe(32) for u in ('owner','editor')}
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0))
            port=sock.getsockname()[1]
        board=Board(Path(d)/'db',keys,port)
        runner=web.AppRunner(board.app(),handler_cancellation=True)
        await runner.setup()
        await web.TCPSite(runner,'127.0.0.1',port).start()
        try:
            async with async_playwright() as pw:
                browser=await pw.chromium.launch(executable_path=os.getenv('PENKA_CHROMIUM'))
                errors=[]
                async def login(name,sse=False):
                    p=await (await browser.new_context()).new_page()
                    p.on('pageerror',lambda e:errors.append(str(e)))
                    p.set_default_timeout(7000)
                    if sse:await p.add_init_script('window.WebSocket=undefined')
                    await p.goto(board.origin)
                    await p.fill('#code',keys[name])
                    await p.click('#login button')
                    await p.wait_for_function("statusText=>document.querySelector('#status').textContent.includes(statusText)",arg='SSE' if sse else 'WebSocket')
                    return p
                a=await login('owner')
                b=await login('editor',True)
                tab=await a.context.new_page()
                await tab.goto(board.origin)
                await tab.wait_for_selector('#A1')
                async def edit(page,value):
                    await page.fill('#A1',value)
                    await page.press('#A1','Enter')
                async def read(page,value):
                    await page.wait_for_function("v=>document.querySelector('#A1').value===v",arg=value)
                await edit(a,'first')
                await read(b,'first')
                await read(tab,'first')
                await b.focus('#A1')
                await a.wait_for_selector('label[data-peer]')
                await b.context.set_offline(True)
                await edit(b,'mine')
                await b.wait_for_selector('label[data-pending]')
                await edit(a,'theirs')
                await read(tab,'theirs')
                await b.context.set_offline(False)
                await b.reload()
                await b.wait_for_selector('#issues button')
                await b.locator('#issues button').last.click()
                await read(a,'mine')
                await a.select_option('#role','read')
                await a.click('#change')
                await b.wait_for_function("document.querySelector('#A1').readOnly && !document.querySelector('label[data-pending]')")
                await a.select_option('#role','write')
                await a.click('#change')
                await b.wait_for_function("!document.querySelector('#A1').readOnly")
                await a.select_option('#role','off')
                await a.click('#change')
                await b.wait_for_selector('#login',timeout=12000)
                assert board.rebuild(1)['A1'][0]=='first' and board.rebuild(3)['A1'][0]=='mine'
                assert not errors,errors
                await browser.close()
                print('PASS WS, SSE, multi-tab, presence, offline reload, concurrent conflict, resolution, history and live roles')
        finally:await runner.cleanup()
if __name__=='__main__':asyncio.run(main())
