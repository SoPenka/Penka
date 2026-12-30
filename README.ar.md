<a name="top"></a>
<div align="center">

[🇬🇧 English](README.en.md)　[🇮🇷 فارسی](README.fa.md)　**🇸🇦 العربية**　[🇷🇺 Русский](README.ru.md)　[🇨🇳 中文](README.zh.md)

<img src="docs/prism/hero.svg" width="100%" alt="Penka · Codex · UI / API / QA">

<a href="docs/SKILLS.md"><img width="48%" src="docs/prism/ar0.svg" alt="286 مهارة"></a> <a href="plugins/penka/skills/penka-ui-lab/SKILL.md"><img width="48%" src="docs/prism/ar1.svg" alt="8 أنماط تصميم"></a>

<a href="plugins/penka/skills/penka-blueprint/assets/starter/README.md"><img width="48%" src="docs/prism/ar2.svg" alt="6 تطبيقات تجريبية"></a> <a href="plugins/penka/skills/penka-typography-engineering/SKILL.md"><img width="48%" src="docs/prism/ar3.svg" alt="40 ملف خط فارسي"></a>

<h1 dir="rtl">Penka لمستخدمي Codex · ٢٨٦ مهارة للبرمجة بالذكاء الاصطناعي</h1>
<p dir="rtl">يساعد Penka مساعد البرمجة على تصميم الواجهات ومراجعة واجهات API وإعادة إنتاج الأخطاء واختبار التعديلات. ابدأ بمهمة في مشروعك أو جرّب أمثلة التعاون الفوري والأتمتة وقواعد البيانات محليًا.</p>

<a href="https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip"><img width="48%" src="docs/prism/ar4.svg" alt="⬇️ تنزيل الإصدار 10.8.0"></a> <a href="docs/SKILLS.md"><img width="48%" src="docs/prism/ar5.svg" alt="286 · Penka"></a>

[**⬇️ تنزيل الإصدار 10.8.0**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)　·　**مجاني حاليًا**

[التثبيت](#start)  ·  [المهارات](#skills)  ·  [المختبر المباشر](#live)  ·  [معرض الأعمال](#vitrin)  ·  [أمثلة للطلبات](#examples)  ·  [أسئلة شائعة](#faq)  ·  [سجل الإصدارات](#releases)

</div>

<div dir="rtl">

<a name="start"></a>

<img src="docs/prism/s0.svg" width="100%" alt="">

## 🚀 تثبيت Penka من GitHub

تحتاج إلى Git وإصدار يدعم الإضافات من Codex CLI. استخدمنا هذه الأوامر لتثبيت الإصدار 10.8.0 وتفعيله في ملف تعريف جديد باستخدام Codex CLI 0.172.0-alpha.2.

<div dir="ltr">

```sh
codex plugin marketplace add SoPenka/Penka --ref main --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

تحقّق من ظهور `parsa-dev-studio@penka-public` ضمن `installed` بالإصدار `10.8.0` والحالة `enabled: true`. اسم العرض هو Penka.

<details>
<summary><b>📦 التحديث والتحقق وتنزيل ملف ZIP</b></summary>

**تحديث الفهرس وإعادة التثبيت منه**

<div dir="ltr">

```sh
codex plugin marketplace upgrade penka-public --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

### تنزيل ZIP يدويًا للبيئات المتوافقة الأخرى

[**⬇️ تنزيل الإصدار 10.8.0**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)

1. نزّل الحزمة وفك ضغطها.
2. استخدم بيئة تدعم تحميل المهارات واتبع تعليماتها.
3. اشرح المشروع والقيود والنتيجة المطلوبة وحدد المهارات المناسبة عند توفر الخيار.
4. راجع التغييرات وشغّل اختبارات المشروع قبل النشر.

<div dir="ltr">

SHA-256 · Penka-10.8.0-Public.zip

~~~text
6f784b4e6d0174e0b6df0ffc289f57a53140104a58f9335f0b644e148fb23e19
~~~

</div>

</details>

بعد التثبيت اختر Penka في بيئة العمل واطلب منه تنفيذ مهمة محددة.

> حدّث المخزون في لوحة التحكم فورًا واحفظ التغييرات غير المرسلة عند انقطاع الشبكة. اختبر تعديل المنتج نفسه بحسابين واعرض طريقة حل التعارض.

<a name="skills"></a>

<img src="docs/prism/s1.svg" width="100%" alt="">

## 🧩 اختر المهارة المناسبة لمشروعك

يفتح كل رابط دليلاً أو مثالاً قابلاً للتشغيل. تقترح أداة اختيار الوضع مجموعة محدودة من الأدلة المرتبطة بطلبك.

### <img src="docs/prism/i7.svg" width="35" alt=""> تشخيص المشروع

افحص بنية المشروع وأدواته، ثم أعد إنتاج المشكلة في نسخة معزولة واختبر الإصلاح.

[Doctor](plugins/penka/skills/penka-doctor/SKILL.md) · [AutoFix](plugins/penka/skills/penka-autofix/SKILL.md) · [Modes](plugins/penka/skills/penka-modes/SKILL.md)

### <img src="docs/prism/i8.svg" width="35" alt=""> تصميم الواجهات وإمكانية الوصول

قارن ثمانية أنماط وصدّر متغيرات CSS واختبر تخطيط الهاتف في الوضعين الفاتح والداكن وباتجاهي الكتابة.

[UI Lab](plugins/penka/skills/penka-ui-lab/SKILL.md) · [Liquid Glass](plugins/penka/skills/penka-design-collection/SKILL.md) · [RTL](plugins/penka/skills/penka-persian-rtl-advanced/SKILL.md)

### <img src="docs/prism/i9.svg" width="35" alt=""> تطوير الويب والهاتف

اربط صفحات React أو Next.js بواجهة API وراجع صلاحيات WordPress وخطط للعمل دون اتصال.

[React](plugins/penka/skills/react-expert/SKILL.md) · [WordPress](plugins/penka/skills/wordpress-pro/SKILL.md) · [Mobile](plugins/penka/skills/penka-mobile-desktop/SKILL.md)

### <img src="docs/prism/i10.svg" width="35" alt=""> قواعد البيانات

صمّم العلاقات بين الجداول وافحص SQLite وراجع فهارس PostgreSQL واختبر استعادة النسخ الاحتياطية.

[SQLite](plugins/penka/skills/penka-database/SKILL.md) · [PostgreSQL](plugins/penka/skills/postgres-pro/SKILL.md) · [Redis](plugins/penka/skills/penka-redis-core/SKILL.md)

### <img src="docs/prism/i11.svg" width="35" alt=""> أمن البرمجيات

راجع صلاحيات الأدوار وانتهاء الجلسات وحفظ المفاتيح واعتماديات المشروع قبل النشر.

[Access](plugins/penka/skills/penka-access-control-security/SKILL.md) · [Sessions](plugins/penka/skills/penka-session-guardian/SKILL.md) · [Review](plugins/penka/skills/penka-secure-code-review/SKILL.md)

### <img src="docs/prism/i12.svg" width="35" alt=""> البيانات والأتمتة

قارن ملفات CSV واكتشف المعرّفات المكررة في الجداول واختبر مسارات n8n ببيانات تجريبية.

[Data Studio](plugins/penka/skills/penka-data-studio/SKILL.md) · [n8n](plugins/penka/skills/using-n8n-skills-official/SKILL.md) · [Automation](plugins/penka/skills/penka-automation-lab/SKILL.md)

### <img src="docs/prism/i13.svg" width="35" alt=""> الاختبارات والإصدارات

قارن لقطات الشاشة واختبر عودة الأخطاء السابقة وراجع نتائج الاختبار وخطة الرجوع إلى الإصدار السابق.

[Visual QA](plugins/penka/skills/penka-visual-qa/SKILL.md) · [Inspector](plugins/penka/skills/penka-inspector/SKILL.md) · [Benchmark](plugins/penka/skills/penka-benchmark/SKILL.md)

**[🗂️ تصفح دليل المهارات الكامل](docs/SKILLS.md)**

### 🎨 [التصميم المحلي](plugins/penka/skills/penka-local-design/scripts/README.md)

١٦ مسارًا محليًا لمواصفات التصميم والنماذج المترابطة والمكونات ولقطات HTML والفيديو الصامت. تتطلب Python 3.10 أو أحدث دون حزم إضافية أو حساب خارجي. بناء المكونات يحتاج إلى إطار العمل المناسب.

<a name="live"></a>

## ⚡ التعاون الفوري باستخدام WebSocket وSSE

<img src="docs/prism/pulse.svg" width="100%" alt="WebSocket · 1,000 · p95 256.83 ms">

افتح جدولاً مشتركًا في ملفين للمتصفح. عدّل الخلية نفسها مع الاتصال وبدونه، ثم اختر القيمة التي تريد حفظها. غيّر صلاحيات زميلك أثناء العمل. يشمل المختبر طابورًا دائمًا وسجل التعديلات ومثالاً منفصلاً لدمج النصوص عبر Yjs.

[تشغيل المثال](plugins/penka/skills/penka-realtime-engineering/lab/README.md) · [دليل الاتصال](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [نتائج الاختبارات](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

> **اختبار محلي**<br>
> تلقّت 1000 وصلة WebSocket تحديثًا واحدًا عبر عمليتين على جهاز واحد. وصل التحديث إلى 95٪ منها خلال 256.83 مللي ثانية. تتطلب بيئة الإنتاج اختبارًا مستقلاً.

<a name="vitrin"></a>

<img src="docs/prism/s3.svg" width="100%" alt="">

## 🛍️ Vitrin · متجر متعدد اللغات

قارن الصفحة الرئيسية في الوضعين وافتح تفاصيل المنتج. اختر لغة من أعلى الصفحة لتغيير الصور. الطلبات والمدفوعات تجريبية.

<a href="vitrin-ar-light.jpg"><img src="vitrin-ar-light.jpg" alt="Vitrin · المتجر في الوضع الفاتح" width="100%"></a>

<table><tr><td width="50%" align="center"><a href="vitrin-ar-dark.jpg"><img src="vitrin-ar-dark.jpg" alt="Vitrin · المتجر في الوضع الداكن" width="100%"></a><br><sub>المتجر في الوضع الداكن</sub></td><td width="50%" align="center"><a href="vitrin-ar-product.jpg"><img src="vitrin-ar-product.jpg" alt="Vitrin · تفاصيل المنتج ومواصفاته" width="100%"></a><br><sub>تفاصيل المنتج ومواصفاته</sub></td></tr></table>

<a name="examples"></a>

<img src="docs/prism/s4.svg" width="100%" alt="">

## 💬 طلبات جاهزة للتجربة

أرفق الملفات المعنية وقيود المشروع وحدد كيف ستتحقق من النتيجة.

<details>
<summary><b>🎨 تحسين العرض على الهاتف</b></summary>

> راجع صفحة المنتج بعرض ٣٦٠ بكسل. حافظ على ألوان العلامة التجارية وحسّن وضوح السعر وزر الشراء. امنع التمرير الأفقي عند عرض اسم طويل واعرض النتيجة في الوضعين.

</details>

<details>
<summary><b>🛒 مشكلة في السلة</b></summary>

> عند النقر مرتين بسرعة يُضاف المنتج مرتين. أعد إنتاج المشكلة وتتبّع الطلب حتى واجهة API وأضف اختبارات للنقر المتكرر وانقطاع الاتصال.

</details>

<details>
<summary><b>🔎 مراجعة قبل النشر</b></summary>

> اختبر التسجيل بالعربية والإنجليزية باستخدام لوحة المفاتيح فقط. اذكر خطورة كل مشكلة وخطوات تكرارها والحل المقترح. افصل الاختبارات التي تعذّر تنفيذها.

</details>

<a name="faq"></a>

## <img src="docs/prism/i5.svg" width="32" alt=""> أسئلة شائعة

<details>
<summary><b>هل يشمل Penka نموذج ذكاء اصطناعي؟</b></summary>

توفر بيئة التشغيل النموذج والأدوات والصلاحيات. يوفر Penka أدلة وبرامج نصية وأمثلة. راجع الكود قبل تشغيله.

</details>

<details>
<summary><b>هل يعمل دون Codex؟</b></summary>

تدعم بعض البيئات تحميل الحزمة أو الأدلة بشكل منفصل. اتبع تعليمات بيئتك. لم يُنشر Penka في متجر إضافات ChatGPT العام حتى الآن.

</details>

<details>
<summary><b>هل الاستخدام مجاني؟</b></summary>

الاستخدام مجاني حاليًا. لا يسمح ترخيص مكونات Penka الأصلية بتعديلها أو إعادة توزيعها. تحتفظ مكونات الجهات الخارجية بتراخيصها الخاصة.

</details>

<a name="releases"></a>

## <img src="docs/prism/i6.svg" width="32" alt=""> سجل الإصدارات

<details>
<summary><b>10.8.0 · 10.7.0 · 10.6.1 · 10.6.0 · 10.5.0 · 10.4.0</b></summary>

### Penka 10.8.0

١٦ مسارًا محليًا لمواصفات التصميم والنماذج المترابطة والمكونات ولقطات HTML والفيديو الصامت. تتطلب Python 3.10 أو أحدث دون حزم إضافية أو حساب خارجي. بناء المكونات يحتاج إلى إطار العمل المناسب.

### Penka 10.7.0

قياس المحاذاة والمسافات واقتصاص المحتوى حسب عرض الشاشة، واختيار المهارات بمعرّفاتها مع إعطاء الأولوية للتصميم المتجاوب. اختُبرت ٣٦ حالة محلية في الاتجاهين.

### Penka 10.6.1

تحديث اختبار المتصفح ليتوافق مع سياسة أمان المحتوى.

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.6.0

مختبر التعاون المباشر مع تعديلات دون اتصال ومراجعة التعارضات والحضور والصلاحيات والسجل. تم اختبار تحديث واحد عبر ألف اتصال محلي.

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.5.0

تحديثات فورية في القوالب الستة وتدفق أحداث للتطبيقات والخدمات عبر WebSocket وSSE مع استعادة مرتبة واختبارات محلية.

[Realtime](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [Validation](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

### Penka 10.4.0

توجيه بلا تكرار مع حد اختياري لحجم الأدلة وملاحظات محلية معتمدة وفحوص الإصدار. يصدّر مختبر الواجهات متغيرات CSS لثمانية أنماط.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.4.md)

</details>

<details>
<summary><b>10.3.0 → 9.0.0</b></summary>

### Penka 10.3.0

تم اختبار نطاق البيانات في جداول Google وتوقيعات ClamAV الرسمية والاستعادة المحلية عبر HTTPS للقوالب الستة. اختبارات AWS KMS وPower BI بالمحاكاة.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.3.md)

### Penka 10.2.0

اختبارات MySQL وMongoDB وRedis وجداول Google وClamAV. تم فحص أدوات AWS KMS وPower BI بالمحاكاة. راجع نتائج النموذج المحلي وحدود الاختبار.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION.md)

### Penka 10.1.0

٢٧٠ مهارة · معرّفات عشوائية وإدارة الجلسات وتحديث تجزئة كلمات المرور ورمز مؤقت اختياري للمسؤول ومفاتيح مرور وإشعارات محادثة وفحص بيانات PostgreSQL الوصفية واختبارات تشفير محلية. احفظ نسخة احتياطية قبل التحديث. ستنتهي الجلسات القديمة. راجع الأمثلة قبل النشر.

[Security](plugins/penka/skills/penka-security/SKILL.md) · [PQC](plugins/penka/skills/penka-post-quantum/SKILL.md) · [Migration](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 10.0.0

٢٥٥ مهارة · فحص SQLite وخريطة الجداول والنسخ والتحقق وتنظيف النص الفارسي على نسخة مستقلة. سبعة أدلة من خمسة مصادر وستة أنماط وستة تطبيقات محلية للفريق. استخدم بيانات تجريبية. تتطلب الخدمات الخارجية ومقارنة النماذج إعدادًا منفصلًا.

[Database Lab](plugins/penka/skills/penka-database/SKILL.md) · [Team demos](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 9.13.0

اختبر الإصلاحات في نسخ Git منفصلة وقارن التشغيلات وراجع النتائج قبل النشر. تتوفر ستة قوالب محلية لمستخدم واحد وثلاثة أنماط للواجهة ومقارنة الصور والجداول وأمثلة n8n والبرمجة. تحتاج مقارنة النماذج إلى إعداد أوامر التشغيل.

مجموعة الأنماط · اطلب تطبيق الزجاج السائل الشفاف الهجين على شريط التبويب أو اطلب اقتراحات. يُطبّق النمط عند اختياره فقط.

[Liquid Glass · HTML](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.html) · [📖](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.md)

### ملاحظات الإصدار 9.0.0

هوية وشعار Penka وأسماء المهارات الجديدة و٢٠٣ مهارات ومجموعة عامة تضم ٤٠ ملف خط فارسي.

</details>

### 📌 ملاحظات مهمة

المهارات تعليمات ولا تضمن النتائج أو الوصول إلى كل أداة. تعتمد القدرات على البيئة. يستخدم Vitrin بيانات ومدفوعات تجريبية. استُبعد ١٧ ملف خط لم تتضح حقوق إعادة توزيعها.

### 🤝 الحقوق والدعم

تُتاح المواد الأصلية للاستخدام دون إذن بالتعديل أو إعادة التوزيع. تخضع مكونات الجهات الأخرى لتراخيصها الخاصة. الدعم عبر [parsa.nanakar@gmail.com](mailto:parsa.nanakar@gmail.com).

</div>

---

<div align="center">

<a href="#top">↑ العودة للأعلى</a>　·　<a href="mailto:parsa.nanakar@gmail.com">الدعم</a>　·　<a href="https://github.com/SoPenka/Penka">GitHub</a>

</div>
