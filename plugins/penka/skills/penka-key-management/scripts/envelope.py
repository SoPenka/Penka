"""Small in-memory AWS KMS envelope adapter. Caller provides a configured client."""
import base64,json,secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def context(scope):
    if not isinstance(scope,str) or not 1<=len(scope)<=128:raise ValueError('non-secret scope required')
    fields={'application':'penka','scope':scope,'version':'1'}
    return fields,json.dumps(fields,sort_keys=True,separators=(',',':')).encode()

def encode(data):return base64.b64encode(data).decode('ascii')

def seal(client,key_arn,scope,data):
    if not isinstance(data,bytes) or len(data)>8*1024**2:raise ValueError('expected up to 8 MiB of bytes')
    fields,aad=context(scope)
    key=client.generate_data_key(KeyId=key_arn,KeySpec='AES_256',EncryptionContext=fields)
    if key['KeyId']!=key_arn or len(key['Plaintext'])!=32:raise ValueError('unexpected key')
    nonce=secrets.token_bytes(12)
    encrypted=AESGCM(key.pop('Plaintext')).encrypt(nonce,data,aad)
    return dict(v=1,wrapped=encode(key['CiphertextBlob']),nonce=encode(nonce),data=encode(encrypted))

def unseal(client,key_arn,scope,envelope):
    fields,aad=context(scope)
    if type(envelope.get('v')) is not int or envelope['v']!=1:raise ValueError('unknown format')
    def part(name,limit):
        s=envelope[name]
        if not isinstance(s,str) or len(s)>limit:raise ValueError('invalid field')
        return base64.b64decode(s,validate=True)
    nonce=part('nonce',16)
    if len(nonce)!=12:raise ValueError('invalid nonce')
    ciphertext=part('data',11200000)
    key=client.decrypt(KeyId=key_arn,CiphertextBlob=part('wrapped',9000),EncryptionContext=fields)
    if key['KeyId']!=key_arn or len(key['Plaintext'])!=32:raise ValueError('unexpected key')
    return AESGCM(key.pop('Plaintext')).decrypt(nonce,ciphertext,aad)
