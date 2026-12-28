"""Small local workflows. Each mutation and its history share a transaction."""
import json,re
STAGES = {
    'crm': ('stage', ['lead','qualified','proposal','won']),
    'ats': ('stage', ['applied','screening','interview','offer','hired']),
    'lms': ('status', ['draft','published','enrolled','completed']),
    'admin': ('status', ['pending','approved','active','suspended'])
}
LABELS = {'store':'Order units','crm':'Advance deal','ats':'Advance candidate',
          'lms':'Advance course','admin':'Change status','chat':'Reply'}

def validate(kind,data):
    if kind=='store':
        return all(re.fullmatch(r'[0-9]{1,9}',data[k]) for k in ('stock','price'))
    if kind=='crm' and not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+',data['email']):
        return False
    if kind in STAGES:
        field,steps=STAGES[kind]
        return data[field] in steps
    return True

def execute(db,kind,owner,body):
    rid=body.get('id')
    if type(rid)!=int or not 1<=rid<2**63: raise ValueError('invalid id')
    if not db.in_transaction:db.execute('BEGIN IMMEDIATE')
    row=db.execute('SELECT body FROM records WHERE kind=? AND owner=? AND id=?',(kind,owner,rid)).fetchone()
    if not row: raise ValueError('record unavailable')
    data=json.loads(row[0])
    if not validate(kind,data): raise ValueError('edit legacy fields first')
    value=body.get('value')
    if kind=='store':
        if type(value)!=int or not 1<=value<=int(data['stock']): raise ValueError('check stock and quantity')
        data['stock']=str(int(data['stock'])-value)
        event=dict(product=data['name'],units=value,total=int(data['price'])*value)
    elif kind=='chat':
        if not isinstance(value,str) or not 1<=len(value.strip())<=500: raise ValueError('enter a reply')
        event=dict(sender='admin',message=value.strip())
    else:
        key,steps=STAGES[kind]
        previous=data[key]
        i=steps.index(previous)
        if i+1==len(steps): raise ValueError('final state')
        if value!=previous: raise ValueError('refresh stale record')
        data[key]=steps[i+1]
        event=dict(previous=previous,current=data[key])
    db.execute('UPDATE records SET body=? WHERE id=?',(json.dumps(data),rid))
    db.execute('INSERT INTO history(owner,kind,record,event) VALUES(?,?,?,?)',
               (owner,kind,rid,json.dumps(event)))
    return event
