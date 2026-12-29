"""Private member accounts, scoped activities and transactional local demo checkout."""
import guard
import sqlite3,hashlib,secrets,re,json,datetime
def install(db):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS members(uid INTEGER PRIMARY KEY, boss INTEGER NOT NULL, enabled INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS activity(id INTEGER PRIMARY KEY,actor INTEGER,kind TEXT,rid INTEGER,body TEXT,stamp TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS chat_watermark(last INTEGER);
    INSERT INTO chat_watermark SELECT coalesce(max(id),0) FROM activity HAVING NOT EXISTS(SELECT 1 FROM chat_watermark);
    CREATE TRIGGER IF NOT EXISTS chat_sequence AFTER INSERT ON activity WHEN new.kind='chat'
    BEGIN
        UPDATE activity SET id=max(new.id,(SELECT last+1 FROM chat_watermark)) WHERE id=new.id;
        UPDATE chat_watermark SET last=max(new.id,last+1);
    END;
    CREATE TABLE IF NOT EXISTS chat_keys(actor INTEGER,request TEXT,digest TEXT,PRIMARY KEY(actor,request));
    CREATE INDEX IF NOT EXISTS activity_lookup ON activity(kind,rid,actor,id);
    CREATE TABLE IF NOT EXISTS receipts(actor INTEGER,request TEXT,total INTEGER,PRIMARY KEY(actor,request));
    """)
def account(db,uid):
    row=db.execute('SELECT username FROM users WHERE id=?',(uid,)).fetchone()
    if not row:return None
    if row[0]=='admin':return dict(admin=True,name='admin',owner=uid)
    link=db.execute('SELECT boss FROM members WHERE uid=? AND enabled=1',(uid,)).fetchone()
    if link:return dict(admin=False,name=row[0],owner=link[0])
def manage(db,uid,body):
    name=body.get('name')
    if not isinstance(name,str) or not re.fullmatch('[a-z][a-z0-9_-]{2,31}',name) or name=='admin':raise ValueError('invalid username')
    if 'enabled' in body:
        if type(body['enabled']) is not bool:raise ValueError('invalid state')
        row=db.execute('select uid from members join users on users.id=uid where boss=? and username=?',(uid,name)).fetchone()
        if not row:raise ValueError('unknown member')
        db.execute('update members set enabled=? where uid=?',(body['enabled'],row[0]))
        db.execute('delete from sessions where owner=?',(row[0],))
    else:
        pw=body.get('password')
        if not isinstance(pw,str) or not 12<=len(pw)<=256:raise ValueError('use 12–256 characters')
        salt=secrets.token_bytes(16)
        digest=guard.password_hash(pw,salt)
        try:
            mid=db.execute('INSERT INTO users(username,salt,digest) VALUES(?,?,?)',(name,salt,digest)).lastrowid
        except sqlite3.IntegrityError:raise ValueError('name taken')
        db.execute('INSERT INTO members VALUES(?,?,1)',(mid,uid))
    return dict(ok=True)
def write(db,uid,kind,body):
    if not db.in_transaction:db.execute('begin immediate')
    who=account(db,uid)
    if not who:raise ValueError('inactive')
    boss=who['owner']
    if kind=='admin':
        if not who['admin']:raise ValueError('admin required')
        return manage(db,uid,body)
    def lookup(rid):
        if type(rid)!=int or not 0<rid<2**63:raise ValueError('invalid id')
        row=db.execute('select body from records where id=? and owner=? and kind=?',(rid,boss,kind)).fetchone()
        if not row:raise ValueError('missing record')
        return json.loads(row[0])
    def add(rid,event):
        db.execute('insert into activity(actor,kind,rid,body) values(?,?,?,?)',(uid,kind,rid,json.dumps(dict(event,actor=who['name']))))
    if kind=='store':
        token=body.get('request')
        if not isinstance(token,str) or not re.fullmatch('[a-zA-Z0-9-]{8,64}',token):raise ValueError('checkout ID required')
        existing=db.execute('select total from receipts where actor=? and request=?',(uid,token)).fetchone()
        if existing:return dict(total=existing[0],replayed=True)
        cart=body.get('cart')
        if not isinstance(cart,list) or not 1<=len(cart)<=50:raise ValueError('cart size')
        total=0
        for line in cart:
            if not isinstance(line,dict):raise ValueError('bad line')
            rid=line.get('id');qty=line.get('qty')
            product=lookup(rid)
            if type(qty)!=int or not 1<=qty<=int(product['stock']):raise ValueError('invalid units or insufficient stock')
            price=int(product['price'])
            if price!=line.get('price'):raise ValueError('price changed')
            total+=price*qty
            if total>9007199254740991:raise ValueError('total too large')
            product['stock']=str(int(product['stock'])-qty)
            db.execute('update records set body=? where id=?',(json.dumps(product),rid))
            add(rid,dict(order=token,units=qty,price=price,payment='simulated'))
        db.execute('insert into receipts values(?,?,?)',(uid,token,total))
        return dict(total=total,replayed=False)
    rid=body.get('id')
    row=lookup(rid)
    value=body.get('value')
    if not isinstance(value,str) or not 1<=len(value.strip())<=500:raise ValueError('invalid value')
    if kind=='lms':
        if row['status']=='draft':raise ValueError('publish first')
        if who['admin']:
            question,sep,answer=value.partition('|')
            if not sep or not question.strip() or not answer.strip():raise ValueError('question|answer required')
            event=dict(question=question.strip(),answer=answer.strip())
        else:
            q=db.execute('select body from activity where actor=? and rid=? and kind=? order by id desc limit 1',(boss,rid,kind)).fetchone()
            if not q:raise ValueError('quiz unavailable')
            quiz=json.loads(q[0])
            event=dict(question=quiz['question'],score=100 if quiz['answer'].casefold()==value.strip().casefold() else 0)
    elif kind=='chat':
        event=dict(reply=value,sender=who['name'])
        if 'request' in body:
            key=body['request']
            if not isinstance(key,str) or not re.fullmatch('[a-zA-Z0-9_-]{16,80}',key):raise ValueError('bad request key')
            public=db.execute("SELECT public_id FROM records WHERE kind='chat' AND id=?",(rid,)).fetchone()[0]
            digest=hashlib.sha256(json.dumps([public,value]).encode()).hexdigest()
            old=db.execute('SELECT digest FROM chat_keys WHERE actor=? AND request=?',(uid,key)).fetchone()
            if old:
                if old[0]!=digest:raise ValueError('request conflict')
                return dict(replayed=True)
            db.execute('INSERT INTO chat_keys VALUES(?,?,?)',(uid,key,digest))
    elif kind in ('crm','ats'):
        when,sep,note=value.partition('|')
        if not sep or not note.strip():raise ValueError('date|note required')
        event={'interview' if kind=='ats' else 'follow_up':datetime.date.fromisoformat(when).isoformat(),'note':note}
    else:raise ValueError('unknown operation')
    add(rid,event)
    return event

def timeline(db,kind,rid,uid,who):
    entries=[]
    for stamp,body in db.execute('''select stamp,body from activity where kind=? and rid=?
        and (? or actor=? or (actor=? and ?='lms')) order by id desc limit 25''',
        (kind,rid,who['admin'] or kind in ('chat','crm','ats'),uid,who['owner'],kind)):
        item=json.loads(body)
        if not who['admin']:item.pop('answer',None)
        entries.append(dict(at=stamp,**item))
    return entries
