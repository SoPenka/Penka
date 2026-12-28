"""Scan a generated image with a trusted FreshClam database directory."""
from pathlib import Path
import tempfile,io,sys
from PIL import Image
from image_store import put

def verify(directory):
    db=Path(directory).resolve(strict=True)
    for name in ('main','daily','bytecode'):
        if not any((db/(name+suffix)).is_file() for suffix in ('.cvd','.cld')):
            raise ValueError('Missing database '+name)
    with tempfile.TemporaryDirectory() as root:
        buf=io.BytesIO()
        Image.new('RGB',(16,16),'blue').save(buf,'PNG')
        buf.seek(0)
        path=Path(root)/put(buf,root,signature_db=db)
        with Image.open(path) as result:
            result.verify()
if __name__=='__main__':
    if len(sys.argv)!=2:sys.exit('Supply the trusted FreshClam directory')
    verify(sys.argv[1])
    print('PASS official database scan and image rewrite')
