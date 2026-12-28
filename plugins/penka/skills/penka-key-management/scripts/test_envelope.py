import unittest
from moto import mock_aws
import boto3
from botocore.exceptions import ClientError
from cryptography.exceptions import InvalidTag
from envelope import seal,unseal

class Tests(unittest.TestCase):
    @mock_aws
    def test_roundtrip(self):
        client=boto3.client('kms',region_name='us-east-1')
        arn=client.create_key()['KeyMetadata']['Arn']
        scope='test-scope'
        from check_kms import verify
        verify(client,arn)
        item=seal(client,arn,scope,b'example')
        self.assertEqual(unseal(client,arn,scope,item),b'example')
        self.assertNotEqual(item,seal(client,arn,scope,b'example'))
        with self.assertRaises((ClientError,InvalidTag)):unseal(client,arn,'other',item)
        with self.assertRaises(InvalidTag):unseal(client,arn,scope,dict(item,data='AAAA'))
        with self.assertRaises(ValueError):unseal(client,arn,scope,dict(item,v=2))
if __name__=='__main__':unittest.main()
