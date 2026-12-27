"""Alternate two trusted agent commands on fresh copies of the same Git commit."""
import argparse,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'penka-autofix/scripts'))
from trial import trial,setup
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('repo');p.add_argument('config');p.add_argument('output',type=Path)
p.add_argument('--pairs',type=int,choices=range(1,21),default=3)
a=p.parse_args()
repo,rev,c=setup(a)
arms=['baseline','penka']
if any(not isinstance(c[k],list) or not c[k] or not all(isinstance(x,str) for x in c[k]) for k in arms):
    p.error('supply two reviewed command arrays')
a.output.mkdir()
runs={k:[] for k in arms}
for i in range(a.pairs):
    for k in arms[::1 if i%2==0 else -1]:
        out=trial(repo,rev,c['checks'],c['scope'],driver=c[k],limit=600)
        passed=sum(t['code']==0 for t in out['checks'])
        out.update(task=c['task']+'#'+str(i+1),revision=rev,seconds=out['driver']['seconds'],
                   passed=passed,failed=len(out['checks'])-passed,model=c['model'])
        runs[k].append(out)
        (a.output/(k+'.json')).write_text(json.dumps(runs[k],indent=2))
if any(t['driver']['code']!=0 for series in runs.values() for t in series):
    sys.exit('driver failed, exclude run from conclusions')
