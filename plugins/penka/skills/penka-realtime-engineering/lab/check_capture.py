"""Simulated picker using a local canvas. Never captures a real screen."""
import asyncio,os
from pathlib import Path
from playwright.async_api import async_playwright
async def run():
    async with async_playwright() as pw:
        browser=await pw.chromium.launch(executable_path=os.getenv('PENKA_CHROMIUM'))
        page=await browser.new_page()
        await page.set_content('<title>Capture test</title>')
        await page.add_script_tag(path=str(Path(__file__).with_name('capture.js')))
        result=await page.evaluate("""async()=>{
          const make=()=>document.createElement('canvas').captureStream(1);
          Object.defineProperty(navigator,'mediaDevices',{value:{getDisplayMedia:async()=>make()}});
          const pc=new RTCPeerConnection({iceServers:[]});
          const first=make().getVideoTracks()[0];
          const sender=pc.addTrack(first);
          const stop=await shareDisplay(sender);
          const next=sender.track;
          await stop();await stop();
          const valid=sender.track===first && next!==first && next.readyState==='ended';
          first.stop();pc.close();return valid
        }""")
        assert result
        print('Canvas track switch and cleanup passed')
        await browser.close()
if __name__=='__main__':asyncio.run(run())
