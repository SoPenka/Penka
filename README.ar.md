<a name="top"></a>
<div align="center">

[🇬🇧 English](README.en.md) · [🇮🇷 فارسی](README.fa.md) · **🇸🇦 العربية** · [🇷🇺 Русский](README.ru.md) · [🇨🇳 中文](README.zh.md)

<br>
<img src="penka-logo.png" width="116" alt="Penka">

<h1>Penka</h1>
<p dir="rtl"><strong>من تصميم الشاشة الأولى إلى اختبار آخر تعديل</strong></p>

<img alt="Version 10.6.1" src="https://img.shields.io/badge/version-10.6.1-7558F5?style=for-the-badge">
<img alt="270 skills" src="https://img.shields.io/badge/skills-270-00A9A5?style=for-the-badge">
<img alt="40 ملف خط فارسي" src="https://img.shields.io/badge/%D9%85%D9%84%D9%81%20%D8%AE%D8%B7%20%D9%81%D8%A7%D8%B1%D8%B3%D9%8A-40-C85584?style=for-the-badge">

[**⬇️ تنزيل الإصدار 10.6.1**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.6.1-Public.zip)　·　**مجاني حاليًا**

[🧩 الإمكانات](#skills)　 [🛍️ معرض الأعمال](#vitrin)　 [💬 طلبات جاهزة](#examples)　 [🚀 البدء السريع](#start)

</div>

---

<div dir="rtl">

تضم Penka مجموعة من ٢٧٠ أدلة متخصصة لمساعدات الذكاء الاصطناعي. تركّز كل مهارة على مهمة محددة. عند تحسين صفحة الدفع مثلاً، يمكنك مراجعة مسار الشراء، ثم تبسيط النموذج على الهاتف وكتابة اختبارات لحالات فشل الدفع.

<a name="vitrin"></a>

## 🛍️ معرض الأعمال · متجر Vitrin

<a href="vitrin-ar-light.jpg"><img src="vitrin-ar-light.jpg" width="100%" alt="الرئيسية بالوضع الفاتح"></a>

<table dir="rtl">
<tr><td width="50%" align="center"><a href="vitrin-ar-dark.jpg"><img src="vitrin-ar-dark.jpg" width="100%" alt="الرئيسية بالوضع الداكن"></a><br><b>الرئيسية بالوضع الداكن</b></td><td width="50%" align="center"><a href="vitrin-ar-product.jpg"><img src="vitrin-ar-product.jpg" width="100%" alt="تفاصيل المنتج"></a><br><b>تفاصيل المنتج</b></td></tr>
</table>

قارن بطاقات المنتجات في الوضعين، ثم افتح صورة التفاصيل لترى كيف يظهر الوصف والمواصفات بجانب خيارات الشراء. اختر علمًا في الأعلى لمشاهدة الشاشات نفسها بلغة أخرى. المنتجات والطلبات وعمليات الدفع تجريبية.

<a name="skills"></a>

## 🧩 الإمكانات

| مجال العمل | ما الذي يمكنك طلبه من Penka؟ |
| :--- | :--- |
| 🎨 **تصميم الواجهات** | حدّد موضع السعر وخيارات اللون وزر الشراء في صفحة المنتج، وصمّم حالتي التحميل ونفاد المخزون. |
| 🧩 **تطوير الواجهات** | حوّل التصميم إلى مكونات React قابلة لإعادة الاستخدام، ووحّد الألوان والمسافات في CSS وراعِ تفضيلات تقليل الحركة. |
| 🌐 **تعدد اللغات** | راجع عرض النص العربي مع الأرقام ورموز المنتجات، وتحقق من اتجاه الأسهم ومحاذاة الحقول عند تبديل اللغة. |
| ⚙️ **الخادم والبيانات** | ضع أمثلة لطلبات إنشاء الطلبات وردود واجهة API، ووثّق أخطاء التحقق والعلاقة بين الطلب وبنوده. |
| 🔌 **ووردبريس** | راجع صلاحيات الأدوار وتحقق من أثر تعديل الإضافة على حسابات المستخدمين الآخرين. |
| 🧪 **الاختبار وتصحيح الأخطاء** | أعد إنتاج المشكلة وتتبّع سببها في الشيفرة واكتب اختبارًا يفشل قبل الإصلاح وينجح بعده. |
| 📦 **إعداد الإصدار** | لخّص التغييرات وراجع التبعيات ووثّق خطوات النشر والعودة إلى الإصدار السابق. |

<a name="examples"></a>

## 💬 طلبات جاهزة

أرفق الملفات المعنية وقيود المشروع وحدد كيف ستتحقق من النتيجة.

<details open>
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

<a name="start"></a>

## 🚀 البدء السريع

### التثبيت من GitHub باستخدام Codex CLI

تحتاج إلى Git وإصدار من Codex CLI يدعم `codex plugin marketplace`. نفّذ الأوامر في الطرفية دون فك ضغط ملف ZIP.

<div dir="ltr">

```sh
codex plugin marketplace add SoPenka/Penka --ref main --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

تحقّق من ظهور `parsa-dev-studio@penka-public` ضمن `installed` بالإصدار `10.6.1` والحالة `enabled: true`. اسم العرض هو Penka.

**تحديث الفهرس وإعادة التثبيت منه**

<div dir="ltr">

```sh
codex plugin marketplace upgrade penka-public --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

### تنزيل ZIP يدويًا للبيئات المتوافقة الأخرى

[**⬇️ تنزيل الإصدار 10.6.1**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.6.1-Public.zip)

1. نزّل الحزمة وفك ضغطها.
2. استخدم بيئة تدعم تحميل المهارات واتبع تعليماتها.
3. اشرح المشروع والقيود والنتيجة المطلوبة وحدد المهارات المناسبة عند توفر الخيار.
4. راجع التغييرات وشغّل اختبارات المشروع قبل النشر.

> ℹ️ نزّل ملف ZIP. يعتمد التثبيت على دعم بيئة الذكاء الاصطناعي لحزم الإضافات أو المهارات. لم يُقدّم الإصدار العام لمتجر ChatGPT أو يُعتمد فيه بعد.

---

<details>
<summary><b>📋 تفاصيل الإصدار والتراخيص</b></summary>

### 🆕 Penka 10.6.1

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

### 🆕 ملاحظات الإصدار 9.0.0

هوية وشعار Penka وأسماء المهارات الجديدة و٢٠٣ مهارات ومجموعة عامة تضم ٤٠ ملف خط فارسي.

### 📌 ملاحظات مهمة

المهارات تعليمات ولا تضمن النتائج أو الوصول إلى كل أداة. تعتمد القدرات على البيئة. يستخدم Vitrin بيانات ومدفوعات تجريبية. استُبعد ١٧ ملف خط لم تتضح حقوق إعادة توزيعها.

### 🤝 الحقوق والدعم

تُتاح المواد الأصلية للاستخدام دون إذن بالتعديل أو إعادة التوزيع. تخضع مكونات الجهات الأخرى لتراخيصها الخاصة. الدعم عبر [parsa.nanakar@gmail.com](mailto:parsa.nanakar@gmail.com).

</details>

</div>

<p align="center"><a href="#top">↑ العودة إلى الأعلى</a></p>
