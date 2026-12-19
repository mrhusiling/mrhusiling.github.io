[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

<div dir="rtl">

# Raymond Hu — معرض أعمال أتمتة Python والرؤية الحاسوبية وهندسة البيانات

</div>

[![Live Site](https://img.shields.io/badge/Live_Portfolio-mrhusiling.github.io-059669?style=for-the-badge)](https://mrhusiling.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-mrhusiling-0B132B?style=for-the-badge&logo=github)](https://github.com/mrhusiling)
[![Contact](https://img.shields.io/badge/Email-mr.husiling%40gmail.com-0284C7?style=for-the-badge)](mailto:mr.husiling@gmail.com)

<div dir="rtl">

> **المستودع البرمجي لمعرض الأعمال التفاعلي [mrhusiling.github.io](https://mrhusiling.github.io)** — يضم شبكة مشاريع من عمودين، وصفحات دراسات حالة تفصيلية، ومختبرات متصفح تفاعلية، وعارض تكبير الصور Lightbox، مع تبديل فوري بين **الإنجليزية والصينية والعربية (RTL)**.

---

## مجالات الهندسة ودراسات الحالة المشمولة

- **استخراج البيانات والمطابقة المالية والتنظيف**
  - استخراج فواتير وكشوف PDF متعددة الصفحات إلى Excel مع استوديو PDF التفاعلي
  - دمج ملفات CSV/Excel وإصلاح الترميز وتوحيد التواريخ مع مختبر المقارنة الحية
  - مطابقة كشوف الحساب البنكية والفواتير في 3 أوراق عمل (`±3 أيام`)
  - سحب REST API متعدد الصفحات وتحديث SQLite بدون تكرار مع تصدير Excel
  - مراقبة تغيّر أسعار المتاجر ونفاد المخزون عبر مقارنة اللقطات
- **استخراج بيانات الويب وإضافات المتصفح**
  - استخراج أدلة الويب العامة مع إزالة تكرار النطاقات ومنصة Scraper IDE
  - زاحف HTML الخفيف مع بصمة SHA-256 وإعادة المحاولة الأسية لـ API
  - إضافة Chrome MV3 بلوحة جانبية وخزنة مفاتيح WebCrypto AES-GCM
- **الرؤية الحاسوبية و OCR و LaTeX/KaTeX**
  - تبييض المخططات المظللة عبر OpenCV لخلفية `#FFFFFF` مع مختبر تفاعلي مباشر
  - قص عدسة التصوير بالمصفوفة العكسية واستخراج JSON عبر Vision LLM
  - إصلاح رموز الرياضيات المفقودة وتطبيع صيغ KaTeX و `mhchem`
- **خوادم FastAPI وأتمتة الفيديو والمراقبة**
  - خدمة FastAPI لاستقبال وثائق OCR والتحقق الرياضي Mod 11-2 ومنع التكرار
  - تجميع الفيديو ثلاثي المراحل عبر FFmpeg و TTS مع عينة MP4 حية وملفات `.srt`
  - مراقب متصفح CDP مقاوم للأعطال مع فحص `/json/version` وأقفال التزامن

---

## بنية الموقع وإعادة التوليد المحلي

موقع ثابت بالكامل بـ HTML و CSS و JavaScript ويعمل عبر `https://` أو `file:///` مباشرة:

</div>

```text
raymond-hu-portfolio/
├── index.html              # الصفحة الرئيسية من عمودين
├── posts/*.html            # صفحات دراسات الحالة التفصيلية مع التكبير والنماذج
├── blog.css / styles.css   # التنسيق وتوافق RTL وأنماط المختبرات التفاعلية
├── blog.js / app.js        # تعدد اللغات، قائمة البريد، Lightbox والمختبرات
├── catalog_batch_*.py      # تعريفات المشاريع ثلاثية اللغات
├── build_site.py           # مولد الموقع الثابت (`python build_site.py`)
└── assets/repos/<slug>/    # الصور والرسوم المتحركة وعينات MP4
```

<div dir="rtl">

لإضافة دراسة حالة جديدة، أضف بياناتها إلى `catalog_batch_new.py` أو `catalog_batch_data.py` ثم شغّل:

</div>

```bash
python build_site.py
```

<div dir="rtl">

للتواصل المباشر: [mr.husiling@gmail.com](mailto:mr.husiling@gmail.com)

</div>
