"""Local demo controls. Secrets never go into the source distribution."""
import hashlib,hmac,secrets,os,time,re
try:
    from argon2 import PasswordHasher, Type
    from argon2.exceptions import VerificationError, InvalidHashError
    ph=PasswordHasher(time_cost=3,memory_cost=65536,parallelism=1,hash_len=32,salt_len=16,type=Type.ID)
except ImportError:
    ph=None

def scrypt(password,salt):
    return hashlib.scrypt(password.encode(),salt=salt,n=2**17,r=8,p=1,maxmem=192*1024**2,dklen=32)

def password_hash(password,salt):
    if ph:return ph.hash(password).encode()
    return b'scrypt1:'+scrypt(password,salt)

def valid(password,salt,digest):
    if len(digest)==32: # v10.0 legacy record
        return hmac.compare_digest(hashlib.pbkdf2_hmac('sha256',password.encode(),salt,310000),digest)
    if digest.startswith(b'scrypt1:'):return hmac.compare_digest(scrypt(password,salt),digest[8:])
    if ph and digest.startswith(b'$argon2id$'):
        try:return ph.verify(digest,password)
        except (VerificationError,InvalidHashError):pass
    return False

def opaque():return secrets.token_urlsafe(32)
def digest(token):return hashlib.sha256(token.encode()).digest()

def migrate(db):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS auth_limits(key BLOB PRIMARY KEY, attempts INTEGER, until INTEGER);
    CREATE TABLE IF NOT EXISTS auth_log(id INTEGER PRIMARY KEY, event TEXT, stamp INTEGER);
    CREATE TABLE IF NOT EXISTS totp_state(uid INTEGER PRIMARY KEY, last_step INTEGER);
    """)
    db.execute('BEGIN IMMEDIATE')
    if 'public_id' not in [r[1] for r in db.execute('pragma table_info(records)')]:
        db.execute('alter table records add column public_id text')
    for rid, in db.execute('select id from records where public_id is null').fetchall():
        db.execute('update records set public_id=? where id=?',(opaque(),rid))
    db.execute('create unique index if not exists records_public_id on records(public_id)')
    if 'seen' not in [r[1] for r in db.execute('pragma table_info(sessions)')]:
        db.execute('delete from sessions')
        db.execute('alter table sessions add column seen integer')
        db.execute('alter table sessions add column scope text')
        db.execute('alter table sessions add column device text')
        db.execute('alter table sessions add column signed integer')
    if 'step_up' not in [r[1] for r in db.execute('pragma table_info(sessions)')]:
        db.execute('alter table sessions add column step_up integer')
    if not ph and db.execute("select 1 from users where substr(digest,1,10)=?",(b'$argon2id$',)).fetchone():
        raise RuntimeError('Install argon2-cffi for this database')
    if os.getenv('PENKA_ADMIN_TOTP'):
        import pyotp
        if len(os.environ['PENKA_ADMIN_TOTP'])<32:raise RuntimeError('Use at least 160 random bits for TOTP')
        pyotp.TOTP(os.environ['PENKA_ADMIN_TOTP']).now()
        if not db.execute('select 1 from totp_state').fetchone():db.execute('delete from sessions')
        db.execute("insert or ignore into totp_state select id,-1 from users where username='admin'")
    if db.execute('select 1 from totp_state').fetchone() and not os.getenv('PENKA_ADMIN_TOTP'):
        raise RuntimeError('TOTP enabled. Restore the admin secret before startup.')

def audit(db,event):
    db.execute('insert into auth_log(event,stamp) values(?,?)',(event,int(time.time())))
    db.execute('delete from auth_log where id<=(select max(id)-1000 from auth_log)')

def otp(db,uid,code,now):
    if not db.execute('select 1 from totp_state where uid=?',(uid,)).fetchone():return True
    if not os.getenv('PENKA_ADMIN_TOTP') or not isinstance(code,str) or not re.fullmatch('[0-9]{6}',code):return False
    import pyotp
    if not pyotp.TOTP(os.environ['PENKA_ADMIN_TOTP']).verify(code,for_time=now):return False
    return db.execute('update totp_state set last_step=? where uid=? and last_step<?',(now//30,uid,now//30)).rowcount==1

def login(db,body,kind,account,old):
    name,pw=body.get('username'),body.get('password')
    now=int(time.time())
    if not isinstance(name,str) or not isinstance(pw,str) or len(name)>32 or len(pw)>256:return 400,None
    db.execute('delete from auth_limits where until<=?',(now,))
    keys=[(digest('user/'+name),5),(digest('loopback'),30)]
    for key,limit in keys:
        row=db.execute('select attempts from auth_limits where key=?',(key,)).fetchone()
        if row and row[0]>=limit:
            audit(db,'limited')
            return 429,None
    row=db.execute('select id,salt,digest from users where username=?',(name,)).fetchone()
    if not row:password_hash(pw,secrets.token_bytes(16))
    who=account(db,row[0]) if row else None
    if not (row and valid(pw,row[1],row[2]) and who and (kind!='admin' or who['admin']) and otp(db,row[0],body.get('otp'),now)):
        for key,_ in keys:
            db.execute('insert into auth_limits values(?,1,?) on conflict(key) do update set attempts=attempts+1',(key,now+300))
        audit(db,'login_denied')
        return 401,None
    uid,salt,stored=row
    if len(stored)==32 or (ph and stored.startswith(b'scrypt1:')):
        salt=secrets.token_bytes(16)
        db.execute('update users set salt=?,digest=? where id=?',(salt,password_hash(pw,salt),uid))
        db.execute('delete from sessions where owner=?',(uid,))
    db.execute('delete from auth_limits where key=?',(keys[0][0],))
    db.execute('delete from sessions where token=? or expires<=? or seen<=?',(old,now,now-900))
    audit(db,'login_ok')
    return 200,issue(db,uid,kind,now+3600,now)

def issue(db,uid,kind,expiry,signed):
    raw=opaque()
    db.execute('insert into sessions(token,owner,csrf,expires,seen,scope,device,signed) values(?,?,?,?,?,?,?,?)',
               (digest(raw),uid,opaque(),expiry,int(time.time()),kind,opaque(),signed))
    return raw

def resolve(db,kind,owner,key):
    if not isinstance(key,str) or not re.fullmatch('[a-zA-Z0-9_-]{43}',key):raise ValueError('unknown record')
    row=db.execute('select id from records where public_id=? and kind=? and owner=?',(key,kind,owner)).fetchone()
    if not row:raise ValueError('unknown record')
    return row[0]
