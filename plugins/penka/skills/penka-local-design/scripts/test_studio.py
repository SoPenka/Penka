import json, tempfile, subprocess, sys, unittest, zipfile
from pathlib import Path
import studio

class Local(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        here=Path(__file__).parent
        self.data=json.loads((here/'example.json').read_text(encoding='utf8'))
        (self.root/'example.html').write_text('<main><h1>Home</h1><script>bad()</script></main>',encoding='utf8')

    def build(self,action,ok=True):
        src=self.root/'input.json'
        src.write_text(json.dumps(self.data),encoding='utf8')
        dest=self.root/action
        result=subprocess.run([sys.executable,'-B',studio.__file__,action,src,dest],capture_output=True,timeout=10)
        self.assertEqual(result.returncode==0,ok,result.stderr[-200:])
        return dest

    def test_outputs(self):
        for action in studio.ACTIONS:
            if action=='walkthrough':continue
            dest=self.build(action)
            self.assertTrue(list(dest.iterdir()))
            if (dest/'snapshot.html').exists():
                self.assertNotIn('bad()', (dest/'snapshot.html').read_text(encoding='utf8'))
            if (dest/'handoff.zip').exists():
                with zipfile.ZipFile(dest/'handoff.zip') as z:self.assertEqual(set(z.namelist()),{'example.html','inventory.json'})

    def test_boundaries(self):
        self.data['assets']=['../private.txt']
        self.assertFalse(self.build('local-bundle',False).exists())
        self.data['frames']=['example.html']
        self.assertFalse(self.build('walkthrough',False).exists())
        self.data['tokens']['accent']='#ffffff'
        self.assertFalse(self.build('taste-design',False).exists())

    def test_preserve(self):
        self.build('site-loop')
        self.build('site-loop',False)

if __name__=='__main__':unittest.main()
