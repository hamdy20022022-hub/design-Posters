# Masar Poster Studio

استوديو لإنتاج حملة إطلاق منصة **مسار** قبل نشر الموقع.

## المراجع البصرية الملزمة
التصاميم الأربعة الأصلية محفوظة دون تعديل داخل `مجلد جديد/`. يجب أن تتبع جميع المخرجات عائلتها البصرية: تدرج أخضر، شعار أبيض مركزي، عناوين عربية بيضاء عريضة، قصاصات صور بحواف فرشاة بيضاء، خرائط ومسارات وعلامات مواقع، هاتف/عدسة مكبرة، وشريط موقع سفلي. راجع `.agents/design-context.md` و`skills/masar-launch-poster/SKILL.md`.

## ما يقدمه الاستوديو
- خطة حملة تشويقية قبل الإطلاق، لا حملة ترويج وجهات عامة.
- محرر Canvas برمجي مع تكوينات مستمدة حصراً من البوسترات الأربعة.
- رفع حتى أربع صور ودمجها بقصاصات فرشاة قابلة للتحرير.
- تركيب النص العربي والشعار الرسمي كطبقات منفصلة.
- تصدير PNG بمقاسات 1:1 و4:5 و9:16 و16:9.
- API خادمي في `api/generate-image.js` لتوليد صور مرجعية عبر Higgsfield.

## المهارات المضافة من GitHub
تم تضمين مهارات مختارة من [ArnavPuri/designskills](https://github.com/ArnavPuri/designskills) تحت `skills/vendor/designskills/` مع ملف MIT الأصلي: سياق التصميم، البوستر، التصميم الرسومي، توليد الصور، الطباعة، التكوين، النقد البصري ومعالجة الصور. قواعد Masar الخاصة تتقدم على الأمثلة العامة.

## التشغيل والنشر
- [افتح الاستوديو على Vercel](https://masar-poster-studio.vercel.app/).
- [افتح نسخة GitHub Pages](https://hamdy20022022-hub.github.io/design-Posters/).
- مشروع Vercel المرتبط بالمستودع: `masar-poster-studio`، والنشر التلقائي من `main`.
- لتفعيل التوليد المباشر، أضف `HF_CREDENTIALS` في Vercel → Project Settings → Environment Variables لبيئات Production وPreview وDevelopment. لا تضع المفتاح في ملفات المتصفح ولا ترسله في المحادثة.
- إنشاء مفتاح API وتمويل رصيده يتم من [Open Higgsfield](https://open.higgsfield.ai/). اشتراك Higgsfield على الموقع ورصيد Higgsfield API منفصلان؛ راجع الأسعار قبل التوليد.
- GitHub Pages يخدم الواجهة الثابتة فقط ولا يشغّل `api/`؛ استخدم رابط Vercel لتفعيل المولد المباشر.

## النشر على Netlify
- إعداد Netlify محفوظ في `netlify.toml`: مجلد النشر هو جذر المستودع، ودوال الخادم في `netlify/functions/`.
- تم تجهيز محول `netlify/functions/generate-image.js` لربط واجهة `/api/generate-image` الحالية بدالة Netlify، مع إبقاء مفتاح Higgsfield على الخادم فقط.
- إعداد الربط الحالي: مستودع GitHub `hamdy20022022-hub/design-Posters` متصل بمشروع Netlify `shiny-bavarois-c791ca`، وفرع النشر المحدد هو `masar/four-image-poster-production` إلى حين مراجعة ودمج طلب التغيير.
- اترك Build command فارغاً، وPublish directory = `.`، وFunctions directory = `netlify/functions` (أو اترك Netlify يقرأها من `netlify.toml`).
- أضف متغير البيئة `HF_CREDENTIALS` في Site configuration → Environment variables إذا أردت تشغيل مولد Higgsfield. لا تضع المفتاح في GitHub أو كود المتصفح.
- بعد أول نشر، اختبر الصفحة الرئيسية ومصمم البوستر، ثم اختبر `/.netlify/functions/generate-image?health=1` للتأكد من استجابة الدالة. وجود متغير Higgsfield لا يعني أن رصيد API متاح؛ يلزم رصيد مستقل لدى المزود.
- تم إنشاء مشروع Netlify باسم `shiny-bavarois-c791ca` وربطه بالمستودع على الفرع `masar/four-image-poster-production`. لم يكتمل أي نشر بعد؛ سجل Netlify يعرض `Skipped due to account credit usage exceeded` لأن رصيد الفريق استُهلك في دورة الفوترة الحالية. بعد استئناف النشر، راجع سجل Deploys واختبر الواجهة والدالة قبل اعتماد الموقع.

## حماية الأصول
لا تستبدل ملفات `مجلد جديد/` الأصلية. المخرجات الجديدة تحفظ في مجلد حملة منفصل، وتظل مسودات حتى الاعتماد البشري.
