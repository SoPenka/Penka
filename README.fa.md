<a name="top"></a>
<div align="center">

[🇬🇧 English](README.en.md)　**🇮🇷 فارسی**　[🇸🇦 العربية](README.ar.md)　[🇷🇺 Русский](README.ru.md)　[🇨🇳 中文](README.zh.md)

<img src="docs/prism/hero.svg" width="100%" alt="Penka · Codex · UI / API / QA">

<a href="docs/SKILLS.md"><img width="48%" src="docs/prism/fa0.svg" alt="286 اسکیل"></a> <a href="plugins/penka/skills/penka-ui-lab/SKILL.md"><img width="48%" src="docs/prism/fa1.svg" alt="8 سبک طراحی"></a>

<a href="plugins/penka/skills/penka-blueprint/assets/starter/README.md"><img width="48%" src="docs/prism/fa2.svg" alt="6 قالب اجرایی"></a> <a href="plugins/penka/skills/penka-typography-engineering/SKILL.md"><img width="48%" src="docs/prism/fa3.svg" alt="40 فایل فونت فارسی"></a>

<h1 dir="rtl">پنکا برای Codex · ۲۸۶ اسکیل برنامه‌نویسی با هوش مصنوعی</h1>
<p dir="rtl">پنکا به دستیار برنامه‌نویسی کمک می‌کند رابط کاربری طراحی کند، API را بررسی کند، باگ را بازتولید کند و برای تغییرات تست بنویسد. از یک مسئله در پروژهٔ خودت شروع کن یا نمونه‌های همکاری زنده، اتوماسیون و پایگاه داده را امتحان کن.</p>

<a href="https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip"><img width="48%" src="docs/prism/fa4.svg" alt="⬇️ دانلود نسخه ۱۰.۸.۰"></a> <a href="docs/SKILLS.md"><img width="48%" src="docs/prism/fa5.svg" alt="286 · Penka"></a>

[**⬇️ دانلود نسخه ۱۰.۸.۰**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)　·　**فعلاً رایگان**

[نصب](#start)  ·  [امکانات](#skills)  ·  [آزمایشگاه زنده](#live)  ·  [نمونه‌کار](#vitrin)  ·  [پرامپت‌ها](#examples)  ·  [پرسش‌ها](#faq)  ·  [تاریخچهٔ نسخه‌ها](#releases)

</div>

<div dir="rtl">

<a name="start"></a>

<img src="docs/prism/s0.svg" width="100%" alt="">

## 🚀 نصب مستقیم Penka از گیت‌هاب

به Git و نسخه‌ای از Codex CLI با پشتیبانی از پلاگین نیاز داری. با این دستورها نسخهٔ ۱۰.۸.۰ را در یک پروفایل خالی با Codex CLI 0.172.0-alpha.2 نصب و فعال کردیم.

<div dir="ltr">

```sh
codex plugin marketplace add SoPenka/Penka --ref main --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

در فهرست `installed` دنبال `parsa-dev-studio@penka-public` با نسخهٔ `10.8.0` و وضعیت `enabled: true` بگرد. نام نمایشی پلاگین Penka است.

<details>
<summary><b>📦 به‌روزرسانی، بررسی نصب و دانلود ZIP</b></summary>

**تازه‌سازی کاتالوگ و نصب مجدد از کاتالوگ به‌روز**

<div dir="ltr">

```sh
codex plugin marketplace upgrade penka-public --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

### دانلود دستی ZIP برای سایر محیط‌های سازگار

[**⬇️ دانلود نسخه ۱۰.۸.۰**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)

1. بسته را دانلود و استخراج کن.
2. از محیط سازگار با بارگذاری اسکیل‌ها استفاده کن و دستور همان محیط را دنبال کن.
3. پروژه، محدودیت‌ها و نتیجه موردنظرت را توضیح بده و در صورت امکان اسکیل مرتبط را انتخاب کن.
4. تغییرات را بازبینی کن و تست‌های متناسب با پروژه را اجرا کن.

<div dir="ltr">

SHA-256 · Penka-10.8.0-Public.zip

~~~text
6f784b4e6d0174e0b6df0ffc289f57a53140104a58f9335f0b644e148fb23e19
~~~

</div>

</details>

بعد از نصب، پنکا را در محیط برنامه‌نویسی انتخاب کن و یک کار مشخص از آن بخواه.

> موجودی این داشبورد را لحظه‌ای کن. با قطع اینترنت، تغییرات ارسال‌نشده حفظ شوند. با دو حساب یک کالا را هم‌زمان ویرایش کن و نحوهٔ حل تعارض را نشان بده.

<a name="skills"></a>

<img src="docs/prism/s1.svg" width="100%" alt="">

## 🧩 برای پروژه‌ات از کجا شروع کنی؟

هر لینک یک راهنمای تخصصی یا نمونهٔ قابل اجرا را باز می‌کند. ابزار انتخاب حالت، راهنماهای مرتبط با درخواستت را پیشنهاد می‌دهد.

### <img src="docs/prism/i7.svg" width="35" alt=""> عیب‌یابی پروژه

ساختار و ابزارهای پروژه را بررسی کن. باگ را در یک کپی مجزا بازتولید کن و اصلاحیه را با تست بسنج.

[Doctor](plugins/penka/skills/penka-doctor/SKILL.md) · [AutoFix](plugins/penka/skills/penka-autofix/SKILL.md) · [Modes](plugins/penka/skills/penka-modes/SKILL.md)

### <img src="docs/prism/i8.svg" width="35" alt=""> طراحی و دسترس‌پذیری

هشت سبک را مقایسه کن، متغیرهای CSS را خروجی بگیر و چیدمان موبایل را در حالت روشن، تاریک، راست‌چین و چپ‌چین بررسی کن.

[UI Lab](plugins/penka/skills/penka-ui-lab/SKILL.md) · [Liquid Glass](plugins/penka/skills/penka-design-collection/SKILL.md) · [RTL](plugins/penka/skills/penka-persian-rtl-advanced/SKILL.md)

### <img src="docs/prism/i9.svg" width="35" alt=""> توسعهٔ وب و موبایل

صفحات React یا Next.js را به API وصل کن، دسترسی‌های وردپرس را بررسی کن و برای قطعی اینترنت در موبایل برنامه داشته باش.

[React](plugins/penka/skills/react-expert/SKILL.md) · [WordPress](plugins/penka/skills/wordpress-pro/SKILL.md) · [Mobile](plugins/penka/skills/penka-mobile-desktop/SKILL.md)

### <img src="docs/prism/i10.svg" width="35" alt=""> پایگاه داده

رابطهٔ جدول‌ها را طراحی کن، سلامت SQLite و ایندکس‌های PostgreSQL را بررسی کن و بازیابی بکاپ را تمرین کن.

[SQLite](plugins/penka/skills/penka-database/SKILL.md) · [PostgreSQL](plugins/penka/skills/postgres-pro/SKILL.md) · [Redis](plugins/penka/skills/penka-redis-core/SKILL.md)

### <img src="docs/prism/i11.svg" width="35" alt=""> امنیت نرم‌افزار

قبل از انتشار، دسترسی نقش‌ها، انقضای نشست، نگهداری کلیدها و وابستگی‌ها را بازبینی کن.

[Access](plugins/penka/skills/penka-access-control-security/SKILL.md) · [Sessions](plugins/penka/skills/penka-session-guardian/SKILL.md) · [Review](plugins/penka/skills/penka-secure-code-review/SKILL.md)

### <img src="docs/prism/i12.svg" width="35" alt=""> داده و اتوماسیون

مغایرت فایل‌های CSV را پیدا کن، شناسه‌های تکراری شیت را تشخیص بده و گردش‌کارهای n8n را با دادهٔ آزمایشی اجرا کن.

[Data Studio](plugins/penka/skills/penka-data-studio/SKILL.md) · [n8n](plugins/penka/skills/using-n8n-skills-official/SKILL.md) · [Automation](plugins/penka/skills/penka-automation-lab/SKILL.md)

### <img src="docs/prism/i13.svg" width="35" alt=""> تست و انتشار

تصویر قبل و بعد را مقایسه کن، بازگشت باگ‌های قبلی را بسنج و شواهد تست و مسیر بازگشت به نسخهٔ قبل را مرور کن.

[Visual QA](plugins/penka/skills/penka-visual-qa/SKILL.md) · [Inspector](plugins/penka/skills/penka-inspector/SKILL.md) · [Benchmark](plugins/penka/skills/penka-benchmark/SKILL.md)

**[🗂️ فهرست کامل ۲۸۶ اسکیل پنکا](docs/SKILLS.md)**

### 🎨 [طراحی محلی](plugins/penka/skills/penka-local-design/scripts/README.md)

۱۶ ابزار و راهنمای طراحی محلی برای تدوین درخواست، استخراج رنگ و فاصله، نمونهٔ چندصفحه‌ای، خروجی کامپوننت، ثبت HTML و ویدیوی بی‌صدا. با پایتون ۳٫۱۰ به بالا، بدون نصب بستهٔ جانبی یا حساب سرویس. اجرای خروجی فریم‌ورک به ابزار همان محیط نیاز دارد.

<a name="live"></a>

## ⚡ همکاری لحظه‌ای با WebSocket و SSE

<img src="docs/prism/pulse.svg" width="100%" alt="WebSocket · 1,000 · p95 256.83 ms">

یک جدول مشترک را در دو پروفایل مرورگر باز کن. یک سلول را هم‌زمان در حالت آنلاین و آفلاین تغییر بده، هر دو مقدار را ببین و انتخاب کن کدام ذخیره شود. سپس دسترسی همکار را حین کار تغییر بده. صف پایدار، تاریخچه و نمونهٔ جداگانهٔ ادغام متن با Yjs هم در بسته هست.

[اجرای نمونه](plugins/penka/skills/penka-realtime-engineering/lab/README.md) · [راهنمای اتصال](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [گزارش آزمون‌ها](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

> **آزمون محلی**<br>
> در یک آزمایش روی یک دستگاه، هر ۱۰۰۰ اتصال WebSocket در دو فرایند یک تغییر را دریافت کردند. تأخیر برای ۹۵٪ اتصال‌ها حداکثر ۲۵۶٫۸۳ میلی‌ثانیه بود. ظرفیت سرور واقعی به آزمون جداگانه نیاز دارد.

<a name="vitrin"></a>

<img src="docs/prism/s3.svg" width="100%" alt="">

## 🛍️ ویترین، نمونهٔ فروشگاه چندزبانه

صفحهٔ اصلی را در دو حالت مقایسه کن و جزئیات محصول را ببین. با تغییر زبان بالای صفحه، تصاویر هم عوض می‌شوند. سفارش‌ها و پرداخت‌ها آزمایشی‌اند.

<a href="vitrin-light.jpg"><img src="vitrin-light.jpg" alt="Vitrin · فروشگاه در حالت روشن" width="100%"></a>

<table><tr><td width="50%" align="center"><a href="vitrin-dark.jpg"><img src="vitrin-dark.jpg" alt="Vitrin · فروشگاه در حالت تاریک" width="100%"></a><br><sub>فروشگاه در حالت تاریک</sub></td><td width="50%" align="center"><a href="vitrin-product.jpg"><img src="vitrin-product.jpg" alt="Vitrin · جزئیات و مشخصات فنی محصول" width="100%"></a><br><sub>جزئیات و مشخصات فنی محصول</sub></td></tr></table>

<a name="examples"></a>

<img src="docs/prism/s4.svg" width="100%" alt="">

## 💬 پرامپت‌های آماده برای شروع

برای نتیجه دقیق‌تر، فایل مرتبط، محدودیت‌های پروژه و معیاری را که با آن تغییر را قبول می‌کنی همراه درخواست بفرست.

<details>
<summary><b>🎨 بازطراحی موبایل</b></summary>

> این صفحه محصول را در عرض ۳۶۰ پیکسل بررسی کن. با حفظ رنگ‌های برند، قیمت و دکمه خرید را خواناتر کن. کاری کن عنوان طولانی کالا باعث اسکرول افقی نشود. تغییرات را در هر دو تم نشان بده.

</details>

<details>
<summary><b>🛒 رفع خطای سبد خرید</b></summary>

> با دو بار لمس سریع دکمه خرید، کالا دو بار اضافه می‌شود. مشکل را بازتولید کن، مسیر درخواست را تا API دنبال کن و برای کلیک تکراری و قطع اینترنت تست بنویس.

</details>

<details>
<summary><b>🔎 بررسی قبل از انتشار</b></summary>

> فرم ثبت‌نام را در فارسی و انگلیسی فقط با کیبورد امتحان کن. برای هر مشکل، شدت، مراحل بازتولید و راه‌حل بده. مواردی را که نتوانستی تست کنی جدا بنویس.

</details>

<a name="faq"></a>

## <img src="docs/prism/i5.svg" width="32" alt=""> پرسش‌ها

<details>
<summary><b>پنکا مدل هوش مصنوعی هم دارد؟</b></summary>

مدل، ابزارها و سطح دسترسی را محیط میزبان فراهم می‌کند. پنکا راهنما، اسکریپت و نمونهٔ اجرایی دارد. قبل از اجرای اسکریپت‌ها روی پروژه، کدشان را بررسی کن.

</details>

<details>
<summary><b>بدون Codex هم می‌شود استفاده کرد؟</b></summary>

بعضی محیط‌ها از بارگذاری بسته یا راهنماهای مستقل پشتیبانی می‌کنند. روش نصب به همان محیط بستگی دارد. پنکا فعلاً در فروشگاه عمومی پلاگین‌های ChatGPT عرضه نشده است.

</details>

<details>
<summary><b>استفاده از پنکا رایگان است؟</b></summary>

فعلاً بله. مجوز اجزای اختصاصی پنکا فقط برای استفاده است و اجازهٔ تغییر یا بازنشر نمی‌دهد. اجزای شخص ثالث مجوزهای خودشان را دارند.

</details>

<a name="releases"></a>

## <img src="docs/prism/i6.svg" width="32" alt=""> تاریخچهٔ نسخه‌ها

<details>
<summary><b>10.8.0 · 10.7.0 · 10.6.1 · 10.6.0 · 10.5.0 · 10.4.0</b></summary>

### Penka 10.8.0

۱۶ ابزار و راهنمای طراحی محلی برای تدوین درخواست، استخراج رنگ و فاصله، نمونهٔ چندصفحه‌ای، خروجی کامپوننت، ثبت HTML و ویدیوی بی‌صدا. با پایتون ۳٫۱۰ به بالا، بدون نصب بستهٔ جانبی یا حساب سرویس. اجرای خروجی فریم‌ورک به ابزار همان محیط نیاز دارد.

### Penka 10.7.0

اندازه‌گیری تراز، فاصله و برش محتوا در عرض‌های مختلف، انتخاب مستقیم اسکیل با شناسه و اولویت بررسی چیدمان واکنش‌گرا. آزمون محلی روی ۳۶ حالت راست‌چین و چپ‌چین انجام شد.

### Penka 10.6.1

آزمون مرورگر با سیاست امنیتی فعلی صفحه سازگار شد.

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.6.0

نمونهٔ همکاری زنده با صف آفلاین، انتخاب بین تغییرات متداخل، نمایش حضور، دسترسی لحظه‌ای و تاریخچه اضافه شد. دریافت یک تغییر روی هزار اتصال محلی آزمایش شد.

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.5.0

به‌روزرسانی لحظه‌ای در هر شش قالب، جریان رویداد مستقل برای سایت، نرم‌افزار و سرویس‌ها، بازیابی به‌ترتیب پس از قطع اتصال و آزمون عملی WebSocket و SSE اضافه شد.

[Realtime](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [Validation](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

### Penka 10.4.0

انتخاب تکراری راهنماها اصلاح شد. امکان تعیین سقف حجم متن، ثبت بازخورد تأییدشده در پروژه و بررسی بستهٔ انتشار اضافه شد. آزمایشگاه طراحی برای هشت سبک خروجی CSS می‌دهد.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.4.md)

</details>

<details>
<summary><b>10.3.0 → 9.0.0</b></summary>

### Penka 10.3.0

تابع کنترل محدوده در گوگل شیت و اسکن با امضاهای رسمی ClamAV اجرا شدند. هر شش قالب آزمون محلی HTTPS و بازیابی داده را گذراندند. آزمون AWS KMS و Power BI شبیه‌سازی شده است.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.3.md)

### Penka 10.2.0

آزمون اتصال MySQL، MongoDB، Redis، گوگل شیت و ClamAV انجام شد. ابزارهای جدید AWS KMS و Power BI فعلاً با شبیه‌ساز و پاسخ آزمایشی بررسی شده‌اند. گزارش مقایسهٔ مدل محلی و محدودیت‌ها در پیوند زیر آمده است.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION.md)

### Penka 10.1.0

۲۷۰ اسکیل · شناسهٔ عمومی تصادفی، مدیریت نشست، ارتقای هش، رمز یک‌بارمصرف اختیاری مدیر، تأیید عملیات حساس با Passkey، اعلان چت، بررسی فرادادهٔ PostgreSQL و تست محلی رمزنگاری. قبل از ارتقا از دیتابیس نمونه پشتیبان بگیرید. نشست‌های قدیمی باطل می‌شوند. نمونه‌های محلی برای استقرار واقعی نیاز به بازبینی دارند.

[Security](plugins/penka/skills/penka-security/SKILL.md) · [PQC](plugins/penka/skills/penka-post-quantum/SKILL.md) · [Migration](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 10.0.0

۲۵۵ اسکیل · بررسی سلامت SQLite، نقشهٔ جداول، نسخه‌برداری و پاک‌سازی متن فارسی روی کپی. هفت راهنمای دیتابیس از پنج منبع، گزارش یکپارچهٔ پروژه، شش سبک رابط و شش نمونهٔ تیمی محلی. از دادهٔ آزمایشی استفاده کنید. اجرای سرویس‌های آنلاین و مقایسهٔ مدل‌ها به تنظیم جداگانه نیاز دارد.

[Database Lab](plugins/penka/skills/penka-database/SKILL.md) · [Team demos](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 9.13.0

اصلاح‌های پیشنهادی را روی کپی گیت آزمایش کن، دو اجرا را مقایسه کن و پیش از انتشار تست بگیر. شش قالب محلی تک‌کاربره، سه سبک رابط، مقایسهٔ تصویری، تطبیق داده‌های اکسل، گردش کار n8n و نمونه‌های برنامه‌نویسی در بسته هستند. برای مقایسهٔ مدل باید فرمان اجرای مدل را تنظیم کنی.

مجموعهٔ سبک‌ها · «شفاف ترکیبی» را برای نوار تب امتحان کن یا برای انتخاب سبک مشورت بگیر. فقط با انتخاب خودت اجرا می‌شود.

[Liquid Glass · HTML](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.html) · [📖](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.md)

### تغییرات نسخه ۹.۰.۰

هویت و لوگوی پنکا، نام‌گذاری جدید اسکیل‌ها، ۲۰۳ اسکیل و مجموعه عمومی ۴۰ فایل فونت فارسی.

</details>

### 📌 نکات مهم

اسکیل‌ها دستورالعمل‌اند و نتیجه یا دسترسی مستقل به ابزارها را تضمین نمی‌کنند. امکانات به محیط و تنظیمات بستگی دارد. ویترین داده و پرداخت آزمایشی دارد. ۱۷ فایل فونت با وضعیت بازنشر نامشخص در بسته عمومی قرار نگرفته‌اند.

### 🤝 حقوق استفاده و پشتیبانی

اجزای اختصاصی پنکا برای استفاده ارائه می‌شوند و اجازه تغییر یا بازنشر آن‌ها داده نشده است. اجزای شخص ثالث تابع مجوزهای خودشان هستند. پشتیبانی از طریق [parsa.nanakar@gmail.com](mailto:parsa.nanakar@gmail.com).

</div>

---

<div align="center">

<a href="#top">↑ بازگشت به بالا</a>　·　<a href="mailto:parsa.nanakar@gmail.com">پشتیبانی</a>　·　<a href="https://github.com/SoPenka/Penka">GitHub</a>

</div>
