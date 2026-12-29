"""Two disposable loopback workers sharing one SQLite database. No external targets."""
import asyncio,sys,multiprocessing as mp,secrets,tempfile,time,socket,json,statistics,sqlite3
from pathlib import Path
from aiohttp import web,ClientSession,TCPConnector
from board import Board

def worker(path,keys,sock,ready,stop):
    async def serve():
        board=Board(path,keys,sock.getsockname()[1])
        runner=web.AppRunner(board.app(),handler_cancellation=True)
        await runner.setup()
        await web.SockSite(runner,sock,backlog=1024).start()
        ready.set()
        while not stop.is_set():await asyncio.sleep(.2)
        await runner.cleanup()
    asyncio.run(serve())

async def test(origins,keys,count):
    async with ClientSession(connector=TCPConnector(limit=0)) as client:
        async def open_stream(i):
            origin=origins[i%2]
            ws=await client.ws_connect(origin+'/api/ws',origin=origin,headers={'Cookie':'penka_lab_'+origin.rsplit(':',1)[1]+'='+keys['editor']})
            await ws.receive_json(timeout=10)
            return ws
        streams=[]
        for i in range(0,count,40):
            streams.extend(await asyncio.gather(*(open_stream(n) for n in range(i,min(i+40,count)))))
        origin=origins[0]
        cookie={'penka_lab_'+origin.rsplit(':',1)[1]:keys['owner']}
        async with client.get(origin+'/api/state',cookies=cookie) as r:scope=(await r.json())['scope']
        async def post(payload):
            async with client.post(origin+'/api/edit',headers={'Origin':origin},cookies=cookie,json=payload) as r:
                return r.status,await r.json()
        async def receive(ws):
            data=await ws.receive_json(timeout=12)
            assert data['events'][0][2]=='live'
            return (time.perf_counter()-start)*1000
        body=dict(scope=scope,cell='B1',value='live',base=0,op=secrets.token_urlsafe(24))
        start=time.perf_counter()
        tasks=[asyncio.create_task(receive(ws)) for ws in streams]
        assert (await post(body))[0]==200
        times=sorted(await asyncio.gather(*tasks))
        assert (await post(body))[1]['duplicate']
        assert (await post(dict(body,op=secrets.token_urlsafe(24))))[0]==409
        print(json.dumps(dict(received=len(times),p50_ms=round(statistics.median(times),2),p95_ms=round(times[int(.95*count)],2),max_ms=round(max(times),2))))
        await asyncio.gather(*(ws.close() for ws in streams))

if __name__=='__main__':
    count=int(sys.argv[1]) if len(sys.argv)>1 else 100
    if not 2<=count<=1000:sys.exit('2..1000')
    context=mp.get_context('spawn')
    stop=context.Event()
    processes=[]
    keys={u:secrets.token_urlsafe(32) for u in ('owner','editor')}
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'db'
        origins=[]
        try:
            for i in range(2):
                with socket.socket() as sock:
                    sock.bind(('127.0.0.1',0))
                    origins.append('http://127.0.0.1:'+str(sock.getsockname()[1]))
                    ready=context.Event()
                    proc=context.Process(target=worker,args=(path,keys,sock,ready,stop))
                    proc.start()
                    processes.append(proc)
                    if not ready.wait(10):raise RuntimeError('worker start')
            asyncio.run(asyncio.wait_for(test(origins,keys,count),70))
        finally:
            stop.set()
            for proc in processes:
                proc.join(5)
                if proc.is_alive():proc.terminate();proc.join()
