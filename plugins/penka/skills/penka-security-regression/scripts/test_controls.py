import os,sys,unittest,tempfile,secrets,sqlite3,concurrent.futures,hashlib,time
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2]
for folder in ['penka-token-security/scripts','penka-cryptography/scripts','penka-blueprint/assets/starter']:
    sys.path.insert(0,str(ROOT/folder))
import tokens,guard,team,app
class Controls(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file=Path(tmp.name)/'test.sqlite'
        self.store=tokens.Store(self.file)
    def test_once_under_concurrency(self):
        args=('u','download','file')
        token=self.store.issue(*args,60)
        self.assertIsNone(self.store.redeem(token,'other','download','file'))
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            self.assertEqual(list(pool.map(lambda _:self.store.redeem(token,*args),range(4))).count(True),1)
    def test_replay_revokes_family(self):
        args=('u','refresh','app')
        token=self.store.issue(*args,300)
        next_token=self.store.redeem(token,*args)
        self.assertTrue(next_token)
        self.assertIsNone(self.store.redeem(token,*args))
        self.assertIsNone(self.store.redeem(next_token,*args))
    def test_reset_expiry(self):
        args=('u','reset','password')
        token=self.store.issue(*args,60)
        with patch('time.time',return_value=time.time()+70):self.assertIsNone(self.store.redeem(token,*args))
    def test_encryption(self):
        import vault
        from cryptography.exceptions import InvalidTag
        key=secrets.token_bytes(32)
        for alg in vault.CIPHERS:
            data=vault.seal(b'demo',key,'v1','context',alg)
            self.assertEqual(vault.unseal(data,{'v1':key},'context'),b'demo')
            with self.assertRaises(InvalidTag):vault.unseal(data,{'v1':key},'elsewhere')
            with self.assertRaises(InvalidTag):vault.unseal(data[:-1]+bytes([data[-1]^1]),{'v1':key},'context')
    def login(self,db,pw,otp=''):
        return guard.login(db,dict(username='admin',password=pw,otp=otp),'store',team.account,b'')[0]
    def prepare(self):
        self.pw=secrets.token_urlsafe(24)
        app.init_db(self.file,self.pw)
        db=sqlite3.connect(self.file)
        self.addCleanup(db.close)
        return db
    def test_upgrade(self):
        db=self.prepare()
        salt=secrets.token_bytes(16)
        raw=hashlib.pbkdf2_hmac('sha256',self.pw.encode(),salt,310000)
        db.execute('update users set digest=?,salt=?',(raw,salt))
        self.assertEqual(self.login(db,self.pw),200)
        self.assertNotEqual(db.execute('select digest from users').fetchone()[0],raw)
    def test_limit(self):
        db=self.prepare()
        for i in range(5):self.assertEqual(self.login(db,'wrong'),401)
        self.assertEqual(self.login(db,self.pw),429)
    def test_otp(self):
        import pyotp
        secret=pyotp.random_base32()
        with patch.dict(os.environ,PENKA_ADMIN_TOTP=secret),patch('time.time',return_value=1800000001):
            db=self.prepare()
            code=pyotp.TOTP(secret).at(1800000001)
            self.assertEqual(self.login(db,self.pw,code),200)
            self.assertEqual(self.login(db,self.pw,code),401)
    def test_object_scope(self):
        db=self.prepare()
        token=guard.opaque()
        db.execute("insert into records values(1,'store',1,'{}',?)",(token,))
        self.assertEqual(guard.resolve(db,'store',1,token),1)
        for k,o,t in [('store',2,token),('chat',1,token),('store',1,1)]:
            with self.assertRaises(ValueError):guard.resolve(db,k,o,t)
if __name__=='__main__':unittest.main()
