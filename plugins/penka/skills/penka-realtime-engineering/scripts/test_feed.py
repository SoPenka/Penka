import asyncio,json,secrets,tempfile,unittest
from pathlib import Path
from aiohttp.test_utils import TestClient,TestServer
from feed import Feed

class Portable(unittest.IsolatedAsyncioTestCase):
    async def test_clients(self):
        with tempfile.TemporaryDirectory() as folder:
            identities={secrets.token_urlsafe(24):'one',secrets.token_urlsafe(24):'two'}
            async def authorize(req):return identities.get(req.headers.get('Authorization'))
            headers={'Authorization':next(iter(identities))}
            path=Path(folder)/'events.db'
            feed=Feed(path,authorize,'https://app.example.invalid')
            async with TestClient(TestServer(feed.application())) as client:
                self.assertEqual((await client.get('/events')).status,401)
                self.assertEqual((await client.get('/events',headers=dict(headers,Origin='https://other.invalid'))).status,403)
                self.assertEqual((await client.get('/events?after=abc',headers=headers)).status,400)
                ws=await client.ws_connect('/ws',headers=headers)
                sse=await client.get('/events',headers=headers)
                feed.publish('two','a','private',{'item':2})
                first=feed.publish('one','a','inventory.changed',{'qty':7})
                self.assertEqual(first,feed.publish('one','a','inventory.changed',{'qty':7}))
                with self.assertRaises(ValueError):feed.publish('one','a','inventory.changed',{'qty':6})
                event=await asyncio.wait_for(ws.receive_json(),3)
                self.assertEqual(event['id'],first)
                self.assertEqual(await asyncio.wait_for(sse.content.readline(),3),('id: '+first+'\n').encode())
                self.assertEqual(json.loads((await sse.content.readline())[6:]),event)
                sse.close()
                await ws.close()
            feed.db.close()
            feed=Feed(path,authorize,'https://app.example.invalid')
            for n in range(70):feed.publish('one',str(n),'job.progress',{'value':n})
            async with TestClient(TestServer(feed.application())) as client:
                ws=await client.ws_connect('/ws?after='+first,headers=headers)
                replay=await client.get('/events',headers={**headers,'Last-Event-ID':first})
                for n in range(70):
                    event=await asyncio.wait_for(ws.receive_json(),3)
                    self.assertEqual(event['data']['value'],n)
                    await asyncio.wait_for(replay.content.readline(),3)
                    self.assertEqual(json.loads((await replay.content.readline())[6:]),event)
                    await replay.content.readline()
                replay.close()
                identities.clear()
                feed.publish('one','stop','account.changed',{})
                await asyncio.wait_for(ws.receive(),3)
                self.assertEqual(ws.close_code,1008)
            feed.db.close()

if __name__=='__main__':unittest.main()
