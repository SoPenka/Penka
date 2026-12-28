import lab,unittest,tempfile,hashlib,sqlite3
from pathlib import Path
class Tests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path=Path(temp.name)/'sample.sqlite'
        self.out=self.path.with_name('copy.sqlite')
        with lab.fresh(self.path) as db:
            db.executescript('''create table users(id integer primary key, phone text);
            create table notes(id integer primary key, owner integer references users(id),body text);
            insert into users values (1,'۰۱'),(2,'۰۲');
            insert into notes values(1,1,'  يك ۱۲ ');''')
        self.original=self.path.read_bytes()
    def tearDown(self):self.assertEqual(self.original,self.path.read_bytes())
    def test_map(self):
        with lab.source(self.path) as db:
            report=lab.audit(db)
            self.assertIn('-->',lab.graph(report['tables']))
            self.assertTrue(report['tables']['notes']['foreign'][0]['check_index'])
            self.assertEqual(lab.profile(db,'users','phone')['changes'],2)
            with self.assertRaises(sqlite3.OperationalError):db.execute('delete from users')
    def test_copy(self):
        with lab.source(self.path) as db:
            lab.verified_copy(db,self.out)
            with self.assertRaises(FileExistsError):lab.verified_copy(db,self.out)
        with lab.source(self.out) as db:self.assertEqual(lab.audit(db)['tables']['users']['rows'],2)
    def test_clean(self):
        with lab.source(self.path) as db:
            with self.assertRaises(ValueError):lab.verified_copy(db,self.out,('notes','owner'))
            lab.verified_copy(db,self.out,('notes','body'))
        with lab.source(self.out) as db:self.assertEqual(db.execute('select body from notes').fetchone()[0],'یک 12')
    def test_collision(self):
        with lab.source(self.path) as db:lab.verified_copy(db,self.out)
        con=sqlite3.connect(self.out)
        con.execute("insert into notes values(2,2,'یک 12')")
        con.commit();con.close()
        with lab.source(self.out) as db:
            with self.assertRaises(ValueError):lab.verified_copy(db,str(self.out)+'.new',('notes','body'))
