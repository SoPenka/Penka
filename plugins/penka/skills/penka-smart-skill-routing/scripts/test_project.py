import tempfile,json,unittest
from pathlib import Path
from route import explain,route
class Project(unittest.TestCase):
 def setUp(self):
  temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup);self.p=Path(temp.name)
 def write(self,name,data):
  (self.p/name).write_text(json.dumps(data))
 def result(self,task="درستش کن"):return explain(task,project=self.p)
 def test_intents(self):
  for task,skill in [('اسلاید فارسی','frontend-slides'),('داشبورد با آیکون اختصاصی','penka-custom-icon-design'),('پنل ادمین','penka-dashboard-design'),('باز نمیشه','penka-debugging'),('صفحه بالا نمیاد','penka-debugging'),('مینی‌اپ','web-artifacts-builder'),('انیمیشن','ui-animation'),('پالت رنگ','ui-ux-pro-max'),('ریسپانسیو','penka-responsive-inspector')]:
   with self.subTest(task=task):self.assertIn(skill,route(task))
 def test_false_match(self):
  for t in ['dispatch event','ورودی اشتباه','این کدهاست']:self.assertEqual(route(t),['penka-engineering'])
 def test_js(self):
  self.write('package.json',{'dependencies':{'next':'*','react':'*'},'scripts':{'test':'echo SECRET','postinstall':'echo SECRET'}})
  self.write('yarn.lock',{})
  r=self.result();self.assertIn('nextjs-developer',r['selected']);self.assertNotIn('react-expert',r['selected']);self.assertNotIn('SECRET',str(r));self.assertEqual(r['project']['check_candidates'][0]['manager'],'yarn')
  self.assertIn('react-expert',self.result('React')['selected'])
 def test_wordpress(self):
  self.write('composer.json',{'type':'wordpress-plugin'});self.assertIn('wordpress-pro',self.result()['selected'])
 def test_python(self):
  (self.p/'requirements.txt').write_text('fastapi>=0.1');self.assertIn('fastapi-expert',self.result()['selected'])
 def test_broken(self):
  (self.p/'composer.json').write_text('{');self.assertTrue(self.result()['project']['warnings'])
 def test_limits(self):
  (self.p/'package.json').write_text('x'*530000);self.assertTrue(self.result()['project']['warnings'])
 def test_links(self):
  (self.p/'package.json').symlink_to(self.p/'private');self.assertTrue(self.result()['project']['warnings'])
 def test_locks(self):
  self.write('package-lock.json',{});self.write('yarn.lock',{});self.assertTrue(self.result()['project']['warnings'])
