"""Local evidence gate. Requires reviewed manifests and external sign-off."""
from pathlib import Path
import argparse,hashlib,json,re
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('evidence',type=Path)
p.add_argument('revision')
p.add_argument('--level',choices=['basic','advanced','critical'],default='advanced')
a=p.parse_args()
required=['access','input','privacy','secrets','dependencies','tests','transport']
if a.level!='basic':required+=['sessions','backup','logging','rate_limit','recovery']
if a.level=='critical':required+=['mfa','key_rotation','isolation','independent_review','crypto_inventory']
manifest=json.loads(a.evidence.read_text())
base=a.evidence.resolve().parent
print('# Security review · گزارش امنیت\n')
blocked=False
for key in sorted(set(required)|set(manifest.get('checks',{}))):
    if not re.fullmatch('[a-z_]{1,60}',key):p.error('invalid key')
    item=manifest.get('checks',{}).get(key,{})
    state='missing / ناموجود'
    if item:
        file=(base/item['file']).resolve()
        if not file.is_relative_to(base) or not file.is_file() or file.stat().st_size>10000000 or file.stat().st_size==0:
            state='invalid / نامعتبر'
        elif manifest.get('revision')!=a.revision or hashlib.sha256(file.read_bytes()).hexdigest()!=item.get('sha256'):
            state='mismatch / مغایرت'
        elif item.get('status')!='pass':state='unverified / تأیید نشده'
        else:state='pass / شواهد ثبت شده'
    if not state.startswith('pass'):blocked=True
    print('- '+key+' — '+state)
print('\n'+('BLOCKED · انتشار متوقف' if blocked else 'Evidence matched · شواهد تطبیق داده شد'))
raise SystemExit(int(blocked))
