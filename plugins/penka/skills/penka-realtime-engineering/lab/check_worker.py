"""Simulate worker events in a local browser. No external push provider."""
import os,asyncio,socket,tempfile,secrets
from pathlib import Path
from aiohttp import web
from playwright.async_api import async_playwright
from board import Board

async def run():
    with tempfile.TemporaryDirectory() as d:
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0))
            port=sock.getsockname()[1]
        keys={'owner':secrets.token_urlsafe(32)}
        board=Board(Path(d)/'db',keys,port)
        runner=web.AppRunner(board.app(),handler_cancellation=True)
        await runner.setup()
        await web.TCPSite(runner,'127.0.0.1',port).start()
        try:
            async with async_playwright() as pw:
                browser=await pw.chromium.launch(executable_path=os.getenv('PENKA_CHROMIUM'))
                ctx=await browser.new_context(permissions=['notifications'])
                page=await ctx.new_page()
                await page.goto(board.origin)
                await page.fill('#code',keys['owner'])
                await page.click('#login button')
                await page.wait_for_selector('#A1')
                await page.evaluate('navigator.serviceWorker.ready.then(()=>true)')
                await page.evaluate("""async()=>await store('put',{op:crypto.randomUUID(),cell:'B2',value:'sync',base:0,scope:state.scope,time:Date.now()})""")
                worker=ctx.service_workers[0]
                result=await worker.evaluate("""async scope=>{
                  const run=async(type,extra)=>{
                    let promise;
                    const event=Object.assign(new Event(type),extra,{waitUntil:p=>{promise=p}});
                    self.dispatchEvent(event);await promise;
                  };
                  await run('sync',{tag:'board:'+scope});
                  const shown=[];
                  registration.showNotification=async(title,options)=>shown.push([title,options.tag]);
                  await run('push',{});
                  const notes=shown;
                  const count=notes.length;if(shown[0][1]!=="board")throw Error("missing notice");
                  return [count,(await items(scope)).length];
                }""",board.identity+'.owner')
                assert board.rebuild(1)['B2'][0]=='sync'
                print('Mock notification calls and queued items',result)
                assert result==[1,0]
                await browser.close()
        finally:await runner.cleanup()
if __name__=='__main__':asyncio.run(asyncio.wait_for(run(),20))
