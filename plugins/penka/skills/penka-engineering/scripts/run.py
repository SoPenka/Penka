"""Combine local Penka reports. Never executes project tests without an explicit policy."""
import argparse, json, subprocess, sys
from pathlib import Path
base=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('project',type=Path)
p.add_argument('task')
p.add_argument('output',type=Path)
p.add_argument('--mode',default='auto',choices=['auto','quick','balanced','deep','design','security'])
p.add_argument('--sqlite',type=Path)
p.add_argument('--trusted-policy',type=Path)
args=p.parse_args()
root=args.project.resolve(strict=True)
out=args.output.resolve()
if out.is_relative_to(root):p.error('choose a new output directory outside project')
out.mkdir(mode=0o700)
status={}
def collect(name,tool,*argv):
    file=out/name
    try:
        r=subprocess.run([sys.executable,'-B',base/('penka-'+tool.split('/')[0])/'scripts'/tool.split('/')[1],*argv],capture_output=True,timeout=300)
        file.write_bytes(r.stdout)
        status[name]=r.returncode
        if not r.returncode and name.endswith('.json'):return json.loads(r.stdout)
    except (OSError,ValueError,subprocess.TimeoutExpired):status[name]='unavailable'
    return {}
doctor=collect('health.json','doctor/doctor.py',root)
plan=collect('plan.json','modes/plan.py',args.task,'--mode',args.mode,'--project',root)
collect('project-fa.md','docs/generate.py',root)
if doctor.get('git',{}).get('available'):collect('review.json','inspector/inspect.py',root)
if args.sqlite:
    report=collect('database.json','database/lab.py',args.sqlite,'health')
    collect('schema.mmd','database/lab.py',args.sqlite,'map')
    if not report.get('quick_check') or report.get('foreign_errors'):status['integrity']=1
if args.trusted_policy:collect('gate.json','inspector/gate.py',root,args.trusted_policy)
summary=dict(mode=plan.get('mode'),results=status,tests='policy requested' if args.trusted_policy else 'not run',warnings=doctor.get('warnings',[]))
(out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False))
sys.exit(int(any(status.values())))
