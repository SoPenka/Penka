"""Opt-in live round trip. Requires a pre-existing, approved commercial AWS test key."""
import os,re,secrets,sys
from envelope import seal,unseal

def verify(client,arn):
    data=secrets.token_bytes(32)
    item=seal(client,arn,'penka-qa',data)
    if not secrets.compare_digest(unseal(client,arn,'penka-qa',item),data):
        raise ValueError('round trip mismatch')

def main():
    arn=os.environ.get('PENKA_TEST_KEY_ARN','')
    match=re.fullmatch(r'arn:aws:kms:([a-z]{2}-[a-z]+-[0-9]+):[0-9]{12}:key/([a-f0-9-]{36}|mrk-[a-f0-9]{32})',arn)
    if not match or sys.argv[1:]!=['--live']:
        sys.exit('Requires PENKA_TEST_KEY_ARN and --live. AWS calls may incur charges.')
    import boto3
    from botocore.config import Config
    region=match[1]
    try:
        with boto3.client('kms',region_name=region,endpoint_url='https://kms.'+region+'.amazonaws.com',
                          config=Config(connect_timeout=5,read_timeout=10,retries={'total_max_attempts':1})) as client:
            verify(client,arn)
    except Exception:
        sys.exit('KMS check failed. Review regional endpoints, SDK access and test key permissions.')
    print('PASS KMS round trip')
if __name__=='__main__':main()
