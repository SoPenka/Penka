"""OpenSSL 3.5+ local interoperability tests. No production keys or external network."""
import json,subprocess,tempfile,os,socket,time,hmac
from pathlib import Path
def run(*cmd,data=None):
    return subprocess.run(['openssl',*cmd],cwd=root,input=data,capture_output=True,timeout=25,check=True).stdout
def kem():
    run('genpkey','-algorithm','ML-KEM-768','-out','key')
    run('pkey','-in','key','-pubout','-out','pub')
    run('pkeyutl','-encap','-pubin','-inkey','pub','-out','capsule','-secret','one')
    run('pkeyutl','-decap','-inkey','key','-in','capsule','-out','two')
    a,b=[(root/k).read_bytes() for k in ('one','two')]
    return len(a)==32 and hmac.compare_digest(a,b)
def sign(algorithm):
    run('genpkey','-algorithm',algorithm,'-out','signing')
    run('pkey','-in','signing','-pubout','-out','verify')
    (root/'sample').write_bytes(b'Penka local test')
    run('pkeyutl','-sign','-rawin','-inkey','signing','-in','sample','-out','sig')
    args=('pkeyutl','-verify','-rawin','-pubin','-inkey','verify','-in','sample','-sigfile','sig')
    run(*args)
    (root/'sample').write_bytes(b'Changed sample')
    try:run(*args)
    except subprocess.CalledProcessError as e:return e.returncode==1
    return False
def hybrid():
    run('req','-new','-newkey','ec','-pkeyopt','ec_paramgen_curve:prime256v1','-nodes','-x509','-days','1',
        '-subj','/CN=localhost','-addext','subjectAltName=DNS:localhost','-keyout','tls.key','-out','tls.crt')
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0))
        endpoint='127.0.0.1:'+str(sock.getsockname()[1])
    options=['-tls1_3','-groups','X25519MLKEM768']
    server=subprocess.Popen(['openssl','s_server','-quiet','-www','-accept',endpoint,'-cert','tls.crt','-key','tls.key',*options],
                             cwd=root,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for i in range(10):
            time.sleep(.1)
            if server.poll() is not None:return False
            try:
                reply=run('s_client','-connect',endpoint,'-CAfile','tls.crt','-verify_hostname','localhost','-verify_return_error','-quiet',*options,data=b'GET / HTTP/1.0\r\n\r\n')
                return b'200 ok' in reply.lower()
            except subprocess.CalledProcessError:continue
        return False
    finally:
        server.terminate()
        server.wait(timeout=5)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        results={}
        for name,check in [('ML-KEM-768',kem),('ML-DSA-65',lambda:sign('ML-DSA-65')),('SLH-DSA-SHA2-128s',lambda:sign('SLH-DSA-SHA2-128s')),('TLS1.3 X25519MLKEM768',hybrid)]:
            try:results[name]='pass' if check() else 'failed'
            except (OSError,subprocess.SubprocessError):results[name]='failed or unavailable'
        print(json.dumps(results))
        raise SystemExit(int(any(v!='pass' for v in results.values())))
