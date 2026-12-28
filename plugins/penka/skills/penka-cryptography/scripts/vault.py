"""Small-file authenticated encryption with externally supplied 256-bit keys."""
import argparse,os,secrets,base64,re
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM,ChaCha20Poly1305
CIPHERS={b'A':AESGCM,b'C':ChaCha20Poly1305}
def seal(data,key,kid,context,alg=b'A'):
    if len(key)!=32 or not re.fullmatch('[a-zA-Z0-9_-]{1,48}',kid) or not context:raise ValueError('check binding')
    header=b'PK1'+alg+bytes([len(kid)])+kid.encode('ascii')
    nonce=secrets.token_bytes(12)
    return header+nonce+CIPHERS[alg](key).encrypt(nonce,data,header+context.encode())
def unseal(data,keys,context):
    if len(data)<34 or data[:3]!=b'PK1' or not context or not 1<=data[4]<=48:raise ValueError('invalid envelope')
    n=data[4]+5
    header=data[:n]
    key=keys[header[5:].decode('ascii')]
    if len(key)!=32:raise ValueError('key length')
    return CIPHERS[header[3:4]](key).decrypt(data[n:n+12],data[n+12:],header+context.encode())
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['seal','open'])
    p.add_argument('source',type=Path);p.add_argument('target',type=Path)
    p.add_argument('--kid',required=True);p.add_argument('--context',required=True)
    p.add_argument('--chacha',action='store_true')
    a=p.parse_args()
    if not a.source.is_file() or a.source.is_symlink():p.error('regular file required')
    with a.source.open('rb') as f:data=f.read(64*1024**2+1)
    if len(data)>64*1024**2-(100 if a.mode=='seal' else 0):p.error('use managed streaming storage for large objects')
    key=base64.b64decode(os.environ['PENKA_VAULT_KEY'],validate=True)
    result=seal(data,key,a.kid,a.context,b'C' if a.chacha else b'A') if a.mode=='seal' else unseal(data,{a.kid:key},a.context)
    with os.fdopen(os.open(a.target,os.O_EXCL|os.O_CREAT|os.O_WRONLY,0o600),'wb') as f:f.write(result)
