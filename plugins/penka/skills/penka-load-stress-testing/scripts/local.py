"""Small bounded loopback smoke test. Use only a designated read-only test endpoint."""
import argparse,concurrent.futures,http.client,json,statistics,time
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('port',type=int)
p.add_argument('--path',default='/')
a=p.parse_args()
if not 1<=a.port<=65535 or not a.path.startswith('/') or a.path.startswith('//') or any(c in a.path for c in '?#+\\'):
    p.error('supply local test port and plain path')
def sample(_):
    start=time.monotonic()
    conn=http.client.HTTPConnection('127.0.0.1',a.port,timeout=3)
    try:
        conn.request('GET',a.path)
        r=conn.getresponse()
        ok=200<=r.status<300 and len(r.read(1048577))<=1048576
    except (OSError,http.client.HTTPException):ok=False
    finally:conn.close()
    return ok,round(1000*(time.monotonic()-start),2)
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    results=list(pool.map(sample,range(40)))
times=sorted(t for _,t in results)
failures=sum(not ok for ok,_ in results)
print(json.dumps(dict(samples=40,concurrency=4,failures=failures,median_ms=statistics.median(times),p95_ms=times[37])))
raise SystemExit(int(bool(failures)))
