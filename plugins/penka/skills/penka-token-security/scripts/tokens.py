"""Example SQLite capability store. Use a dedicated database and authenticated issuance."""
import secrets,hashlib,time,sqlite3
from contextlib import closing
def digest(value):return hashlib.sha256(value.encode('ascii')).digest()
class Store:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db:
            db.executescript('''create table if not exists capability(
                id blob primary key, actor text, purpose text, resource text,
                expires integer, used integer, family text, deadline integer);
                create index if not exists capability_family on capability(family);''')
    def issue(self,actor,purpose,resource,ttl):
        limits={'reset':900,'download':300,'refresh':86400,'access':600}
        if purpose not in limits or type(ttl)!=int or not 1<=ttl<=limits[purpose]:raise ValueError('purpose or lifetime')
        if not all(isinstance(s,str) and s for s in (actor,resource)):raise ValueError('binding')
        raw=secrets.token_urlsafe(32)
        now=int(time.time())
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute('insert into capability values(?,?,?,?,?,0,?,?)',(digest(raw),actor,purpose,resource,now+ttl,secrets.token_urlsafe(24),now+ttl))
        return raw
    def redeem(self,raw,actor,purpose,resource):
        if not isinstance(raw,str) or not raw.isascii() or len(raw)!=43:return None
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute('begin immediate')
            now=int(time.time())
            row=db.execute('select used,family,deadline,expires from capability where id=? and actor=? and purpose=? and resource=?',(digest(raw),actor,purpose,resource)).fetchone()
            if not row:return None
            used,family,deadline,expiry=row
            if used and purpose=='refresh':
                db.execute('delete from capability where family=?',(family,))
                return None
            if used or now>=expiry:return None
            if purpose=='access':return True
            db.execute('update capability set used=1 where id=?',(digest(raw),))
            if purpose!='refresh':return True
            new=secrets.token_urlsafe(32)
            db.execute('insert into capability values(?,?,?,?,?,0,?,?)',(digest(new),actor,purpose,resource,min(now+86400,deadline),family,deadline))
            return new
    def revoke(self,actor):
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute('delete from capability where actor=?',(actor,))
