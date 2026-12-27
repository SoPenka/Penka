"""Lint the bundled manual linear n8n subset. Does not execute workflow expressions."""
import argparse,json,sys
from pathlib import Path
def validate(w):
    if w.get('active') is not False:raise ValueError('must be inactive')
    nodes=w['nodes']
    if not 2<=len(nodes)<=50:raise ValueError('node count')
    index={n['name']:n for n in nodes}
    if len(index)!=len(nodes) or len({n['id'] for n in nodes})!=len(nodes):raise ValueError('duplicates')
    starts=[]
    for name,n in index.items():
        if 'credentials' in n or n.get('disabled'):raise ValueError('credential or disabled node')
        if n['type']=='n8n-nodes-base.manualTrigger':starts.append(name)
        elif n['type']=='n8n-nodes-base.set':
            fields=n['parameters']['assignments']['assignments']
            if not fields or len({x['name'] for x in fields})!=len(fields):raise ValueError('invalid fields')
        else:raise ValueError('outside supported subset')
    if len(starts)!=1:raise ValueError('expected one manual trigger')
    current=starts[0];seen=set()
    edges=w['connections']
    if set(edges)-index.keys():raise ValueError('unknown source')
    while True:
        if current not in index or current in seen:raise ValueError('missing node or cycle')
        seen.add(current)
        if current not in edges:break
        [[edge]]=edges[current]['main']
        if edge['type']!='main' or edge['index']!=0:raise ValueError('invalid port')
        current=edge['node']
    if len(seen)!=len(nodes):raise ValueError('unreachable nodes')
    return len(seen)
if __name__=='__main__':
    for name in sys.argv[1:]:
        print(Path(name).name,validate(json.loads(Path(name).read_text())))
    if not sys.argv[1:]:sys.exit('provide workflow JSON files')
