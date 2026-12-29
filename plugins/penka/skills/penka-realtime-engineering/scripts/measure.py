"""Loopback HTTP POST to WebSocket hint plus authenticated reply read, no external targets."""
import json,sys,secrets,time,statistics
from pathlib import Path
from contextlib import ExitStack
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'penka-blueprint/assets/starter'))
from test_push import Push,connect,live
if __name__=='__main__':
    if not connect:sys.exit('Install websockets 16 for this check')
    fixture=Push('test_socket')
    with ExitStack() as stack:
        stack.callback(fixture.doCleanups)
        fixture.setUp()
        member=fixture.headers['member']
        server=live.start(fixture.path,fixture.port,fixture.server.RequestHandlerClass.hub)
        stack.callback(server.shutdown)
        uri='ws://127.0.0.1:'+str(server.socket.getsockname()[1])
        clients=[stack.enter_context(connect(uri,origin='http://127.0.0.1:'+str(fixture.port),
                  additional_headers={'Cookie':member['Cookie']})) for _ in range(8)]
        for client in clients:fixture.assertEqual(client.recv(timeout=4),'refresh')
        pool=stack.enter_context(ThreadPoolExecutor(8))
        def receive(client):
            fixture.assertEqual(client.recv(timeout=5),'refresh')
            rows=json.load(fixture.http('GET','/api/replies?after='+cursor,member))['events']
            fixture.assertEqual([x['reply'] for x in rows],[value])
            return rows[0]['seq'],(time.perf_counter()-start)*1000
        times=[]
        cursor='0'
        for i in range(24):
            value=str(i)
            start=time.perf_counter()
            fixture.send(value,secrets.token_urlsafe(24))
            results=list(pool.map(receive,clients))
            fixture.assertEqual(len(set(x[0] for x in results)),1)
            cursor=results[0][0]
            times.extend(x[1] for x in results)
        print(json.dumps(dict(connections=len(clients),deliveries=len(times),median_ms=round(statistics.median(times),2),
                              p95_ms=round(sorted(times)[int(.95*len(times))],2),max_ms=round(max(times),2))))
