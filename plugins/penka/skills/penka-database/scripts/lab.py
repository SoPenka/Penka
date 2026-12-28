"""SQLite lab for trusted local snapshots. Never writes the source database."""
import argparse, contextlib, json, os, re, sqlite3, time, unicodedata
from pathlib import Path

def ident(s):
    return '"'+s.replace('"','""')+'"'

@contextlib.contextmanager
def source(file):
    path=Path(file).resolve(strict=True)
    with contextlib.closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True,timeout=3)) as db:
        db.execute('pragma trusted_schema=off')
        db.execute('pragma query_only=on')
        deadline=time.monotonic()+30
        db.set_progress_handler(lambda: int(time.monotonic()>deadline),10000)
        db.execute('begin')
        yield db

@contextlib.contextmanager
def fresh(file):
    dest=Path(file)
    fd=os.open(dest,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    os.close(fd)
    try:
        with contextlib.closing(sqlite3.connect(dest)) as db:
            db.execute('pragma trusted_schema=off')
            db.execute('pragma foreign_keys=on')
            yield db
            db.commit()
    except BaseException:
        dest.unlink(missing_ok=True)
        raise

def schema(db):
    result={}
    for namespace,t,kind,*_ in db.execute('pragma table_list'):
        if namespace!='main' or kind!='table' or t.startswith('sqlite_'):continue
        cols=list(db.execute('pragma table_info('+ident(t)+')'))
        keys=[r[1] for r in sorted(cols,key=lambda r:r[5]) if r[5]]
        indexes=[]
        for i in db.execute('pragma index_list('+ident(t)+')'):
            ix=[x[2] for x in db.execute('pragma index_info('+ident(i[1])+')')]
            indexes.append(dict(name=i[1],columns=ix,unique=bool(i[2]),partial=bool(i[4])))
        rel={}
        for i,seq,target,child,parent,*_ in db.execute('pragma foreign_key_list('+ident(t)+')'):
            edge=rel.setdefault(i,dict(target=target,children=[],parents=[]))
            edge['children'].append(child)
            edge['parents'].append(parent)
        candidates=[keys]+[i['columns'] for i in indexes if not i['partial']]
        for edge in rel.values():
            k=edge['children']
            edge['check_index']=not any(ix[:len(k)]==k for ix in candidates)
        result[t]=dict(columns={r[1]:r[2] for r in cols},primary=keys,indexes=indexes,foreign=list(rel.values()))
    return result

def audit(db):
    tables=schema(db)
    for t,r in tables.items():
        r['rows']=db.execute('select count(*) from '+ident(t)).fetchone()[0]
        r['missing_pk']=not r['primary']
    pages=db.execute('pragma page_count').fetchone()[0]
    return dict(tables=tables,quick_check=db.execute('pragma quick_check').fetchone()[0]=='ok',
                foreign_errors=sum(1 for _ in db.execute('pragma foreign_key_check')),
                bytes=pages*db.execute('pragma page_size').fetchone()[0],
                free_pages=db.execute('pragma freelist_count').fetchone()[0])

def normalize(v):
    if not isinstance(v,str):return v
    return unicodedata.normalize('NFC',v).strip().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩يك','01234567890123456789یک'))

def profile(db,t,col):
    if col not in schema(db)[t]['columns']:raise ValueError('unknown column')
    db.create_function('clean_text',1,normalize,deterministic=True)
    q=ident(col)
    sql=f'''select count(*),sum({q} is null),sum(clean_text({q})=''),
    sum({q} is not clean_text({q})),count({q})-count(distinct clean_text({q}))
    from {ident(t)}'''
    return dict(zip(['rows','nulls','blank','changes','repeated_non_null'],[x or 0 for x in db.execute(sql).fetchone()]))

def verified_copy(db,path,clean=None):
    before=audit(db)
    if not before['quick_check'] or before['foreign_errors']:raise ValueError('resolve integrity findings first')
    with fresh(path) as out:
        db.backup(out)
        if audit(out)['tables']!=before['tables']:raise ValueError('copy mismatch')
        if clean:
            t,c=clean
            info=profile(out,t,c)
            if info['repeated_non_null']:raise ValueError('duplicates need manual review')
            if out.execute("select 1 from sqlite_schema where type='trigger'").fetchone():raise ValueError('review triggers manually')
            for table,meta in before['tables'].items():
                if any(e['target']==t for e in meta['foreign']):raise ValueError('referenced table')
            meta=before['tables'][t]
            if c in meta['primary'] or any(c in e['children'] for e in meta['foreign']):raise ValueError('key column')
            out.execute('update '+ident(t)+' set '+ident(c)+'=clean_text('+ident(c)+') where typeof('+ident(c)+")='text'")
        check=audit(out)
        if not check['quick_check'] or check['foreign_errors']:raise ValueError('verification failed')
        return dict(verified=True,tables=len(check['tables']),edited=info['changes'] if clean else 0)

def graph(data):
    ids={t:'T'+str(i) for i,t in enumerate(data)}
    lines=['flowchart LR']
    for t,m in data.items():
        lines.append('  '+ids[t]+'["'+re.sub(r'[^\w ]','_',t)+'"]')
        for e in m['foreign']:
            if e['target'] in ids:lines.append('  '+ids[t]+' --> '+ids[e['target']])
    return '\n'.join(lines)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('db')
    sub=p.add_subparsers(dest='mode',required=True)
    for m in ['health','map','profile','copy','normalize','plan']:
        s=sub.add_parser(m)
        if m in ('profile','normalize','plan'):
            s.add_argument('table');s.add_argument('column')
        if m in ('copy','normalize'):s.add_argument('destination')
    a=p.parse_args()
    with source(a.db) as db:
        if a.mode=='map':print(graph(schema(db)));return
        if a.mode=='health':result=audit(db)
        if a.mode=='profile':result=profile(db,a.table,a.column)
        if a.mode=='plan':
            if a.column not in schema(db)[a.table]['columns']:p.error('invalid field')
            result=[r[3] for r in db.execute('explain query plan select * from '+ident(a.table)+' where '+ident(a.column)+'=?',(None,))]
        if a.mode in ('copy','normalize'):
            result=verified_copy(db,a.destination,(a.table,a.column) if a.mode=='normalize' else None)
        print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
