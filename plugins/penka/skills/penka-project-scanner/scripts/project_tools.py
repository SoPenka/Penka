"""Read-only inventory and patch packaging. Never applies a patch."""
import argparse, hashlib, json, os, re, stat, sys, zipfile
from pathlib import Path
from contextlib import contextmanager
EXCLUDED={'.git','node_modules','.venv','venv','vendor','__pycache__','secrets','credentials','.next','dist','build','.cache','.aws','.ssh','.pytest_cache'}
SECRET_NAMES={'wp-config.php','credentials.json','secrets.json','.npmrc','.netrc','id_rsa','id_ed25519','service-account.json'}
SECRET_SUFFIXES={'.pem','.key','.pfx','.p12','.jks','.kdbx'}
MAX_FILE=64*1024*1024
def valid_rel(s):
    return isinstance(s,str) and bool(s) and not any(c in s for c in ('\\','\x00',':')) and not s.startswith('/') and all(p not in ('','.','..') for p in s.split('/'))
def excluded(name):
    low=name.lower()
    return low in EXCLUDED or low in SECRET_NAMES or low.startswith('.env') or Path(low).suffix in SECRET_SUFFIXES
@contextmanager
def open_safe(root,key):
    if not valid_rel(key) or any(excluded(x) for x in key.split('/')): raise ValueError(f"unsafe path: {key}")
    p=root.joinpath(*key.split('/'))
    if p.resolve()!=p or not p.is_relative_to(root): raise ValueError(f"symlink: {key}")
    flags=os.O_RDONLY|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_NONBLOCK',0)|getattr(os,'O_BINARY',0)
    # POSIX: open each path component relative to a pinned directory FD.
    # Windows fallback: precheck resolved path, regular-file check, and detect
    # changes by stat; not resistant to an adversarial concurrent rename.
    if os.open in os.supports_dir_fd and hasattr(os,'O_DIRECTORY') and hasattr(os,'O_NOFOLLOW'):
        fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:
            parts=key.split('/')
            for part in parts[:-1]:
                nextfd=os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd)
                os.close(fd);fd=nextfd
            filefd=os.open(parts[-1],flags,dir_fd=fd)
        finally:os.close(fd)
    else:filefd=os.open(p,flags)
    with os.fdopen(filefd,'rb') as f:
        st=os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode) or st.st_size>MAX_FILE: raise ValueError(f"unsupported file: {key}")
        yield f
        end=os.fstat(f.fileno())
        if (st.st_size,st.st_mtime_ns,st.st_ctime_ns)!=(end.st_size,end.st_mtime_ns,end.st_ctime_ns):raise ValueError(f"file changed during read: {key}")
def stream_entry(root,key,dest=None):
    h=hashlib.sha256();size=0
    with open_safe(root,key) as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            size+=len(chunk)
            if size>MAX_FILE:raise ValueError(f"oversized file: {key}")
            h.update(chunk)
            if dest is not None:dest.write(chunk)
    return {'sha256':h.hexdigest(),'bytes':size}
def read_file(root,key):
    with open_safe(root,key) as f:return f.read(MAX_FILE+1)
def entry(data): return {'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)}
def fail_walk(error):raise error
def inventory(root):
    now={}; skipped=[]
    for parent,dirs,files in os.walk(root,followlinks=False,onerror=fail_walk):
        for d in list(dirs):
            p=Path(parent)/d
            if excluded(d) or p.is_symlink(): dirs.remove(d); skipped.append(p.relative_to(root).as_posix()+'/')
        for f in sorted(files):
            p=Path(parent)/f; key=p.relative_to(root).as_posix()
            if excluded(f) or p.is_symlink() or not p.is_file(): skipped.append(key); continue
            now[key]=stream_entry(root,key)
    return dict(sorted(now.items())),sorted(skipped)
def baseline(path):
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    files=data['files']
    if not isinstance(files,dict): raise ValueError("invalid inventory")
    for k,v in files.items():
        if not valid_rel(k) or any(excluded(x) for x in k.split('/')) or not isinstance(v,dict) or not re.fullmatch(r'[0-9a-f]{64}',str(v.get('sha256',''))) or type(v.get('bytes')) is not int or v['bytes']<0: raise ValueError(f"invalid baseline entry: {k}")
    return files
def changes(old,new):
    return {'added':sorted(new.keys()-old.keys()),'removed':sorted(old.keys()-new.keys()),'modified':sorted(k for k in old.keys()&new.keys() if old[k]!=new[k])}
def write_patch(root,output,old,new,delta):
    # Exclusive creation; clean up only our own incomplete output.
    with output.open('xb') as f:
        try:
            with zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED) as z:
                for k in delta['added']+delta['modified']:
                    with z.open('files/'+k,'w') as dest:
                        observed=stream_entry(root,k,dest)
                    if observed!=new[k]: raise ValueError(f"file changed during packaging: {k}")
                z.writestr('manifest.json',json.dumps({'format':'penka-patch/v2','changes':delta,'before':old,'after':new},indent=2))
            after,_=inventory(root)
            if after!=new:raise ValueError('project changed while packaging; retry from a stable snapshot')
        except BaseException:
            f.close(); output.unlink(); raise
def verify_archive(path):
    # No extraction. Reject extra or duplicate ZIP members and verify hashes.
    try:
        with zipfile.ZipFile(path) as z:
            names=z.namelist()
            if len(names)!=len(set(names)) or 'manifest.json' not in names:return False
            if z.getinfo('manifest.json').file_size>64*1024*1024:return False
            m=json.loads(z.read('manifest.json'))
            if m.get('format')!='penka-patch/v2':return False
            old,new=m['before'],m['after']
            for inventory_map in (old,new):
                if not isinstance(inventory_map,dict):return False
                for k,v in inventory_map.items():
                    if not valid_rel(k) or any(excluded(x) for x in k.split('/')) or not isinstance(v,dict) or not re.fullmatch(r'[0-9a-f]{64}',str(v.get('sha256',''))) or type(v.get('bytes')) is not int or not 0<=v['bytes']<=MAX_FILE:return False
            delta=changes(old,new)
            if m['changes']!=delta:return False
            expected={'manifest.json', *('files/'+k for k in delta['added']+delta['modified'])}
            if set(names)!=expected:return False
            for key in delta['added']+delta['modified']:
                info=z.getinfo('files/'+key)
                if info.file_size!=new[key]['bytes']:return False
                h=hashlib.sha256()
                with z.open(info) as file:
                    for chunk in iter(lambda:file.read(1024*1024),b''):h.update(chunk)
                if h.hexdigest()!=new[key]['sha256']:return False
            return True
    except (OSError,ValueError,TypeError,KeyError,AttributeError,zipfile.BadZipFile,RuntimeError):return False
def main(argv=None):
    args=sys.argv[1:] if argv is None else argv
    if args and args[0]=='verify-archive':
        if len(args)!=2:raise SystemExit('usage: project_tools.py verify-archive PATCH.zip')
        ok=verify_archive(args[1]);print(json.dumps({'passed':ok}));return int(not ok)

    p=argparse.ArgumentParser(); p.add_argument('action',choices=['scan','diff','patch','verify','checkpoint']); p.add_argument('root'); p.add_argument('--baseline'); p.add_argument('--output',required=True); a=p.parse_args(argv)
    root=Path(a.root).resolve(); out=Path(a.output).absolute()
    if not root.is_dir() or out.resolve().is_relative_to(root) or out.exists(): p.error("valid root and new output outside root required")
    try:
        now,skipped=inventory(root); old={}
        if a.action in {'diff','patch','verify'}:
            if not a.baseline: p.error('--baseline required')
            old=baseline(a.baseline)
        delta=changes(old,now)
        if a.action=='patch': write_patch(root,out,old,now,delta)
        else:
            with out.open('x',encoding='utf-8') as f: json.dump({'files':now,'excluded':skipped,'changes':delta if a.baseline else None},f,indent=2)
        return int(a.action=='verify' and any(delta.values()))
    except (OSError,ValueError,KeyError,TypeError) as e: p.error(str(e))
if __name__=='__main__': sys.exit(main())
