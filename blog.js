(() => {
  'use strict';

  const EMAIL = 'mr.husiling@gmail.com';
  const I18N = {
    en: {
      nav_home: 'Home',
      hero_title: 'PYTHON AUTOMATION, AI VISION & DATA ENGINEERING',
      hero_sub: 'Production Automation Case Studies, Real UI Walkthroughs & Open-Source Starters',
      chip_ci: 'Tested Repositories • CI Passing',
      cat_all: 'All Cases',
      cat_data: 'Data, PDF & Scraping',
      cat_vision: 'Vision, OCR & STEM',
      cat_infra: 'API, Media & Daemon',
      pop_title: 'Direct Contact — Raymond Hu',
      pop_gmail: 'Open in Gmail Web',
      pop_mailto: 'Open Default Mail App',
      pop_copy: 'Copy Email Address',
      read_more: 'Explore Case Study →',
      back_home: '← Back to All Case Studies',
      sec_problem: '1. Original Challenge & Interface Overview',
      sec_stages: '2. End-to-End Transformation Walkthrough (Input → Processing → Deliverable)',
      sec_arch: 'Technical Architecture & Configuration Parameters',
      th_param: 'Parameter',
      th_default: 'Default',
      th_purpose: 'Role in Pipeline',
      sec_demo: '3. Live Execution Walkthrough',
      sec_contract: '4. Deliverable Schema & Production Safeguards',
      th_field: 'Output Field / File',
      th_fmt: 'Format / Type',
      th_note: 'Specification',
      sub_safeguards: 'Production Edge Cases Handled',
      sec_code: '5. Core Implementation & Automated Verification',
      sub_tests: 'Automated Test Coverage',
      sec_lab: 'Interactive Browser Playground',
      sec_usecases: '6. Extensible Use Cases Built on This Architecture',
      zoom_hint: 'Click to Zoom',
      side_github: 'Source Repository & CI',
      side_view_gh: 'View Repository on GitHub ↗',
      side_ci: 'GitHub Actions CI: Passing',
      side_jump_sample: 'Request Free Sample ↓',
      side_jump_quote: 'Request Scope & Quote ↓',
      side_deliverables: 'What You Receive',
      deliv_1: '• Documented Python / JS source code',
      deliv_2: '• Automated unit test suite & CLI runner',
      deliv_3: '• Formatted Excel (.xlsx), CSV or JSON outputs',
      deliv_4: '• Setup instructions & async support',
      form_title_sample: 'Request a Free Sample Preview',
      form_sub_sample: 'Verify accuracy on your real files first. Configure your target schema below and attach 1–2 sample files (or a public URL) in your email to mr.husiling@gmail.com.',
      form_attach_sample: 'Required in Email: Attach 1–2 sample PDFs/spreadsheets or paste your public target URL + desired output columns.',
      form_title_quote: 'Project Scope Assessment & Quote',
      form_sub_quote: 'Custom vision, backend API, and media pipelines are scoped by input complexity. Share your environment and email reference files to mr.husiling@gmail.com for timeline & pricing.',
      form_attach_quote: 'Required in Email: Attach 2–3 representative sample inputs (scans, scripts, or specs) and describe your target environment.',
      lbl_output: 'Preferred Deliverable Format',
      lbl_email: 'Your Reply Email (Optional)',
      lbl_preview: 'Ready-to-Send Email Body (To: mr.husiling@gmail.com)',
      btn_gmail: 'Send via Gmail Web ↗',
      btn_mailto: 'Open Mail App (mailto:) ↗',
      btn_copy: 'Copy Brief & Email',
      cap_preview: 'Interface Overview — Click image to enlarge',
      cap_gif: 'Step-by-Step Pipeline Execution — Click animation to enlarge',
    },
    zh: {
      nav_home: '首页',
      hero_title: 'PYTHON 自动化、AI 视觉与数据工程',
      hero_sub: '生产级自动化案例研究、真实界面演示与开源工程样板',
      chip_ci: '经自动化测试验证 • CI 通过',
      cat_all: '全部案例',
      cat_data: '数据清洗、PDF 与抓取',
      cat_vision: '视觉 AI、OCR 与公式排版',
      cat_infra: 'API、音视频与守护进程',
      pop_title: '直接联系 Raymond Hu',
      pop_gmail: '打开 Gmail 网页版写信',
      pop_mailto: '唤起本地默认邮件客户端',
      pop_copy: '复制联系邮箱',
      read_more: '查看深度案例详情 →',
      back_home: '← 返回全部案例首页',
      sec_problem: '一、原始业务需求、痛点与界面总览',
      sec_stages: '二、全链路数据流转演示（原始输入 → 中间处理 → 成品输出）',
      sec_arch: '实现架构与核心参数配置表',
      th_param: '参数名称',
      th_default: '默认值 / 策略',
      th_purpose: '工程作用说明',
      sec_demo: '三、动态运行过程实录',
      sec_contract: '四、标准交付结构与生产边界防翻车机制',
      th_field: '输出字段 / 交付文件',
      th_fmt: '类型 / 格式',
      th_note: '规范说明',
      sub_safeguards: '真实生产环境防错设计',
      sec_code: '五、真实核心代码与自动化测试覆盖',
      sub_tests: '单元测试验证点',
      sec_lab: '在线交互体验区',
      sec_usecases: '六、可直接扩展落地的相似业务场景',
      zoom_hint: '点击放大看细节',
      side_github: 'GitHub 源码与构建状态',
      side_view_gh: '前往 GitHub 仓库 ↗',
      side_ci: 'GitHub Actions 测试已通过',
      side_jump_sample: '填写 Free Sample 试做单 ↓',
      side_jump_quote: '填写项目需求评估单 ↓',
      side_deliverables: '标准交付清单',
      deliv_1: '• 带注释的可复用 Python / JS 源码',
      deliv_2: '• 自动化单元测试脚本与 CLI 启动命令',
      deliv_3: '• 成品 .xlsx 工作簿 / BOM CSV / JSON',
      deliv_4: '• 部署文档与高效书面异步支持',
      form_title_sample: '申请免费试做样例（Free Sample）',
      form_sub_sample: '先看实测结果再决定合作。请配置目标输出要求，并在发往 mr.husiling@gmail.com 的邮件中附上 1–2 份样例文件或公开目标网址。',
      form_attach_sample: '邮件必填提醒：请务必附上 1–2 份代表性样例文件（或公开目标网址）及所需输出字段要求，以便为您生成实测样例。',
      form_title_quote: '项目需求评估与报价（Scope & Quote）',
      form_sub_quote: '视觉处理、API 接口与音视频管线需按实际复杂度评估。请补充环境与规模并附上参考素材发往 mr.husiling@gmail.com，便于精确评估工期与报价。',
      form_attach_quote: '邮件必填提醒：请随邮件附上 2–3 份参考素材/原图/接口文档及运行环境要求，便于快速评估报价。',
      lbl_output: '期望交付形式',
      lbl_email: '您的回信邮箱（选填）',
      lbl_preview: '可直接发送的邮件正文（收件人：mr.husiling@gmail.com）',
      btn_gmail: '用 Gmail 网页版发送 ↗',
      btn_mailto: '用默认邮件客户端发送 ↗',
      btn_copy: '一键复制正文与邮箱',
      cap_preview: '静态界面概览 — 点击图片可灯箱放大',
      cap_gif: '动态执行过程演示 — 点击动图可灯箱放大',
    },
    ar: {
      nav_home: 'الرئيسية',
      hero_title: 'أتمتة PYTHON والرؤية الحاسوبية وهندسة البيانات',
      hero_sub: 'دراسات حالة إنتاجية، عروض واجهات حقيقية ومستودعات برمجية مفتوحة المصدر',
      chip_ci: 'مستودعات مختبرة • اختبارات CI ناجحة',
      cat_all: 'كل المشاريع',
      cat_data: 'البيانات و PDF والاستخراج',
      cat_vision: 'الرؤية الحاسوبية و KaTeX',
      cat_infra: 'الخوادم والفيديو والأتمتة',
      pop_title: 'تواصل مباشر — Raymond Hu',
      pop_gmail: 'فتح عبر Gmail الويب',
      pop_mailto: 'فتح تطبيق البريد الافتراضي',
      pop_copy: 'نسخ البريد الإلكتروني',
      read_more: 'استكشف دراسة الحالة ←',
      back_home: '→ العودة لجميع المشاريع',
      sec_problem: '1. التحدي الأصلي ونظرة عامة على الواجهة',
      sec_stages: '2. مراحل التحويل التفصيلية (المدخلات ← المعالجة ← المخرجات)',
      sec_arch: 'البنية التقنية وجدول المعاملات الأساسية',
      th_param: 'المعامل',
      th_default: 'القيمة الافتراضية',
      th_purpose: 'الدور الهندسي',
      sec_demo: '3. العرض المتحرك للتنفيذ الحي',
      sec_contract: '4. هيكل المخرجات وضمانات الإنتاج',
      th_field: 'الحقل / الملف الناتج',
      th_fmt: 'النوع / الصيغة',
      th_note: 'المواصفات',
      sub_safeguards: 'معالجة الحالات الحدية في الإنتاج',
      sec_code: '5. الكود الأساسي وتغطية الاختبارات الآلية',
      sub_tests: 'حالات الاختبار المتحققة',
      sec_lab: 'مختبر المتصفح التفاعلي',
      sec_usecases: '6. حالات استخدام مشابهة قابلة للتوسيع',
      zoom_hint: 'انقر للتكبير',
      side_github: 'المستودع البرمجي وحالة CI',
      side_view_gh: 'عرض المستودع على GitHub ↗',
      side_ci: 'اختبارات GitHub Actions ناجحة',
      side_jump_sample: 'اطلب عينة مجانية ↓',
      side_jump_quote: 'اطلب تقييم المشروع والسعر ↓',
      side_deliverables: 'ما ستحصل عليه',
      deliv_1: '• كود برمجي موثق بلغة Python / JS',
      deliv_2: '• اختبارات وحدة آلية وأوامر تشغيل CLI',
      deliv_3: '• مخرجات Excel (.xlsx) و CSV و JSON منسقة',
      deliv_4: '• دليل إعداد وتواصل كتابي مرن',
      form_title_sample: 'اطلب معاينة عينة مجانية (Free Sample)',
      form_sub_sample: 'تحقق من الدقة على بياناتك الفعلية أولاً. حدد المخرجات المطلوبة وأرفق 1–2 ملف عينة (أو رابطاً عاماً) عبر mr.husiling@gmail.com.',
      form_attach_sample: 'مطلوب في البريد: أرفق 1–2 ملف عينة أو الرابط العام مع أسماء الأعمدة المطلوبة.',
      form_title_quote: 'تقييم متطلبات المشروع وعرض السعر',
      form_sub_quote: 'تُقدّر مشاريع الرؤية والواجهات والفيديو حسب التعقيد. شارك مواصفاتك وأرفق الملفات المرجعية عبر mr.husiling@gmail.com لتحديد التكلفة والمدة.',
      form_attach_quote: 'مطلوب في البريد: أرفق 2–3 عينات مرجعية أو مواصفات البيئة التقنية.',
      lbl_output: 'صيغة التسليم المفضلة',
      lbl_email: 'بريدك الإلكتروني للرد (اختياري)',
      lbl_preview: 'نص البريد الجاهز للإرسال (إلى: mr.husiling@gmail.com)',
      btn_gmail: 'إرسال عبر Gmail الويب ↗',
      btn_mailto: 'فتح تطبيق البريد (mailto:) ↗',
      btn_copy: 'نسخ النص والبريد',
      cap_preview: 'نظرة عامة على الواجهة — انقر للتكبير',
      cap_gif: 'تنفيذ حي خطوة بخطوة — انقر للتكبير',
    },
  };

  function getSavedLang() {
    const params = new URLSearchParams(window.location.search);
    const q = params.get('lang');
    if (q && I18N[q]) return q;
    try {
      const saved = localStorage.getItem('rh_lang');
      if (saved && I18N[saved]) return saved;
    } catch { /* ignore */ }
    return 'en';
  }

  function applyLanguage(lang) {
    const dict = I18N[lang] || I18N.en;
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : lang;
    document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
    try { localStorage.setItem('rh_lang', lang); } catch { /* ignore */ }

    document.querySelectorAll('[data-lang-btn]').forEach((btn) => {
      btn.setAttribute('aria-pressed', String(btn.dataset.langBtn === lang));
    });

    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.dataset.i18n;
      if (dict[key]) el.textContent = dict[key];
    });

    document.querySelectorAll(`[data-t-${lang}]`).forEach((el) => {
      const val = el.getAttribute(`data-t-${lang}`);
      if (val !== null) el.textContent = val;
    });

    document.querySelectorAll('a[data-post-link]').forEach((a) => {
      const base = a.dataset.baseHref || a.getAttribute('href').split('?')[0];
      a.dataset.baseHref = base;
      a.setAttribute('href', `${base}?lang=${lang}`);
    });
  }

  function initHeaderEmailPopover() {
    const copyBtn = document.getElementById('pop-copy-email');
    if (copyBtn) {
      copyBtn.addEventListener('click', async () => {
        try {
          await navigator.clipboard.writeText(EMAIL);
          const orig = copyBtn.dataset.origLabel || copyBtn.textContent;
          copyBtn.dataset.origLabel = orig;
          copyBtn.textContent = `${EMAIL} ✓`;
          setTimeout(() => { copyBtn.textContent = orig; }, 1600);
        } catch {
          window.prompt('Copy email address:', EMAIL);
        }
      });
    }
  }

  function initGridFilters() {
    const pills = [...document.querySelectorAll('[data-cat-filter]')];
    const cards = [...document.querySelectorAll('.case-card-item[data-cat]')];
    if (!pills.length) return;

    pills.forEach((pill) => {
      pill.addEventListener('click', () => {
        const cat = pill.dataset.catFilter;
        pills.forEach((p) => p.setAttribute('aria-pressed', String(p === pill)));
        cards.forEach((c) => {
          const match = cat === 'all' || c.dataset.cat === cat;
          c.classList.toggle('is-hidden', !match);
        });
      });
    });
  }

  function initLightbox() {
    const dialog = document.getElementById('img-lightbox');
    if (!dialog) return;
    const imgEl = document.getElementById('lightbox-img');
    const capEl = document.getElementById('lightbox-caption');
    const closeBtn = document.getElementById('lightbox-close');

    document.querySelectorAll('[data-zoom-src]').forEach((btn) => {
      btn.addEventListener('click', () => {
        imgEl.src = btn.dataset.zoomSrc;
        imgEl.alt = btn.dataset.zoomAlt || '';
        capEl.textContent = btn.dataset.zoomAlt || '';
        dialog.showModal();
      });
    });

    closeBtn?.addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', (e) => {
      if (e.target === dialog) dialog.close();
    });
  }

  function initCodeCopy() {
    const btn = document.getElementById('code-copy-btn');
    const pre = document.getElementById('core-code-block');
    if (!btn || !pre) return;
    btn.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(pre.textContent);
        const old = btn.textContent;
        btn.textContent = 'Copied ✓';
        setTimeout(() => { btn.textContent = old; }, 1400);
      } catch { /* ignore */ }
    });
  }

  function initInquiryWidget() {
    const form = document.getElementById('inquiry-form');
    if (!form) return;

    const mode = form.dataset.formMode || 'free_sample';
    const projectTitle = form.dataset.projectTitle || 'Python Automation';
    const outSel = document.getElementById('inq-output');
    const volInput = document.getElementById('inq-volume');
    const replyInput = document.getElementById('inq-reply');
    const specsInput = document.getElementById('inq-specs');
    const previewBox = document.getElementById('inq-preview');
    const gmailBtn = document.getElementById('inq-gmail-btn');
    const mailtoBtn = document.getElementById('inq-mailto-btn');
    const copyBtn = document.getElementById('inq-copy-btn');
    const statusEl = document.getElementById('inq-status');

    function rebuildLinks() {
      const subjectTag = mode === 'free_sample' ? '[Free Sample Request]' : '[Project Scope & Quote]';
      const subject = `${subjectTag} ${projectTitle}`;
      const intro = mode === 'free_sample'
        ? `Hi Raymond,\n\nI would like to request a Free Sample for: ${projectTitle}`
        : `Hi Raymond,\n\nI would like a Project Scope & Quote assessment for: ${projectTitle}`;
      const attachLine = mode === 'free_sample'
        ? '[Attachments included in this email: 1-2 sample files or public URL]'
        : '[Attachments included in this email: reference scans/docs/environment specs]';

      const body = [
        intro,
        replyInput.value.trim() ? `- Reply Email: ${replyInput.value.trim()}` : '',
        `- Deliverable Format: ${outSel.value}`,
        `- Scale / Volume: ${volInput.value.trim() || 'TBD'}`,
        `- Specifications & Notes: ${specsInput.value.trim() || 'TBD'}`,
        '',
        attachLine,
      ].filter((line) => line !== '').join('\n');

      previewBox.value = body;
      const su = encodeURIComponent(subject);
      const bo = encodeURIComponent(body);
      gmailBtn.href = `https://mail.google.com/mail/?view=cm&fs=1&to=${encodeURIComponent(EMAIL)}&su=${su}&body=${bo}`;
      mailtoBtn.href = `mailto:${EMAIL}?subject=${su}&body=${bo}`;
    }

    [outSel, volInput, replyInput, specsInput].forEach((el) => {
      if (!el) return;
      el.addEventListener('input', rebuildLinks);
      el.addEventListener('change', rebuildLinks);
    });

    copyBtn?.addEventListener('click', async () => {
      const text = `To: ${EMAIL}\nSubject: ${mode === 'free_sample' ? '[Free Sample]' : '[Scope & Quote]'} ${projectTitle}\n\n${previewBox.value}`;
      try {
        await navigator.clipboard.writeText(text);
        statusEl.textContent = `Copied brief & ${EMAIL} to clipboard!`;
      } catch {
        previewBox.select();
        statusEl.textContent = `Please copy above and send to ${EMAIL}.`;
      }
    });

    rebuildLinks();
  }

  function initWhitenerMiniLab() {
    const beforeCanvas = document.getElementById('mini-whitener-before');
    const afterCanvas = document.getElementById('mini-whitener-after');
    if (!beforeCanvas || !afterCanvas) return;

    const wpInput = document.getElementById('mini-wp');
    const ctInput = document.getElementById('mini-ct');
    const wpVal = document.getElementById('mini-wp-val');
    const ctVal = document.getElementById('mini-ct-val');
    const fileInput = document.getElementById('mini-whitener-file');

    function drawSample() {
      const ctx = beforeCanvas.getContext('2d');
      const w = beforeCanvas.width;
      const h = beforeCanvas.height;
      const g = ctx.createLinearGradient(0, 0, w, h);
      g.addColorStop(0, '#EBE7DC');
      g.addColorStop(1, '#8D95A2');
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = '#0F172A';
      ctx.lineWidth = 3;
      ctx.strokeRect(42, 32, w - 84, h - 64);
      ctx.beginPath();
      ctx.moveTo(110, 260);
      ctx.lineTo(410, 260);
      ctx.lineTo(250, 88);
      ctx.closePath();
      ctx.stroke();
      ctx.strokeStyle = '#1D4ED8';
      ctx.beginPath();
      ctx.arc(255, 198, 44, 0, Math.PI * 2);
      ctx.stroke();
      ctx.fillStyle = '#0F172A';
      ctx.font = 'bold 14px monospace';
      ctx.fillText('SPEC #DI-2026-01** | Ac** En****', 72, 62);
      applyFilter();
    }

    function applyFilter() {
      const wp = Number(wpInput.value);
      const gamma = Number(ctInput.value);
      wpVal.textContent = String(wp);
      ctVal.textContent = gamma.toFixed(2);
      const bCtx = beforeCanvas.getContext('2d');
      const aCtx = afterCanvas.getContext('2d');
      afterCanvas.width = beforeCanvas.width;
      afterCanvas.height = beforeCanvas.height;
      const src = bCtx.getImageData(0, 0, beforeCanvas.width, beforeCanvas.height);
      const dst = aCtx.createImageData(src.width, src.height);
      for (let i = 0; i < src.data.length; i += 4) {
        const lum = 0.299 * src.data[i] + 0.587 * src.data[i + 1] + 0.114 * src.data[i + 2];
        let v = 255;
        if (lum < wp) {
          v = Math.max(0, Math.min(255, Math.round(255 * (1 - Math.pow((wp - lum) / wp, 1 / gamma)))));
        }
        dst.data[i] = v;
        dst.data[i + 1] = v;
        dst.data[i + 2] = v;
        dst.data[i + 3] = 255;
      }
      aCtx.putImageData(dst, 0, 0);
    }

    wpInput.addEventListener('input', applyFilter);
    ctInput.addEventListener('input', applyFilter);
    fileInput?.addEventListener('change', (e) => {
      const f = e.target.files?.[0];
      if (!f) return;
      const img = new Image();
      img.onload = () => {
        beforeCanvas.width = Math.min(640, img.width);
        beforeCanvas.height = Math.round(img.height * (beforeCanvas.width / img.width));
        beforeCanvas.getContext('2d').drawImage(img, 0, 0, beforeCanvas.width, beforeCanvas.height);
        applyFilter();
        URL.revokeObjectURL(img.src);
      };
      img.src = URL.createObjectURL(f);
    });
    drawSample();
  }

  function initKatexMiniLab() {
    const rawEl = document.getElementById('mini-katex-raw');
    const outEl = document.getElementById('mini-katex-unicode');
    const htmlEl = document.getElementById('mini-katex-safe');
    if (!rawEl || !outEl || !htmlEl) return;

    function convert() {
      let s = '';
      for (const ch of rawEl.value) {
        const cp = ch.codePointAt(0);
        if (cp >= 0x1D434 && cp <= 0x1D44D) s += String.fromCharCode(65 + cp - 0x1D434);
        else if (cp >= 0x1D44E && cp <= 0x1D467) s += String.fromCharCode(97 + cp - 0x1D44E);
        else s += ch;
      }
      const plain = s
        .replace(/\\ce\{([^}]+)\}/g, (_, b) => b.replace(/->/g, '→').replace(/H2O/g, 'H₂O').replace(/H2/g, 'H₂').replace(/O2/g, 'O₂'))
        .replace(/\\frac\{([^}]+)\}\{([^}]+)\}/g, '($1)/($2)')
        .replace(/\\sqrt\{([^}]+)\}/g, '√($1)')
        .replace(/\\pm/g, '±')
        .replace(/\$\$?/g, '');
      outEl.textContent = plain;

      const isolated = s
        .replace(/(\\ce\{[^}]+\})/g, (m) => `$${m}$`)
        .replace(/△([A-Za-z]{2,4})/g, '$\\triangle $1$')
        .replace(/(\d+)\s*°/g, '$1^\\circ$');
      htmlEl.textContent = isolated;
    }
    rawEl.addEventListener('input', convert);
    convert();
  }

  function bootBlog() {
    document.querySelectorAll('[data-lang-btn]').forEach((btn) => {
      btn.addEventListener('click', () => applyLanguage(btn.dataset.langBtn));
    });
    applyLanguage(getSavedLang());
    initHeaderEmailPopover();
    initGridFilters();
    initLightbox();
    initCodeCopy();
    initInquiryWidget();
    initWhitenerMiniLab();
    initKatexMiniLab();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', bootBlog);
  } else {
    bootBlog();
  }
})();
