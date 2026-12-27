"""Generate a Persian Markdown snapshot from local evidence."""
import argparse,ast,json,re,subprocess
from pathlib import Path
from inventory import inventory
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('project',type=Path)
a=p.parse_args()
root=a.project.resolve()
report=inventory(root)
def clean(value):
    return re.sub(r'[^\w./:@ -]','_',value)[:180]
def section(title,items):
    print('\n## '+title+'\n')
    for item in sorted(set(items)) or ['موردی شناسایی نشد']:
        print('- `'+clean(item)+'`')
setup=[]
if (root/'package-lock.json').is_file(): setup.append('npm ci')
if (root/'requirements.txt').is_file(): setup.append('python -m pip install -r requirements.txt')
if (root/'go.mod').is_file(): setup.append('go mod download')
pkg=root/'package.json'
if pkg.is_file() and not pkg.is_symlink() and pkg.stat().st_size<524288:
    scripts=json.loads(pkg.read_text()).get('scripts',{})
    setup.extend('npm run '+k for k in ('dev','test','build','start') if k in scripts)
edges=[];routes=[];skipped=[]
for name in report['files']:
    file=root/name
    if file.suffix not in ('.py','.ts','.js','.tsx','.jsx'):continue
    if file.stat().st_size>524288:skipped.append(name);continue
    src=file.read_text(errors='replace')
    if file.suffix=='.py':
        try: tree=ast.parse(src)
        except SyntaxError: skipped.append(name);continue
        for n in ast.walk(tree):
            if isinstance(n,ast.ImportFrom):edges.append(name+' -> '+'.'*n.level+(n.module or ''))
            if isinstance(n,ast.Import):edges.extend(name+' -> '+e.name for e in n.names)
    else:
        edges.extend(name+' -> '+m for m in re.findall(r"""(?:from\s+|require\(\s*)['"]([\w./@-]+)['"]""",src))
    for method,url in re.findall(r"""(?:app|router|api)\.(get|put|post|patch|delete)\(\s*['"](/[\w/{}:.-]*)['"]""",src):
        routes.append(method.upper()+' '+url+' @ '+name)
    routes.extend('PATH '+u+' @ '+name for u in re.findall(r"""self\.path\s*==\s*['"](/[\w/.-]*)['"]""",src))
print('# گزارش پروژه\n\nتحلیل ایستای محدود به فایل‌های پایتون و جاوااسکریپت و تایپ‌اسکریپت. مسیرها و دستورها نیاز به تأیید دارند.')
if report['truncated']:print('فهرست ناقص است.')
section('راه‌اندازی و آزمون پیشنهادی',setup)
section('ارتباط فایل و ماژول',edges)
section('مسیرهای احتمالی API',routes)
section('فایل‌های ردشده',skipped)
try:
    changes=subprocess.check_output(['git','-C',root,'diff','--name-status','HEAD','--','.'],timeout=8,stderr=subprocess.DEVNULL).decode().splitlines()
    section('تغییرات فایل‌های ردیابی‌شده نسبت به آخرین کامیت',[{'M':'ویرایش','D':'حذف','A':'افزودن'}.get(c[0],'تغییر')+' '+c[2:] for c in changes])
except (OSError,subprocess.SubprocessError):print('گزارش گیت در دسترس نیست.')
