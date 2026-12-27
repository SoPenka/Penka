"""Export selected faces for a project using only Python 3."""
from pathlib import Path
import argparse,json,base64,hashlib
root=Path(__file__).resolve().parent/'assets'
catalog=json.loads((root/'catalog.json').read_text())
def export(name,weights,out,inline=False,permitted=False):
    family=catalog[name]
    if family['check_permission'] and not permitted:
        raise ValueError('Check project-specific permission before export: '+name)
    dest=Path(out)/name
    faces=[catalog[name]['faces'][str(w)] for w in dict.fromkeys(weights)]
    dest.mkdir(parents=True,exist_ok=True)
    notes=family['notices']+[(root/f).read_text() for f in family['licenses']]
    notice='\n\n'.join(notes) or 'No license metadata supplied. Keep the project license with this font.'
    css=['/* '+notice.replace('*/','* /')+' */']
    for w,face in zip(dict.fromkeys(weights),faces):
        filename=face['file']
        data=(root/filename).read_bytes()
        if hashlib.sha256(data).hexdigest() != face['sha256']:
            raise ValueError('Font integrity check failed: '+filename)
        ext=filename.split('.')[-1]
        url='./'+filename
        if inline:
            url='data:font/'+ext+';base64,'+base64.b64encode(data).decode()
        else:
            (dest/filename).write_bytes(data)
        fmt='truetype' if ext=='ttf' else ext
        css.append(f"@font-face{{font-family:'{name}';font-weight:{w};font-style:normal;font-display:swap;src:url('{url}') format('{fmt}')}}")
    (dest/'fonts.css').write_text('\n'.join(css),encoding='utf-8')
    return dest/'fonts.css'
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('face',choices=sorted(catalog))
    p.add_argument('out')
    p.add_argument('weights',type=int,nargs='+')
    p.add_argument('--inline',action='store_true')
    p.add_argument('--permitted',action='store_true')
    a=p.parse_args()
    print(export(a.face,a.weights,a.out,a.inline,a.permitted))
