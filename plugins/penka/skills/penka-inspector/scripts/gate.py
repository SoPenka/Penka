"""Check repository evidence against an explicit local release policy."""
import argparse, json,subprocess,hashlib
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('repo',type=Path)
p.add_argument('policy',type=Path)
a=p.parse_args()
policy=json.loads(a.policy.read_text())
def git(*args):
    return subprocess.check_output(['git','-C',a.repo,*args],timeout=30)
head=git('rev-parse','HEAD').decode().strip()
base=git('rev-parse','--verify','--end-of-options',policy['base']+'^{commit}').decode().strip()
files=set(git('diff','--name-only','--no-renames','-z',base,head).decode().split('\0'))-{''}
unexpected=sorted(files-set(policy['allowed']))
missing=sorted(set(policy.get('required',[]))-files)
dirty=bool(git('status','--porcelain'))
space=subprocess.run(['git','-C',a.repo,'diff','--check',base,head],stdout=subprocess.DEVNULL).returncode
evidence=[]
if not policy['checks']:p.error('supply at least one check')
for name,cmd in policy['checks'].items():
    if not isinstance(cmd,list) or not cmd:p.error('checks must be argv arrays')
    try:
        r=subprocess.run(cmd,cwd=a.repo,timeout=180,capture_output=True,stdin=subprocess.DEVNULL)
        evidence.append(dict(name=name,code=r.returncode,stdout_sha256=hashlib.sha256(r.stdout).hexdigest(),
                             stderr_sha256=hashlib.sha256(r.stderr).hexdigest()))
    except (OSError,subprocess.TimeoutExpired):evidence.append(dict(name=name,code='unavailable'))
dirty=dirty or bool(git('status','--porcelain')) or git('rev-parse','HEAD').decode().strip()!=head
blocked=bool(dirty or space or unexpected or missing or any(x['code']!=0 for x in evidence))
print(json.dumps(dict(head=head,base=base,dirty=dirty,unexpected=unexpected,missing=missing,
                      whitespace_code=space,checks=evidence,blocked=blocked),indent=2))
raise SystemExit(int(blocked))
