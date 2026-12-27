import tempfile,unittest,sys
from pathlib import Path
from check_release import run,verify
class Tests(unittest.TestCase):
 def test_statuses(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);root=p/'app';root.mkdir()
   check=lambda name,code,**kw:dict(name=name,category='unit',argv=[sys.executable,'-c',code],**kw)
   good=run(root,[check('ok','print(42)')],p/'good');self.assertTrue(verify(good,p/'good'))
   (p/'good/000.log').write_text('tampered');self.assertFalse(verify(good,p/'good'))
   bad=run(root,[check('bad','raise SystemExit(3)'),check('slow','import time; time.sleep(3)',timeout=1)],p/'bad')
   self.assertEqual([x['status'] for x in bad['results']],['fail','timeout']);self.assertFalse(verify(bad,p/'bad'))
 def test_plan_integrity(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);root=p/'app';root.mkdir()
   plan=[dict(name=n,category='unit',argv=[sys.executable,'-c','print(1)']) for n in ('first','second')]
   report=run(root,plan,p/'out')
   self.assertTrue(verify(report,p/'out',plan))
   self.assertFalse(verify(report,p/'out',plan[:1]))
   report['results'].pop()
   self.assertFalse(verify(report,p/'out'))
 def test_output_budget(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);root=p/'app';root.mkdir()
   result=run(root,[dict(name='noisy',category='unit',argv=[sys.executable,'-c','print("x"*3000000)'])],p/'out')
   self.assertEqual(result['results'][0]['status'],'output_limit')
   self.assertLessEqual((p/'out/000.log').stat().st_size,1048576)
   self.assertFalse(verify(result,p/'out'))
 def test_invalid(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)
   with self.assertRaises(ValueError):run(p,[],p.parent/'bad')
   with self.assertRaises(ValueError):run(p,[{'name':'bad'}],p.parent/'bad')
if __name__=='__main__':unittest.main()
