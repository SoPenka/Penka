"""Evaluate reviewed fixes against a clean Git snapshot. Trusted local code only."""
import argparse, json, os, subprocess, tempfile, time
from pathlib import Path

def git(root,*args):
    return subprocess.check_output(['git','-C',root,*args],timeout=60)

def run(root,command,limit):
    start=time.monotonic()
    try:
        result=subprocess.run(command,cwd=root,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL,timeout=limit)
        return dict(code=result.returncode,seconds=time.monotonic()-start)
    except subprocess.TimeoutExpired:
        return dict(code='timeout',seconds=time.monotonic()-start)

def trial(repo,revision,commands,scope,patch=None,driver=None,limit=120):
    with tempfile.TemporaryDirectory() as tmp:
        git(tmp,'clone','-q','--no-local','--no-checkout','--',str(repo),'.')
        git(tmp,'checkout','-q','--detach',revision)
        if patch:
            git(tmp,'apply','--index','--',str(patch.resolve()))
        timing=run(tmp,driver,limit) if driver else None
        if git(tmp,'rev-parse','HEAD').decode().strip()!=revision:
            raise ValueError('driver must leave changes uncommitted')
        git(tmp,'add','-A')
        changes=git(tmp,'diff','--cached','--no-renames','--numstat','-z',revision).decode().split('\0')
        entries=[line.split('\t',2) for line in changes if line]
        files=[x[2] for x in entries]
        unrelated=sorted(set(files)-set(scope))
        if unrelated and patch:
            raise ValueError('patch outside scope')
        checks=[run(tmp,c,limit) for c in commands]
        return dict(driver=timing,checks=checks,files=files,outside_scope=unrelated,
                    changed_lines=sum(int(n) for row in entries for n in row[:2] if n!='-'),
                    binary_files=sum(row[0]=='-' for row in entries))

def setup(args):
    repo=Path(args.repo).resolve(strict=True)
    revision=git(repo,'rev-parse','HEAD').decode().strip()
    config=json.loads(Path(args.config).read_text())
    commands=config['checks']
    if not commands or not all(isinstance(c,list) and c and all(isinstance(x,str) for x in c) for c in commands):
        raise ValueError('checks must be nonempty argv arrays')
    if not isinstance(config['scope'],list) or not config['scope']:
        raise ValueError('list exact permitted filenames')
    return repo,revision,config

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('repo'); p.add_argument('config'); p.add_argument('patches',type=Path,nargs='+')
    p.add_argument('--verified-copy',type=Path,help='new separate checkout for the passing patch')
    a=p.parse_args()
    root,rev,c=setup(a)
    def evaluate(patch=None):
        return trial(root,rev,c['checks'],c['scope'],patch)
    before=evaluate()
    result=dict(revision=rev,before=before,attempts=[],verified=None)
    if before['checks'][0]['code']==c.get('failure_code',1):
        for i,patch in enumerate(a.patches):
            try:
                import hashlib
                digest=hashlib.sha256(patch.read_bytes()).hexdigest()
                after=evaluate(patch)
                result['attempts'].append(after)
                if after['files'] and all(x['code']==0 for x in after['checks']):
                    if digest!=hashlib.sha256(patch.read_bytes()).hexdigest():raise ValueError('patch changed')
                    if a.verified_copy:
                        target=a.verified_copy.resolve()
                        if target.is_relative_to(root):raise ValueError('copy must be outside source')
                        target.mkdir(mode=0o700)
                        git(target,'clone','-q','--no-local','--no-checkout','--',str(root),'.')
                        git(target,'checkout','-q','--detach',rev)
                        git(target,'apply','--index','--',str(patch.resolve()))
                        result['copy']=str(target)
                    result['patch_sha256']=digest
                    result['verified']=i+1
                    break
            except (subprocess.CalledProcessError,ValueError) as e:
                result['attempts'].append(dict(rejected=type(e).__name__))
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result['verified'] else 1)
