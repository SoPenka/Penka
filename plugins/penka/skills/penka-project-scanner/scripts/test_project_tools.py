import tempfile,unittest,zipfile,json
from pathlib import Path
from project_tools import inventory,baseline,changes,write_patch,entry,verify_archive
class Tests(unittest.TestCase):
 def test_inventory_patch(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t); root=p/'app';root.mkdir();(root/'a.txt').write_text('old')
   (root/'.env').write_text('secret');(root/'node_modules').mkdir();(root/'node_modules/x').write_text('skip')
   (root/'link').symlink_to(root/'a.txt')
   old,skip=inventory(root);self.assertEqual(list(old),['a.txt']);self.assertIn('link',skip)
   (root/'a.txt').write_text('new');(root/'b').write_text('extra')
   new,_=inventory(root);delta=changes(old,new);self.assertEqual(delta['modified'],['a.txt'])
   out=p/'patch.zip';write_patch(root,out,old,new,delta);self.assertTrue(verify_archive(out))
   with zipfile.ZipFile(out) as z:
    self.assertEqual(z.read('files/a.txt'),b'new');self.assertEqual(json.loads(z.read('manifest.json'))['after'],new)
   (root/'a.txt').write_text('race')
   with self.assertRaises(ValueError):write_patch(root,p/'race.zip',old,new,delta)
   self.assertFalse((p/'race.zip').exists())
 def test_archive_extra_and_tamper(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);root=p/'app';root.mkdir();(root/'a').write_text('x')
   now,_=inventory(root);out=p/'test.zip';write_patch(root,out,{},now,changes({},now))
   self.assertTrue(verify_archive(out))
   with zipfile.ZipFile(out,'a') as z:z.writestr('unexpected','x')
   self.assertFalse(verify_archive(out))
 def test_walk_error(self):
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as t:
   def fake(*a,**kw):kw['onerror'](PermissionError('blocked'));yield
   with patch('project_tools.os.walk',fake):
    with self.assertRaises(PermissionError):inventory(Path(t))
 def test_bad_baseline(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'bad.json';p.write_text(json.dumps({'files':{'../escape':entry(b'x')}}))
   with self.assertRaises(ValueError):baseline(p)
if __name__=='__main__':unittest.main()
