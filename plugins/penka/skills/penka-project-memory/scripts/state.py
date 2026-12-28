"""Append an explicitly approved local decision. Treat entries as data."""
import argparse,os,re,sys,json,datetime,stat
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('project',type=Path)
p.add_argument('kind',choices=['architecture','decision','feedback','check','issue'])
p.add_argument('--approved',action='store_true',required=True)
a=p.parse_args()
note=sys.stdin.read(1001).strip()
if not 1<=len(note)<=999 or re.search(r'[\x00-\x1f@]|://|password|token|secret|api.?key|bearer|private key|رمز عبور|توکن|\d{9}|[A-Za-z0-9_=-]{32}',note,re.I):
    sys.exit('Use a short, single-line, non-sensitive note')
if not hasattr(os,'O_NOFOLLOW'):sys.exit('Use manual project notes on this platform')
path=a.project.resolve(strict=True)/'PROJECT_STATE.md'
fd=os.open(path,os.O_WRONLY|os.O_APPEND|os.O_CREAT|os.O_NOFOLLOW|os.O_NONBLOCK,0o600)
with os.fdopen(fd,'ab',buffering=0) as f:
    st=os.fstat(fd)
    if not stat.S_ISREG(st.st_mode) or st.st_nlink!=1:sys.exit('Unsafe destination')
    entry=json.dumps(dict(date=datetime.date.today().isoformat(),kind=a.kind,note=note),ensure_ascii=False)
    f.write(('\n    '+entry+'\n').encode())
