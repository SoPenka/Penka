"""Local release audit. Python 3.10+ and PyYAML. No remote lookups."""
import argparse,ast,hashlib,json,re,subprocess,sys,zipfile
from pathlib import Path
import yaml
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'penka-smart-skill-routing/scripts'))
import route

def health():
    errors=[]
    guides={}
    bodies={}
    for folder in sorted(root.iterdir()):
        if not folder.is_dir() or folder.name.startswith('.'):continue
        f=folder/'SKILL.md'
        try:
            s=f.read_text(encoding='utf8')
            head,body=re.split(r'^---\s*$',s,flags=re.M,maxsplit=2)[1:]
            meta=yaml.safe_load(head)
            if meta['name']!=folder.name or not meta['description'].strip() or not body.strip():raise ValueError()
        except Exception:
            errors.append(folder.name+' header or body')
            continue
        guides[folder.name]=len(s.encode())
        bodies.setdefault(body.strip(),[]).append(folder.name)
        for link in re.findall(r'\]\((\.\./[\w./-]+/SKILL.md)\)',body):
            if not (folder/link).is_file():errors.append(folder.name+' '+link)
    for name,_,pattern in route.RULES:
        if name not in guides:errors.append('missing '+name)
        re.compile(pattern)
    for filename in root.rglob('*.py'):
        try:ast.parse(filename.read_bytes())
        except SyntaxError:errors.append(str(filename.relative_to(root)))
    for prompt in ('امنیت دیتابیس mysql','database','postgres migration release','wordpress security rtl ui','dark mode responsive'):
        r=route.explain(prompt)
        names=r['selected']+r['deferred']
        if len(set(names))!=len(names):errors.append('routing collision '+prompt)
    return dict(count=len(guides),guide_bytes=sum(guides.values()),identical_bodies=[group for group in bodies.values() if len(group)>1],errors=errors)

def inventory(z):
    if len(set(z.namelist()))!=len(z.namelist()):raise ValueError('duplicate ZIP path')
    return {k:hashlib.sha256(z.read(k)).digest() for k in z.namelist()}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--previous',type=Path)
    parser.add_argument('--current',type=Path)
    parser.add_argument('--test',action='store_true')
    a=parser.parse_args()
    report=health()
    if a.current:
        with zipfile.ZipFile(a.current) as z:
            now=inventory(z)
        files={p.relative_to(root.parent).as_posix():hashlib.sha256(p.read_bytes()).digest()
               for p in root.parent.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
        if now!=files:report['errors'].append('archive differs from source')
        if a.previous:
            with zipfile.ZipFile(a.previous) as z:old=inventory(z)
            report['added']=sorted(now.keys()-old.keys())
            report['removed']=sorted(old.keys()-now.keys())
            report['modified']=sorted(k for k in old.keys()&now.keys() if old[k]!=now[k])
            if report['removed']:report['errors'].append('review removals before release')
    elif a.previous:parser.error('supply --current')
    if a.test:
        for folder in ['smart-skill-routing/scripts','smart-skill-routing/tests','project-scanner/scripts','release-gates/scripts','blueprint/assets/starter']:
            cwd=root/('penka-'+folder)
            if subprocess.run([sys.executable,'-B','-m','unittest','discover','-q'],cwd=cwd,timeout=150).returncode:
                report['errors'].append(folder)
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return int(bool(report['errors']))
if __name__=='__main__':sys.exit(main())
