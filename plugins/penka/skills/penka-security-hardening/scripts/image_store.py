"""Private JPEG/PNG ingestion example. Bind resulting keys to owners in the app."""
import io,os,secrets,stat,warnings,subprocess
from pathlib import Path
from PIL import Image
def put(stream,directory,*,require_scan=True,signature_db=None):
    dest=Path(directory)
    if dest.is_symlink() or not dest.is_dir() or dest.stat().st_mode & 0o077:raise ValueError('use a private directory outside the web root')
    limit=8*1024**2
    buf=bytearray()
    while len(buf)<=limit:
        chunk=stream.read(min(65536,limit+1-len(buf)))
        if chunk==b'':break
        if not isinstance(chunk,bytes):raise ValueError('blocking binary stream required')
        buf.extend(chunk)
    raw=bytes(buf)
    if not raw or len(raw)>8*1024**2:raise ValueError('size')
    if require_scan:
        command=['clamscan','--no-summary','--alert-exceeds-max=yes']
        if signature_db is None or Path(signature_db).is_dir():
            command.extend(["--official-db-only=yes","--fail-if-cvd-older-than=2"])
        if signature_db is not None:
            db=Path(signature_db).resolve(strict=True)
            command.append('--database='+str(db))
        subprocess.run(command+['-'],input=raw,timeout=30,check=True,capture_output=True)
    with warnings.catch_warnings():
        warnings.simplefilter('error',Image.DecompressionBombWarning)
        with Image.open(io.BytesIO(raw),formats=('JPEG','PNG')) as im:
            if im.width*im.height>12000000 or getattr(im,'n_frames',1)!=1:raise ValueError('dimensions or animation')
            im.verify()
        with Image.open(io.BytesIO(raw),formats=('JPEG','PNG')) as im:
            clean=im.convert('RGBA')
            clean.info.clear()
            key=secrets.token_urlsafe(32)+'.png'
            path=dest/key
            fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
            try:
                with os.fdopen(fd,'wb') as f:clean.save(f,'PNG')
            except BaseException:
                path.unlink(missing_ok=True)
                raise
            return key
