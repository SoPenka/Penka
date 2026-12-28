import unittest
from unittest.mock import patch
import powerbi,json
class Measures(unittest.TestCase):
    def test_api_contract(self):
        row={'[Orders]':2,'[Paid]':30,'[Share]':0.30}
        body={'results':[{'tables':[{'rows':[row]}]}]}
        with patch.object(powerbi.http.client,'HTTPSConnection') as conn:
            response=conn.return_value.getresponse.return_value
            response.status=200
            response.read.return_value=json.dumps(body).encode()
            self.assertTrue(powerbi.run('00000000-0000-0000-0000-000000000001','fixture'))
            response.status=403
            with self.assertRaises(ValueError):powerbi.run('00000000-0000-0000-0000-000000000001','fixture')
        row['[Share]']=0.99
        self.assertFalse(powerbi.check(body))
        body['results'][0]['error']={}
        with self.assertRaises(ValueError):powerbi.check(body)
if __name__=='__main__':unittest.main()
