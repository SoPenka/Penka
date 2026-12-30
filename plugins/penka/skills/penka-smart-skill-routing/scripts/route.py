"""Deterministic bilingual routing suggestions; not a host skill loader."""
import argparse, json, re, unicodedata
from pathlib import Path
RULES = [
 ('penka-code-to-design',108,'code to design|تبدیل کد به طرح'),
 ('penka-local-design',108,'generate design|تولید طرح محلی|طراحی چند نسخه'),
 ('penka-theme-manager',108,'manage design system|مدیریت تم سایت'),
 ('penka-source-tokens',108,'extract design md|استخراج توکن طراحی|استخراج زبان طراحی'),
 ('penka-static-snapshot',108,'extract static html|html snapshot|خروجی مستقل صفحه|اسنپ شات سایت'),
 ('penka-design-handoff',108,'local bundle|design handoff|بسته تحویل طراحی|upload to stitch'),
 ('penka-react-export',108,'react components|تبدیل طرح به ری ?اکت'),
 ('penka-native-export',108,'react native|ری ?اکت نیتیو|خروجی اپ موبایل'),
 ('penka-local-tour',108,'remotion|walkthrough video|ویدیوی معرفی سایت|ویدیو معرفی محصول'),
 ('penka-ui-adapter',108,'shadcn ui export|تبدیل به شادسی ان'),
 ('penka-vite-dashboard',108,'react vite dashboard|vite dashboard|داشبورد وایت'),
 ('penka-design-contract',108,'design contract|سند طراحی|design\\.md'),
 ('penka-prompt-studio',108,'enhance prompt|بهبود پرامپت طراحی|تقویت پرامپت طراحی'),
 ('penka-site-spec',108,'site\\.md|نقشه سایت|معماری صفحات'),
 ('penka-page-loop',108,'stitch loop|site loop|چند ?صفحه ?ای'),
 ('penka-taste-design',108,'taste design|طراحی (?:غیر ?کلیشه ?ای|خاص)|ظاهر تکراری'),
 ("penka-realtime-engineering",98,r"ویرایش هم ?زمان|کار تیمی زنده|همکاری زنده|حل تداخل|تعارض ویرایش|همگام سازی آفلاین|صف آفلاین|همگام سازی تب|اشتراک صفحه|حضور آنلاین|همگام سازی پس زمینه|اعلان پوش|\b(?:crdt|yjs|offline sync|background sync|live collaboration|event sourcing|optimistic ui|push notifications?|screen sharing|multi tab sync|presence system)\b|بدون رفرش|بدون ریفرش|آپدیت زنده|بروزرسانی زنده|داشبورد زنده|موجودی زنده|همزمان سازی زنده|پخش زنده|streaming updates|live inventory|live progress|server push|event stream|ریل ?تایم|بلادرنگ|لحظه ?ای|زنده (?:چت|داشبورد)|چت زنده|اعلان زنده|همگام سازی زنده|تماس تصویری|وب ?سوکت|\breal ?time\b|\b(?:sse|webrtc|mqtt|webtransport|eventsource|signalr|jetstream)\b|websocket|socket\.io|server sent events|redis streams|live (?:chat|dashboard|updates)|زمان حقیقی|实时|реальном времени|الوقت الحقیقی"),
 ("penka-project-memory",101,r"project memory|حافظه پروژه|بازخورد تایید شده"),
 ("penka-load-stress-testing",100,r"load test|stress test|تست فشار|تست بار"),
 ("penka-dependency-scanner",100,r"dependency audit|outdated dependencies|بررسی وابستگی"),
 ("penka-skill-validator",100,r"skill audit|skill health|سلامت اسکیل|تداخل اسکیل"),
 ("penka-post-quantum",115,r"پسا ?کوانتوم|post.quantum|ml.kem|ml.dsa|slh.dsa"),
 ("penka-cryptography",110,r"رمزنگاری|encrypt|aes.gcm|chacha20"),
 ("penka-crypto-agility",110,r"crypto agility|مهاجرت رمزنگاری"),
 ("penka-password-security",111,r"password hash|argon2|scrypt|هش رمز|هش پسورد"),
 ("penka-session-guardian",111,r"passkey|webauthn|totp|امنیت نشست|احراز هویت چند"),
 ("penka-token-security",111,r"refresh token|reset token|توکن یکبار|لینک دانلود خصوصی"),
 ("penka-secure-identifiers",111,r"opaque id|public id|شناسه امن|شناسه تصادفی|آیدی تصادفی"),
 ("penka-key-management",110,r"key rotation|مدیریت کلید|\bkms\b"),
 ("penka-zero-trust",110,r"zero.trust|اعتماد صفر"),
 ("penka-data-privacy",110,r"حریم خصوصی|data privacy"),
 ("penka-security-hardening",110,r"upload security|امنیت آپلود|server hardening"),
 ("penka-security-regression",110,r"security regression|تست مجدد امنیت"),
 ("penka-release-security-gate",110,r"security gate|کنترل امنیت انتشار"),
 ("penka-security-report",110,r"گزارش امنیت|security report"),
 ("penka-secure-by-default",109,r"secure.by.default|امنیت پیش فرض"),
 ("penka-database-selector",104,r"انتخاب دیتابیس|دیتابیس چیست|choose database|database types"),
 ("penka-database-guardian",105,r"امنیت دیتابیس|database security|row.level security|tenant isolation"),
 ("penka-database-modeling",102,r"طراحی دیتابیس|پاکسازی دیتابیس|schema design|erd diagram"),
 ("penka-database-operations",102,r"database migration|database scaling|database backup|بازیابی دیتابیس|کندی دیتابیس"),
 ("penka-database",82,r"sqlite|postgres|mysql|\bsql\b|دیتابیس|پایگاه داده|database"),
 ("penka-mysql",101,r"mysql|innodb"),
 ("penka-supabase-postgres-best-practices",101,r"postgres|supabase"),
 ("penka-mongodb-query-optimizer",104,r"mongo.*(index|optim|کند|ایندکس)"),
 ("penka-mongodb-schema-design",101,r"mongo.*(schema|design|مدل|طراحی)"),
 ("penka-redis-connections",104,r"redis.*(connection|pool|timeout|اتصال)"),
 ("penka-redis-core",100,r"redis|ردیس"),
 ("penka-prisma-client-api",101,r"prisma"),
 ("penka-doctor", 100, r"penka doctor|پِنکا دکتر|پنکا دکتر|تشخیص ساختار پروژه|project health"),
 ("penka-autofix", 100, r"penka autofix|اتو ?فیکس|رفع خودکار باگ"),
 ("penka-benchmark", 100, r"penka benchmark|بنچمارک پنکا|مقایسه پنکا"),
 ("penka-modes", 100, r"penka modes|حالت عمیق|حالت سریع|deep engineering mode"),
 ("penka-ui-lab", 100, r"penka ui lab|آزمایشگاه رابط|ui lab"),
 ("penka-visual-qa", 100, r"penka visual qa|دارک مود|dark mode|بررسی تصویری|visual qa"),
 ("penka-blueprint", 100, r"penka blueprint|بلوپرینت پنکا"),
 ("penka-data-studio", 100, r"penka data studio|دیتا استودیو|data migration"),
 ("penka-automation-lab", 100, r"penka automation lab|آزمایشگاه اتوماسیون"),
 ("penka-expansion", 100, r"penka expansion|توسعه چندزبانه"),
 ("penka-inspector", 100, r"penka inspector|بازرس پنکا|independent review"),
 ("penka-docs", 100, r"penka docs|مستندات پنکا|project documentation"),

 ("penka-wordpress-security-review", 99, r"(?=.*(?:security|امنیت|آسیب پذیری))(?=.*(?:wordpress|woocommerce|وردپرس|ووکامرس))"),
 ("penka-ecommerce-security-review", 99, r"(?=.*(?:security|امنیت|آسیب پذیری))(?=.*(?:ecommerce|checkout|payment|فروشگاه|پرداخت|سفارش))"),
 ("penka-ai-mcp-security", 99, r"prompt injection|تزریق دستور|(?=.*(?:security|امنیت))(?=.*(?:\bmcp\b|agent|هوش مصنوعی))"),
 ("penka-secrets-exposure-review", 98, r"secret scan|secrets scan|credential leak|api key leak|افشای کلید|اسکن کلید|اسکن رمز|نشت کلید"),
 ("penka-tool-gitleaks", 97, r"gitleaks|گیت لیکس"),
 ("penka-tool-semgrep", 97, r"semgrep|سمگرپ"),
 ("penka-tool-playwright", 97, r"playwright|پلی رایت"),

 ("penka-workflow-automation", 99, r"n8n|node.?red|\bzapier\b|\bmake\.com\b|workflow automation|automation workflow|اتوماسیون|گردش کار"),

 ("penka-dashboard-design",86,r"dashboard|داشبورد|پیشخوان|پنل مدیریتی|پنل ادمین"),
 ("penka-custom-icon-design",87,r"آیکون اختصاصی|ایکون اختصاصی|custom icons?"),
 ("web-asset-generator",87,r"favicon|فاوآیکون|فاوایکون|og image|آیکون اپلیکیشن"),
 ("frontend-slides",88,r"اسلاید|slide deck|html slides|presentation"),
 ("canvas-design",86,r"پوستر|poster design"),
 ("shadcn",87,r"shadcn"),
 ("web-artifacts-builder",86,r"مینی ?اپ|mini app|web artifact"),
 ("ui-ux-pro-max",85,r"پالت رنگ|color palette|font pairing|ترکیب فونت"),
 ("ui-animation",83,r"انیمیشن|transition|animation|موشن"),
 ("penka-responsive-inspector",109,r"تراز ?بندی|هم ?تراز|خط تراز|تراز (?:کارت|دکمه|جدول|ستون|متن)|هم ?پوشانی|ریسپانسیو|واکنش ?گرا|بیرون می ?زنه|اسکرول افقی|فاصله بین کارت|\b(?:responsive|misaligned|misalignment|alignment|overlapping|horizontal overflow|mobile layout|breakpoints?)\b|محاذاة|متجاوب|выравнив|адаптивн|响应式|对齐"),
 ("penka-visual-regression",85,r"visual regression|مقایسه اسکرین|مقایسه تصویر"),

 ("wordpress-pro", 86, 'wordpress|وردپرس|woocommerce|ووکامرس'),
 ("php-pro", 86, '\\bphp\\b|پی اچ پی'),
 ("javascript-pro", 83, 'javascript|\\bnode(?:\\.js)?\\b|جاوااسکریپت'),
 ("typescript-pro", 86, 'typescript|تایپ اسکریپت'),
 ("react-expert", 86, '\\breact\\b|ری اکت|ریکت'),
 ("nextjs-developer", 87, 'next\\.js|nextjs|نکست'),
 ("nestjs-expert", 87, 'nest\\.js|nestjs|نست جی اس'),
 ("websocket-engineer", 86, 'websocket|socket\\.io|وب سوکت'),
 ("postgres-pro", 84, 'postgres|postgresql|پستگرس'),
 ("supabase-postgres-best-practices", 85, 'supabase|row level security|\\brls\\b|postgres.*(?:schema|migration|index)|سوپابیس'),
 ("sql-pro", 83, '\\bsql\\b|query tuning|کوئری'),
 ("playwright-expert", 86, 'playwright|e2e|تست مرورگر'),
 ("python-pro", 84, 'python|پایتون'),
 ("fastapi-expert", 87, 'fastapi|فست ای پی آی'),
 ("rag-architect", 85, '\\brag\\b|vector search|بانک دانش|جستجوی معنایی'),
 ("laravel-specialist", 87, 'laravel|لاراول'),
 ("mcp-developer", 84, 'mcp server|mcp client|model context protocol|ساخت mcp'),
 ("api-designer", 84, 'openapi|api design|طراحی api|طراحی رابط برنامه'),
 ("ponytail", 82, 'ponytail|simplest solution|minimal patch|کوچکترین تغییر|ساده سازی کد'),
 ("emil-design-eng", 84, 'design engineering|emil kowalski|micro interaction|میکرو تعامل'),
 ("animation-performance", 86, 'animation performance|jank|drops frames|کندی انیمیشن|لگ انیمیشن'),
 ("gestures", 85, 'gesture|swipe|drag and drop|سوایپ|کشیدن و رها کردن'),
 ("domain-modeling", 82, 'domain model|\\badr\\b|glossary|مدل دامنه|واژه نامه'),
 ("penka-security", 95, r"security|vulnerab|امنیت|آسیب پذیری|تزریق|\bxss\b|\bcsrf\b"),
 ("penka-authentication-engineering", 94, r"\bauth\b|keycloak|authentication|authorization|مجوز|دسترسی|احراز|\bورود\b|لاگین"),
 ("penka-debugging", 90, r"\bbug\b|debug|exception|باگ|خطا|خرابی|کار نمی ?کن[هد]|بالا نمی ?[اآ]د|بالا نمی ?یاد|بالا نمیاد|باز نمی ?شه|خطای|ارور|خرابه"),
 ("penka-wordpress-engineering", 85, r"wordpress|وردپرس|woocommerce|ووکامرس"),
 ("penka-chat-engineering", 84, r"\bchat\b|چت|websocket|گفت ?و ?گو"),
 ("penka-persian-rtl-advanced", 88, r"\brtl\b|فارسی|عربی|راست چین|راست به چپ|bidi|bilingual|دو زبانه|persian|arabic|farsi"),
 ("penka-migration-validation", 86, r"migration|مهاجرت|تغییر اسکیم"),
 ("penka-release-gates", 80, r"release|deploy|انتشار|استقرار|\bهاست\b"),
 ("penka-performance", 79, r"performance|کندی|سرعت|latency|تاخیر|تأخیر"),
 ("penka-qa", 78, r"\btest\b|testing|تست|آزمون"),
 ("penka-advanced-code-review", 77, r"code review|audit code|بازبینی کد|بررسی کد"),
 ("penka-design-critique", 76, r"design audit|ui audit|بهبود ظاهر|ایراد ظاهری|بررسی ظاهر"),
 ("frontend-design", 75, r"design|\bui\b|\bux\b|طراحی|ظاهر|رابط کاربری"),
 ("penka-frontend-stack", 74, r"\breact\b|next\.js|vue|svelte|frontend|فرانت"),
 ("penka-backend", 73, r"node\.js|\bnode\b|\bphp\b|\bapi\b|backend|بک اند"),
 ("penka-ecommerce", 72, r"ecommerce|فروشگاه|سبد خرید"),
 ("penka-lms-engineering", 72, r"\blms\b|دوره آموزشی|آزمون آموزشی"),
 ("penka-hr-ats", 72, r"\bats\b|جذب|متقاضی|استخدام"),
 ("penka-design-collection", 99, r"ترکیبی شفاف|شفاف ترکیبی|(?:clear hybrid|hybrid clear)|(?:چه|کدوم|پیشنهاد|مشاوره).{0,30}(?:سبک|استایل|طراحی رابط|طراحی سایت)|(?:سبک|استایل|طراحی رابط|طراحی سایت).{0,40}(?:پیشنهاد|مشاوره|توصیه)|(?:suggest|recommend|compare|choose|which|what).{0,40}(?:ui style|design style|visual style|design direction)|(?:ui|design|visual) style (?:advice|ideas|recommendations)|الزجاج السائل|اقترح.{0,25}تصمیم|жидкое стекло|стиль дизайна|液态玻璃|设计风格"),
 ("penka-liquid-glass-advanced", 88, r"liquid glass|لیکوید گلس"),
 ("penka-accessibility", 89, r"accessibility|wcag|دسترس پذیری"),
 ("penka-mobile-desktop", 71, r"mobile|desktop|موبایل|دسکتاپ"),
 ("penka-ai-engineering", 81, r"\bllm\b|\brag\b|هوش مصنوعی|بانک دانش"),
 ("penka-browser-extensions", 85, r"browser extension|userscript|اکستنشن|افزونه مرورگر"),
 ("penka-patch-generator", 70, r"\bpatch(?:es)?\b|پچ|زیپ"),
]
# Generic matches covered by a more specific workflow. Keep distinct domain
# constraints visible as follow-up guidance instead of consuming another slot.
COVERS = {
 "wordpress-pro": {"php-pro","penka-backend","penka-wordpress-engineering"},
 "laravel-specialist": {"php-pro","penka-backend"},
 "nextjs-developer": {"react-expert","penka-frontend-stack"},
 "react-expert": {"penka-frontend-stack"},
 "nestjs-expert": {"javascript-pro","penka-backend"},
 "fastapi-expert": {"python-pro","penka-backend"},
 "postgres-pro": {"penka-database","sql-pro"},
 "supabase-postgres-best-practices": {"penka-database","postgres-pro","sql-pro"},
 "sql-pro": {"penka-database"},
 "playwright-expert": {"penka-qa"},
 "rag-architect": {"penka-ai-engineering"},
 "penka-design-critique": {"frontend-design"},
 "animation-performance": {"penka-performance","ui-animation"},
 "penka-authentication-engineering": set(),  # not a substitute for security
}
FOLLOWUP = {"wordpress-pro": ["penka-wordpress-engineering"],
            "websocket-engineer":["penka-chat-engineering"],
            "rag-architect":["penka-ai-engineering"],
            "supabase-postgres-best-practices":["postgres-pro"]}
RISK = {"penka-security","penka-authentication-engineering","penka-accessibility","penka-migration-validation","penka-release-gates"}
def normalize(task):
    s=unicodedata.normalize("NFKC", task).casefold().replace("ي","ی").replace("ك","ک").replace("\u200c"," ").replace("-"," ")
    s="".join(c for c in s if not unicodedata.category(c).startswith("M"))
    return re.sub(r"\s+", " ", s)

def inspect_project(folder):
    """Only inspect allowlisted files in one explicitly selected application root."""
    root=Path(folder).resolve(strict=True)
    if not root.is_dir():raise ValueError("project directory required")
    evidence={}; checks=[]; warnings=[]
    def read(name):
        p=root/name
        if p.is_symlink():
            warnings.append(name+" symlink skipped");return None
        if not p.is_file():return None
        with p.open('rb') as f:raw=f.read(512*1024+1)
        if len(raw)>512*1024:
            warnings.append(name+" exceeds limit");return None
        return raw.decode("utf-8-sig",errors="replace")
    def record(skill,source):evidence.setdefault(skill,[]).append(source)
    def manifest(name):
        raw=read(name)
        if raw is None:return {}
        try:
            data=json.loads(raw)
            if isinstance(data,dict):return data
        except (ValueError,RecursionError):pass
        warnings.append(name+" malformed");return {}
    def mapping(obj,key):
        val=obj.get(key,{})
        return val if isinstance(val,dict) else {}
    js=manifest("package.json")
    deps=set(mapping(js,'dependencies'))|set(mapping(js,'devDependencies'))
    for dep,skill in [('next','nextjs-developer'),('@nestjs/core','nestjs-expert'),('react','react-expert'),('typescript','typescript-pro'),('socket.io','websocket-engineer'),('ws','websocket-engineer'),('@playwright/test','playwright-expert')]:
        if dep in deps:record(skill,"package.json/"+dep)
    if js and not evidence:record("javascript-pro","package.json")
    locks=[mgr for file,mgr in [('pnpm-lock.yaml','pnpm'),('yarn.lock','yarn'),('package-lock.json','npm'),('bun.lock','bun'),('bun.lockb','bun')] if (root/file).is_file() and not (root/file).is_symlink()]
    if len(locks)>1:warnings.append("multiple package manager locks")
    for script in ('test','test:unit','test:e2e','typecheck','lint','build'):
        if isinstance(mapping(js,'scripts').get(script),str):
            checks.append({"manifest":"package.json","script":script,"manager":locks[0] if len(locks)==1 else None})
    php=manifest("composer.json")
    if php:
        require=mapping(php,'require')
        if 'laravel/framework' in require:record('laravel-specialist','composer.json')
        elif php.get('type') in ('wordpress-plugin','wordpress-theme'):record('wordpress-pro','composer.json')
        else:record('php-pro','composer.json')
        for script in ('test','lint','analyse'):
            if script in mapping(php,'scripts'):checks.append({'manifest':'composer.json','script':script,'manager':'composer'})
    for file in ('pyproject.toml','requirements.txt'):
        raw=read(file)
        if raw is not None:
            clean='\n'.join(line.split('#')[0] for line in raw.splitlines())
            record('fastapi-expert' if re.search(r'\bfastapi\b',clean,re.I) else 'python-pro',file)
    return dict(evidence=evidence,check_candidates=checks,warnings=warnings)

def explain(task, limit=3, project=None, *, priority=None, budget=None):
    if not 1 <= limit <= 5: raise ValueError("limit must be 1..5")
    raw = task.casefold()
    task = normalize(task)
    matches = [(s,p,re.search(rx,task)) for s,p,rx in RULES]
    ranked=[(s,p,m.group()) for s,p,m in matches if m]
    # Exact skill identifiers take precedence over broad keyword matches.
    root=Path(__file__).resolve().parents[2]
    named=set()
    for name in re.findall(r'(?<![\w-])[a-z][a-z0-9]*(?:-[a-z0-9]+)+(?![\w-])',raw):
        if name!="penka-engineering" and len(name)<=64 and (root/name/"SKILL.md").is_file():
            named.add(name)
            ranked.append((name,220,name))
    if raw.strip().startswith("skill "):
        name=raw.strip()[6:].strip()
        if re.fullmatch(r"[a-z0-9-]{1,64}",name) and name!="penka-engineering" and (root/name/"SKILL.md").is_file():
            named.add(name)
            ranked.append((name,220,name))
    profile=inspect_project(project) if project is not None else None
    explicit={s for s,_,_ in ranked}
    if profile:
        for name,proof in profile["evidence"].items():
            if name not in explicit:ranked.append((name,58 if name=="playwright-expert" else 60,proof[0]))
    ranked.sort(key=lambda x:-x[1])
    if priority and not any(score>=200 for _,score,_ in ranked):
        ranked.insert(0,next((item for item in ranked if item[0]==priority),(priority,120,'mode')))
    unique={}
    for item in ranked:unique.setdefault(item[0],item)
    ranked=list(unique.values())
    matched={s for s,_,_ in ranked}; covered={}
    for s,_,_ in ranked:
        for generic in COVERS.get(s,()):
            if generic not in named and generic in matched and generic not in RISK and (s in explicit or generic not in explicit):
                covered.setdefault(generic,s)
    # Do not let a suppressed specialist suppress a useful unrelated skill.
    covered={k:v for k,v in covered.items() if v not in covered}
    candidates=[x for x in ranked if x[0] not in covered]
    selected=[]
    deferred=[]
    if budget is not None:
        if budget<1:raise ValueError("budget must be positive")
        root=Path(__file__).resolve().parents[2]
        used=(root/"penka-engineering/SKILL.md").stat().st_size
    for item in candidates:
        name=item[0]
        if len(selected)>=limit:
            deferred.append(name)
            continue
        if budget is not None:
            size=(root/name/"SKILL.md").stat().st_size
            if selected and used+size>budget and name not in RISK and name not in named:
                deferred.append(name)
                continue
            used+=size
        selected.append(item)
    active={s for s,_,_ in selected}
    followup=sorted({f for s in active for f in FOLLOWUP.get(s,[]) if f not in active})
    return {**({"project":profile} if profile else {}),"selected":["penka-engineering", *[s for s,_,_ in selected]], "reasons": [{"skill":s,"match":m} for s,_,m in selected], "deferred":deferred, "covered":[{"skill":k,"by":v} for k,v in sorted(covered.items())], "followup":followup, "deferred_risks":[s for s in deferred if s in RISK]}
def route(task): return explain(task)["selected"]
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("task"); p.add_argument("--limit",type=int,default=3); p.add_argument("--measure", action="store_true"); p.add_argument("--project"); a=p.parse_args()
    try: result=explain(a.task,a.limit,a.project)
    except (OSError,ValueError) as error:p.error(str(error))
    if a.measure:
        root=Path(__file__).resolve().parents[2]
        result["skill_markdown_bytes"]={"selected":sum((root/s/"SKILL.md").stat().st_size for s in result["selected"]),"all":sum(f.stat().st_size for f in root.glob("*/SKILL.md"))}
    print(json.dumps(result,ensure_ascii=False,indent=2))
