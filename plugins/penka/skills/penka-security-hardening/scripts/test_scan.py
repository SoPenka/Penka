"""Use the real local scanner with a deliberately marked, harmless PNG fixture."""
from image_store import put
from PIL import Image
from pathlib import Path
import tempfile,hashlib,io,subprocess,unittest

def sample(color):
    data=io.BytesIO()
    Image.new('RGB',(16,16),color).save(data,'PNG')
    return data.getvalue()

class Scan(unittest.TestCase):
    def test_scanner(self):
        with tempfile.TemporaryDirectory() as name:
            folder=Path(name)
            marked=sample('green')
            db=folder/'sample.hsb'
            db.write_text(hashlib.sha256(marked).hexdigest()+':'+str(len(marked))+':Penka.TestImage\n')
            with self.assertRaises(subprocess.CalledProcessError) as raised:
                put(io.BytesIO(marked),folder,signature_db=db)
            self.assertEqual(raised.exception.returncode,1)
            self.assertFalse(list(folder.glob('*.png')))
            file=put(io.BytesIO(sample('blue')),folder,signature_db=db)
            with Image.open(folder/file) as img:self.assertEqual(img.size,(16,16))
if __name__=='__main__':unittest.main()
