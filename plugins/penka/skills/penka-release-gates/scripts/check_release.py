"""Execute a reviewed local test plan. Integrity checks are not signatures."""
import argparse, hashlib, json, os, signal, subprocess, sys, threading, time
from pathlib import Path
CATEGORIES={'build','unit','integration','security','regression','browser','accessibility','performance','migration'}
MAX_LOG=1024*1024
def valid_plan(plan):
    if not isinstance(plan,list) or not plan or len(plan)>100: raise ValueError("1..100 checks required")
    seen=set()
    for c in plan:
        if not isinstance(c,dict): raise ValueError("invalid check")
        name=c.get('name'); argv=c.get('argv')
        if not isinstance(name,str) or not name.strip() or name in seen or c.get('category') not in CATEGORIES or not isinstance(argv,list) or not argv or not all(isinstance(x,str) and x and '\x00' not in x for x in argv) or type(c.get('timeout',120)) is not int or not 1<=c.get('timeout',120)<=900: raise ValueError("invalid check")
        seen.add(name)
    return [{"name":c["name"],"category":c["category"],"argv":c["argv"],"timeout":c.get("timeout",120)} for c in plan]
def digest(data): return hashlib.sha256(data).hexdigest()
def plan_hash(plan): return digest(json.dumps(plan,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())
def stop(proc):
    try:
        if os.name=='posix': os.killpg(proc.pid,signal.SIGKILL)
        elif proc.poll() is None: proc.kill()
    except ProcessLookupError: pass
def execute(c,root):
    raw=bytearray(); overflow=threading.Event()
    try:
        proc=subprocess.Popen(c['argv'],cwd=root,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,start_new_session=os.name=='posix')
    except OSError as e: return 'blocked',None,str(e).encode()[:MAX_LOG]
    def drain():
        try:
            while True:
                block=proc.stdout.read1(65536)
                if not block: break
                room=MAX_LOG-len(raw)
                raw.extend(block[:room])
                if len(block)>room: overflow.set()
        except (OSError,ValueError): overflow.set()
    reader=threading.Thread(target=drain,daemon=True);reader.start()
    deadline=time.monotonic()+c['timeout'];status=None
    while proc.poll() is None:
        if overflow.is_set():status='output_limit';break
        if time.monotonic()>=deadline:status='timeout';break
        time.sleep(.02)
    if status:stop(proc)
    try:proc.wait(timeout=3)
    except subprocess.TimeoutExpired:stop(proc);return 'blocked',None,bytes(raw)
    # Terminate leftover POSIX children in the isolated process group.
    stop(proc)
    reader.join(timeout=2)
    if reader.is_alive(): status='blocked'
    else:proc.stdout.close()
    if overflow.is_set():status='output_limit'
    if status:return status,None,bytes(raw)
    return ('pass' if proc.returncode==0 else 'fail'),proc.returncode,bytes(raw)
def private_write(path,data):
    with os.fdopen(os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(data)
def run(root,plan,output):
    if not root.is_dir() or output.resolve().is_relative_to(root): raise ValueError("valid project and evidence directory outside project required")
    plan=valid_plan(plan)
    output.mkdir(mode=0o700,parents=False,exist_ok=False)
    results=[]
    for i,c in enumerate(plan):
        status,code,raw=execute(c,root)
        log=f'{i:03}.log';private_write(output/log,raw)
        results.append({**c,'status':status,'exit_code':code,'log':log,'sha256':digest(raw)})
    report={'schema':'penka-checks/v3','plan':plan,'plan_sha256':plan_hash(plan),'results':results}
    private_write(output/'report.json',json.dumps(report,indent=2).encode())
    return report
def verify(report,directory,expected=None):
    try:
        if report.get('schema')!='penka-checks/v3':return False
        plan=valid_plan(report['plan']);results=report['results']
        if plan_hash(plan)!=report['plan_sha256'] or (expected is not None and plan!=valid_plan(expected)) or not isinstance(results,list) or len(results)!=len(plan):return False
        for i,(r,c) in enumerate(zip(results,plan)):
            log=directory/f'{i:03}.log'
            if not isinstance(r,dict) or any(r.get(k)!=v for k,v in c.items()) or r.get('log')!=log.name or log.is_symlink() or not log.is_file() or log.stat().st_size>MAX_LOG or r.get('status')!='pass' or type(r.get('exit_code')) is not int or r['exit_code']!=0 or digest(log.read_bytes())!=r.get('sha256'):return False
        return True
    except (AttributeError,KeyError,TypeError,ValueError,OSError):return False
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='action',required=True)
    a=sub.add_parser('run');a.add_argument('root');a.add_argument('plan');a.add_argument('output')
    b=sub.add_parser('verify');b.add_argument('directory');b.add_argument('--plan',help='independently retained expected plan')
    x=p.parse_args()
    try:
        if x.action=='run':
            directory=Path(x.output).absolute();report=run(Path(x.root).resolve(),json.loads(Path(x.plan).read_text()),directory);expected=None
        else:
            directory=Path(x.directory);report=json.loads((directory/'report.json').read_text());expected=json.loads(Path(x.plan).read_text()) if x.plan else None
        passed=verify(report,directory,expected);print(json.dumps({'passed':passed,'checks':len(report.get('results',[])),'independent_plan':expected is not None}));return int(not passed)
    except (OSError,ValueError,TypeError,KeyError) as e:p.error(str(e))
if __name__=='__main__':sys.exit(main())
