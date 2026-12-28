import app,team,sqlite3,tempfile,unittest,json,secrets
from pathlib import Path
class TeamTest(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        path=Path(d.name)/'team.db'
        app.init_db(path,secrets.token_urlsafe(24))
        self.con=sqlite3.connect(path)
        self.addCleanup(self.con.close)
        self.write(1,'admin',name='user',password=secrets.token_urlsafe(24))
    def write(self,uid,kind,**data):
        with self.con:return team.write(self.con,uid,kind,data)
    def record(self,kind,**data):
        with self.con:return self.con.execute('insert into records(kind,owner,body) values(?,1,?)',(kind,json.dumps(data))).lastrowid
    def test_cart(self):
        rid=self.record('store',stock='3',price='125')
        line=dict(id=rid,qty=2,price=125)
        with self.assertRaises(ValueError):self.write(2,'store',cart=[line,line],request='order001')
        first=self.write(2,'store',cart=[line],request='order001')
        self.assertEqual(first['total'],250)
        self.assertTrue(self.write(2,'store',cart=[line],request='order001')['replayed'])
        self.assertEqual(json.loads(self.con.execute('select body from records').fetchone()[0])['stock'],'1')
    def test_access(self):
        with self.assertRaises(ValueError):self.write(2,'admin',name='user',enabled=False)
        self.write(1,'admin',name='user',enabled=False)
        self.assertIsNone(team.account(self.con,2))
    def test_quiz(self):
        rid=self.record('lms',status='published')
        self.write(1,'lms',id=rid,value='2+2|4')
        timeline=team.timeline(self.con,'lms',rid,2,team.account(self.con,2))
        self.assertNotIn('answer',timeline[0])
        self.assertEqual(self.write(2,'lms',id=rid,value='4')['score'],100)
    def test_events(self):
        for kind,key in [('crm','follow_up'),('ats','interview'),('chat','reply')]:
            rid=self.record(kind)
            self.assertIn(key,self.write(2,kind,id=rid,value='2027-01-03|Demo'))
            self.assertEqual(len(team.timeline(self.con,kind,rid,1,team.account(self.con,1))),1)
