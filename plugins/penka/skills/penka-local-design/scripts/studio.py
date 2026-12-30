"""Penka offline studio. Python 3.10+, standard library only."""
import argparse, base64, hashlib, html, json, re, struct, tempfile
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter

ACTIONS = "code-to-design generate-design manage-design-system extract-design-md extract-static-html local-bundle react-components react-native walkthrough shadcn-ui react-vite-dashboard design-md enhance-prompt site-md site-loop taste-design".split()
escape=html.escape
def js(x):
    return json.dumps(x,ensure_ascii=False).replace('<',r'\u003c')

def put(name,data):
    if isinstance(data,bytes): (out/name).write_bytes(data)
    else: (out/name).write_text(data,encoding='utf8')

def source(name):
    p=(root/name).resolve(strict=True)
    if not p.is_relative_to(root) or not p.is_file() or any(x.startswith('.') for x in p.relative_to(root).parts):
        raise ValueError('Use a visible project file inside the brief directory')
    if p.stat().st_size>16000000: raise ValueError('File exceeds 16 MB')
    return p

def read(p): return p.read_text(encoding='utf8')
def asset(p):
    mime={'.png':'png','.jpg':'jpeg','.jpeg':'jpeg','.webp':'webp','.gif':'gif'}[p.suffix.lower()]
    return 'data:image/'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()

def ratio(a,b):
    def luminance(s):
        vals=[int(s[i:i+2],16)/255 for i in (1,3,5)]
        return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x,w in zip(vals,[.2126,.7152,.0722]))
    x,y=sorted([luminance(a),luminance(b)])
    return (y+.05)/(x+.05)

class Frozen(HTMLParser):
    allowed=set('html head body title div section main header footer aside p article figure figcaption nav span strong em small b bdi i br hr ul ol li dl dt dd h1 h2 h3 h4 h5 h6 table caption thead tbody tr th td style details summary pre code img button label a'.split())
    def __init__(self,p):
        super().__init__()
        self.base=p.parent
        self.skip=None
        self.tags=Counter()
        self.parts=['<!doctype html><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; img-src data:; base-uri \'none\'; form-action \'none\'"><meta name="viewport" content="width=device-width,initial-scale=1">']
    def css(self,text,folder):
        if re.search(r'@import|</style|@font-face',text,re.I): raise ValueError('Flatten CSS imports and remove font dependencies first')
        return re.sub(r"""url\(\s*['"]?([^'")]+)['"]?\s*\)""",lambda m:'url('+asset(source(folder/m[1].strip()))+')',text,flags=re.I)
    def handle_starttag(self,t,attrs):
        if self.skip:return
        if t in ('script','iframe','object','template','svg','textarea'):
            self.skip=t;return
        a=dict(attrs)
        if t=='link' and a.get('rel')=='stylesheet':
            p=source(self.base/a['href'])
            self.parts.append('<style>'+self.css(read(p),p.parent)+'</style>');return
        if t not in self.allowed:return
        self.tags[t]+=1
        keep={k:v for k,v in attrs if k in ('id','class','alt','lang','dir','width','height','colspan','rowspan','open','role','aria-label')}
        if a.get('style'):keep['style']=self.css(a['style'],self.base)
        if t=='img' and a.get('src'):keep['src']=asset(source(self.base/a['src']))
        self.parts.append('<'+t+''.join(' '+k+'="'+escape(v or '')+'"' for k,v in keep.items())+'>')
        self.styling=t=='style'
    def handle_endtag(self,t):
        if self.skip:
            if self.skip==t:self.skip=None
        elif t in self.allowed:
            self.parts.append('</'+t+'>')
            self.styling=False
    def handle_data(self,data):
        if not self.skip:self.parts.append(self.css(data,self.base) if getattr(self,'styling',False) else escape(data))

def snapshot():
    p=source(info['html'])
    if p.suffix.lower() not in ('.html','.htm'):raise ValueError('Static HTML required')
    h=Frozen(p);h.feed(read(p));h.close()
    if not any(h.tags[t] for t in ('main','p','section','h1','button','img','article','span','table')):
        raise ValueError('Provide rendered markup, not an empty app shell')
    put('snapshot.html',''.join(h.parts))
    put('structure.json',js(h.tags))

def extract():
    colors=Counter();props={};seen=[]
    for f in info['sources']:
        p=source(f)
        if p.suffix.lower() not in ('.css','.html','.vue','.svelte','.scss','.tsx','.jsx','.ts','.js'):raise ValueError('Unsupported design source')
        s=read(p)
        colors.update(re.findall(r'#[a-fA-F0-9]{6}\b',s.lower()))
        for k,v in re.findall(r'(--[\w-]+|font-size|font-family|border-radius|gap|padding|line-height)\s*:\s*([^;}\n]{1,90})',s):
            if k.startswith('--') and not re.fullmatch(r'#[\da-fA-F]{3,8}|[\d.]+(?:px|rem|em|%)?',v.strip()):continue
            if re.fullmatch(r"""[\w\s.,#%'"-]+""",v):props.setdefault(k,Counter())[v]+=1
        seen.append(p.name)
    put('observed.json',js(dict(colors=colors,properties=props,files=seen)))
    return '\n## Observed literals (confirm roles against rendered screens)\n'+'\n'.join('- '+k+' — '+', '.join(f'{v} × {n}' for v,n in c.most_common(10)) for k,c in [('Palette',colors),*props.items()])

def token_css(tokens):
    return ':root{'+''.join('--'+k+':'+v+';' for k,v in tokens.items())+'}'

def design(observed=''):
    put('tokens.css',token_css(tokens))
    put('DESIGN.md',f"""# {title}
{info.get('tone','Let content lead. Keep one primary action per view.')}
## Proposed roles
"""+'\n'.join(f'- {k} = {v}' for k,v in tokens.items())+f"""
## Layout
{direction} / {language}. Logical start padding. Wrap navigation. Stack at 40rem.
Heading 2–4rem, body 1rem at 1.65 line height. Shared card baseline and consistent inner gaps.
## Interaction
Keep focus visible. Preserve input after errors. Announce loading and empty results.
Respect reduced motion. Check long translations at 320px and 200% zoom.
"""+observed)

def site():
    put('SITE.md','# '+title+'\n'+brief+'\n\n'+info.get('audience','Audience to confirm')+'\n\n'+'\n'.join(f"- {p['slug']}.html · {p['title']} — {p['body']}" for p in pages)+'\n\nVerify each navigation target, back action, empty and error states, keyboard and RTL.')
    put('PROMPT.md',f"""Design {title} for {info.get('audience','the stated audience')} in {language} ({direction}).
{brief}
Lead with {pages[0]['title']}. Use {tokens['accent']} for the primary action and a {tokens['gap']} rhythm.
Preserve the following tasks and their order: """+' → '.join(p['title'] for p in pages)+"""
Propose three distinct compositions. Check keyboard access, destructive actions, pending states, empty results and recovery. No invented testimonials or metrics. Test 320px, 768px and wide screens.""")

def render():
    css=token_css(tokens)+"""
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:var(--paper);font:1rem/1.65 system-ui,sans-serif;overflow-wrap:anywhere}
main{width:min(92%,70rem);margin:auto;padding:2rem 0}nav,header,footer{display:flex;align-items:center;justify-content:space-between;gap:1rem;flex-wrap:wrap}
nav{justify-content:start}a{color:inherit;text-underline-offset:.45em}a:focus-visible,select:focus-visible{outline:3px solid var(--accent);outline-offset:4px}
select{font:inherit;background:var(--paper);color:var(--ink);padding:.45rem;border:1px solid;border-radius:var(--radius)}
article{padding:clamp(1.3rem,5vw,5rem);margin-block:2rem;background:linear-gradient(125deg,transparent 50%,color-mix(in srgb,var(--accent) 12%,transparent));border:1px solid var(--accent);border-radius:var(--radius)}
h1{font-size:clamp(2rem,6vw,4rem);line-height:1.28;margin:.5em 0;letter-spacing:normal}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,14rem),1fr));gap:var(--gap);margin-block:2rem}
aside{padding:1.25rem;border-inline-start:4px solid var(--accent);background:color-mix(in srgb,var(--accent) 7%,transparent)}
strong{display:block;font-size:1.6rem;font-variant-numeric:tabular-nums}
footer a{color:var(--paper);background:var(--accent);padding:.65rem 1.4rem;border-radius:var(--radius)}
img{width:100%;max-height:23rem;object-fit:contain}
[data-view=journal] article{border:0;border-block:3px double;padding-inline:0;background:none;border-radius:0}
[data-view=journal] h1{font-family:Georgia,serif;max-width:18ch}
[data-view=journal] section{grid-template-columns:1fr}
[data-view=journal] aside{display:flex;justify-content:space-between;gap:1em;flex-wrap:wrap;background:none;border:0;border-bottom:1px solid}
[data-view=compact] article{margin-block:1rem;padding:1rem;background:none}
[data-view=compact] h1{font-size:1.7rem}
[data-view=compact] section{gap:.4rem}
[data-view=compact] aside{padding:.75rem}
@media(min-width:55rem){[data-view=compact] main{display:grid;grid-template-columns:14rem 1fr;gap:2rem}[data-view=compact] header{align-content:start;flex-direction:column;justify-content:start;align-items:start}[data-view=compact] nav{flex-direction:column;align-items:start}}
@media(max-width:40rem){section{grid-template-columns:1fr}footer a{width:100%;text-align:center}}
"""
    nav=''.join(f'<a href="{p["slug"]}.html">{escape(p["title"])}</a>' for p in pages)
    for i,p in enumerate(pages):
        nxt=pages[(i+1)%len(pages)]
        cards=''.join('<aside>'+escape(k)+'<strong>'+escape(str(v))+'</strong></aside>' for k,v in p.get('cards',{}).items())
        image='<img alt="'+escape(p['title'])+'" src="'+asset(source(p['image']))+'">' if p.get('image') else ''
        menu=['چیدمان','آزاد','نشریه','فشرده'] if language=='fa' else ['Layout','Studio','Journal','Compact']
        put(p['slug']+'.html',f"""<!doctype html><html dir="{direction}" lang="{language}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(p['title'])}</title><style>{css}</style><body><main><header><b>{escape(title)}</b><nav>{nav}</nav><label>{menu[0]} <select><option value="studio">{menu[1]}</option><option value="journal">{menu[2]}</option><option value="compact">{menu[3]}</option></select></label></header><div><article><small>{i+1:02} / {len(pages):02}</small><h1>{escape(p['title'])}</h1><p>{escape(p['body'])}</p>{image}</article><section>{cards}</section><footer><a href="{nxt['slug']}.html">{escape(nxt['title'])}</a></footer></div></main><script>
const picker=document.querySelector('select')
function layout(){{document.body.dataset.view=picker.value;document.querySelectorAll('a').forEach(a=>a.hash=picker.value)}}
if(['compact','journal'].includes(location.hash.slice(1)))picker.value=location.hash.slice(1)
picker.onchange=layout;layout()
</script></body></html>""")
    put('routes.json',js([p['slug']+'.html' for p in pages]))

def components():
    data=js([dict(title=p['title'],body=p['body'],cards=[(k,str(v)) for k,v in p.get('cards',{}).items()]) for p in pages])
    shared="""import * as React from 'react'
const pages = """+data+"""
export default function App(){
 const [index,show]=React.useState(0)
 const page=pages[index]
"""
    web=""" return <main dir="DIRECTION" style={{padding:20,background:'PAPER',color:'INK'}}>
 <nav style={{display:'flex',flexWrap:'wrap',gap:12}}>{pages.map((p,i)=><button key={i} aria-pressed={i===index} onClick={()=>show(i)}>{p.title}</button>)}</nav>
 <h1>{page.title}</h1><p>{page.body}</p>
 <section style={{display:'grid',gap:16,gridTemplateColumns:'repeat(auto-fit,minmax(min(100%,14rem),1fr))'}}>
 {page.cards.map(([label,value])=><article key={label} style={{padding:16,borderInlineStart:'4px solid ACCENT'}}>{label}<strong style={{display:'block'}}>{value}</strong></article>)}
 </section></main>
}
"""
    native=""" return <ScrollView contentContainerStyle={s.root}>
 <View style={s.row}>{pages.map((p,i)=><Pressable key={i} accessibilityRole="button" accessibilityState={{selected:index===i}} onPress={()=>show(i)} style={s.action}><Text style={{color:'PAPER'}}>{p.title}</Text></Pressable>)}</View>
 <Text accessibilityRole="header" style={s.title}>{page.title}</Text><Text style={s.text}>{page.body}</Text>
 {page.cards.map(([k,v])=><View key={k} style={s.card}><Text style={s.text}>{k}</Text><Text style={s.title}>{v}</Text></View>)}
 </ScrollView>
}
const s=StyleSheet.create({root:{direction:'DIRECTION',padding:20,backgroundColor:'PAPER',flexGrow:1},
 row:{flexDirection:'row',flexWrap:'wrap'},action:{backgroundColor:'ACCENT',padding:14,margin:4,minHeight:48},
 title:{fontSize:26,fontWeight:'700',marginVertical:14,color:'INK'},text:{fontSize:17,color:'INK'},
 card:{borderStartWidth:4,borderColor:'ACCENT',padding:16,marginTop:16}})
"""
    def color(s):
        return s.replace('DIRECTION',direction).replace('PAPER',tokens['paper']).replace('INK',tokens['ink']).replace('ACCENT',tokens['accent'])
    put('App.tsx',shared+color(web))
    put('Native.tsx',"import {ScrollView,View,Pressable,Text,StyleSheet} from 'react-native'\n"+shared+color(native))
    put('WithUI.tsx',"import {Button} from '@/components/ui/button'\n"+shared+color(web).replace('<button ','<Button ').replace('</button>','</Button>'))
    put('main.tsx',"""import * as React from 'react'
import {createRoot} from 'react-dom/client'
import App from './App'
createRoot(document.getElementById('root')!).render(<App/>)
""")
    put('vite-entry.html','<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><div id="root"></div><script type="module" src="./main.tsx"></script>')

def walkthrough():
    # A silent MJPEG AVI. Store a single JPEG per frame without decoding pixels.
    def uint(n):return struct.pack('<I',n)
    def chunk(tag,data):return tag+uint(len(data))+data+b'\0'*(len(data)%2)
    def dims(f):
        if f[:2]!=b'\xff\xd8' or f[-2:]!=b'\xff\xd9':raise ValueError('JPEG frames required')
        i=2
        while i<len(f)-8 and f[i]==255:
            if f[i+1] in (192,194):return struct.unpack('>HH',f[i+5:i+9])
            i+=2+int.from_bytes(f[i+2:i+4],'big')
        raise ValueError('Invalid JPEG')
    if not 1<=len(info['frames'])<=30:raise ValueError('Use 1–30 frames')
    frames=[]
    for f in info['frames']:
        frames.append(source(f).read_bytes())
        if sum(map(len,frames))>32000000:raise ValueError('Maximum 32 MB combined JPEG input')
    h,w=dims(frames[0])
    if not 0<max(h,w)<=8192 or not min(h,w) or any(dims(f)!=(h,w) for f in frames):raise ValueError('Use matching sizes up to 8192px')
    n=len(frames);m=max(map(len,frames))
    avih=chunk(b'avih',struct.pack('<14I',2000000,m,0,16,n,0,1,m,w,h,0,0,0,0))
    strh=chunk(b'strh',struct.pack('<4s4sIHH8I4h',b'vids',b'MJPG',0,0,0,0,2,1,0,n,m,0xffffffff,0,0,0,w,h))
    strf=chunk(b'strf',struct.pack('<IiiHH4sIiiII',40,w,h,1,24,b'MJPG',w*h*3,0,0,0,0))
    hdr=chunk(b'LIST',b'hdrl'+avih+chunk(b'LIST',b'strl'+strh+strf))
    movie=bytearray(b'movi');index=b''
    for f in frames:
        index+=struct.pack('<4sIII',b'00dc',16,len(movie),len(f))
        movie.extend(chunk(b'00dc',f))
    put('tour.avi',chunk(b'RIFF',b'AVI '+hdr+chunk(b'LIST',movie)+chunk(b'idx1',index)))
    for i,f in enumerate(frames):put(f'step-{i}.jpg',f)
    put('Tour.tsx',"""import * as React from 'react'
import {Img,staticFile,useCurrentFrame,useVideoConfig} from 'remotion'
export function Tour(){
 const frame=useCurrentFrame(), {fps}=useVideoConfig()
 const step=Math.min("""+str(n-1)+""",Math.floor(frame/(2*fps)))
 return <Img style={{width:'100%',height:'100%',objectFit:'contain'}} src={staticFile('step-'+step+'.jpg')}/>
}
""")

def run(action):
    if action=='walkthrough':return walkthrough()
    if action=='local-bundle':
        import zipfile
        with zipfile.ZipFile(out/'handoff.zip','w',zipfile.ZIP_DEFLATED) as z:
            hashes={}
            for name in info['assets']:
                f=source(name)
                if f.suffix.lower() not in {'.webp','.jpg','.jpeg','.png','.gif','.html','.css','.md'}:raise ValueError('Unsupported handoff asset')
                key=f.relative_to(root).as_posix()
                if key in hashes:continue
                data=f.read_bytes();hashes[key]=hashlib.sha256(data).hexdigest();z.writestr(key,data)
            if not hashes:raise ValueError('No assets')
            z.writestr('inventory.json',js(hashes))
        return
    if action in ('extract-static-html','code-to-design'):
        snapshot()
        if action=='extract-static-html':return
    observed=extract() if action in ('extract-design-md','code-to-design') else ''
    design(observed)
    if action in ('extract-design-md','design-md'):return
    if action=='code-to-design':
        theme='<style>'+token_css(tokens)+' body{color:var(--ink);background:var(--paper)} a,button{color:var(--accent)}</style>'
        put('board.html',read(out/'snapshot.html')+theme)
        return
    site()
    if action in ('enhance-prompt','site-md'):return
    render()
    if action=='manage-design-system':
        for f in out.glob('*.html'):
            put(f.name,read(f).replace('<style>'+token_css(tokens),'<link rel="stylesheet" href="tokens.css"><style>',1))
    if action in ('react-components','react-native','react-vite-dashboard','shadcn-ui'):components()
    if action=='taste-design':
        put('REVIEW.md','## Review each variant\nChoose Studio for a single action, Journal for narrative, Compact for repeated tasks. Check brand fit, hierarchy, alignment, reading order, long labels, and focus visibility.\n\n'+
            '\n'.join(f'{k} on paper: {ratio(tokens[k],tokens["paper"]):.2f}:1' for k in ['ink','accent']))

def main():
    global root,info,title,brief,pages,direction,language,tokens,out
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action',choices=ACTIONS);cli.add_argument('brief',type=Path);cli.add_argument('output',type=Path)
    args=cli.parse_args()
    root=args.brief.resolve().parent
    info=json.loads(read(args.brief))
    title=info['title'];brief=info.get('brief',title)
    language=info.get('language','en');direction=info.get('direction','rtl' if language in ('fa','ar','he','ur') else 'ltr')
    if direction not in ('rtl','ltr') or not re.fullmatch('[a-zA-Z-]{2,20}',language):raise ValueError('Invalid language or direction')
    pages=info.get('pages',[dict(slug='index',title=title,body=brief)])
    if not pages or len(pages)>60 or len({p['slug'] for p in pages})!=len(pages):raise ValueError('Use 1–60 distinct page slugs')
    for p in pages:
        if not re.fullmatch('[a-z][a-z0-9-]{0,62}',p['slug']) or p['slug'] in ('vite-entry','snapshot'):raise ValueError('Invalid page slug')
    tokens={'paper':'#faf9f6','ink':'#151d30','accent':'#5136bc','radius':'20px','gap':'16px'}
    for k,v in info.get('tokens',{}).items():
        if k not in tokens or not re.fullmatch(r'\d{1,2}px' if k in ('radius','gap') else r'#[a-fA-F0-9]{6}',v):raise ValueError('Invalid token')
        tokens[k]=v
    if min(ratio(tokens[k],tokens['paper']) for k in ('ink','accent'))<4.5:raise ValueError('Choose darker or lighter text against paper')
    if args.output.exists() or args.output.is_symlink():raise FileExistsError('Choose a new output directory')
    args.output.parent.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=args.output.parent) as tmp:
        out=Path(tmp)/'result';out.mkdir()
        run(args.action)
        out.rename(args.output)
if __name__=='__main__':main()
