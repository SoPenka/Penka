"""Create a new local staging database from a trusted text export, retaining IDs."""
import argparse,sqlite3,os
from pathlib import Path
from reconcile import table
from contextlib import closing
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('source',type=Path);p.add_argument('dest',type=Path)
p.add_argument('--key',required=True);p.add_argument('--sheet')
a=p.parse_args()
headers,data,_=table(a.source,a.key,a.sheet,None)
def quote(k):return '"'+k.replace('"','""')+'"'
cols=sorted(headers)
if not cols or len(cols)>512 or len(set(k.casefold() for k in cols))!=len(cols):p.error('invalid columns')
os.close(os.open(a.dest,os.O_EXCL|os.O_CREAT|os.O_WRONLY,0o600))
try:
    with closing(sqlite3.connect(a.dest)) as db,db:
        db.execute('create table stage('+','.join(quote(k)+' text'+(' primary key' if k==a.key else '') for k in cols)+')')
        db.executemany('insert into stage values('+','.join('?' for _ in cols)+')',([r[k] for k in cols] for r in data.values()))
        count=0
        for row in db.execute('select * from stage'):
            values=dict(zip(cols,row))
            if data[values[a.key]]!=values:raise ValueError('row mismatch')
            count+=1
        if count!=len(data):raise ValueError('count mismatch')
except BaseException:
    a.dest.unlink(missing_ok=True)
    raise
print('Verified rows',count)
