(() => {
  'use strict';

  const EMAIL = 'mr.husiling@gmail.com';
  const I18N = {
    en: {
      nav_home: 'Home',
      hero_eyebrow: 'PYTHON AUTOMATION, AI VISION & DATA ENGINEERING BLOG',
      hero_title: 'Production Automation Case Studies, Real UI Walkthroughs & Open-Source Starters',
      hero_sub: '14 tested repositories & interactive labs — ordered newest first. All client identifiers are NDA-masked (**). Inspect any workflow or reach out directly at mr.husiling@gmail.com.',
      cat_all: 'All Cases (14)',
      cat_data: 'Data, PDF & Scraping (8)',
      cat_vision: 'Vision, OCR & STEM (3)',
      cat_infra: 'API, Media & Daemon (3)',
      pop_title: 'Direct Contact — Raymond Hu',
      pop_gmail: 'Open in Gmail Web',
      pop_mailto: 'Open Default Mail App',
      pop_copy: 'Copy Email Address',
      read_more: 'Read Case Study →',
      back_home: '← All Case Studies',
      sec_visual: 'Scenario-Authentic Visual Walkthrough (NDA Masked **)',
      sec_pso: 'Architecture Breakdown',
      lbl_challenge: 'Client Challenge',
      lbl_arch: 'Engineering Architecture',
      lbl_result: 'Verified Outcome',
      sec_code: 'Core Implementation Highlight',
      sec_lab: 'Interactive Browser Lab',
      side_github: 'Source Repository & CI',
      side_view_gh: 'View Repository on GitHub ↗',
      side_ci: 'GitHub Actions CI: Passing',
      side_jump_sample: 'Jump to Free Sample Brief ↓',
      side_jump_quote: 'Jump to Scope & Quote ↓',
      form_title_sample: 'Request a Free Sample Preview',
      form_sub_sample: 'Verify accuracy before committing. Fill out your target schema below and attach 1–2 NDA-safe sample files (or a public URL) in your email to mr.husiling@gmail.com.',
      form_attach_sample: 'Required in Email: Attach 1–2 sample PDFs/spreadsheets or paste your public target URL + desired output columns.',
      form_title_quote: 'Project Scope Assessment & Quote',
      form_sub_quote: 'Custom vision, backend API, or media pipelines are scoped by complexity. Share your specs below and email reference files to mr.husiling@gmail.com for timeline & pricing.',
      form_attach_quote: 'Required in Email: Attach 2–3 representative sample inputs (scans, scripts, or specs) and describe your target environment.',
      lbl_output: 'Preferred Deliverable Format',
      lbl_email: 'Your Reply Email (Optional)',
      lbl_preview: 'Ready-to-Send Email Body (To: mr.husiling@gmail.com)',
      btn_gmail: 'Send via Gmail Web ↗',
      btn_mailto: 'Open Mail App (mailto:) ↗',
      btn_copy: 'Copy Brief & Email',
      tab_png: 'Interface Screenshot',
      tab_gif: 'Animated Walkthrough',
      tab_video: 'Rendered MP4 Sample',
    },
    zh: {
      nav_home: '首页',
      hero_eyebrow: 'PYTHON 自动化、AI 视觉与数据工程实战博客',
      hero_title: '全栈自动化案例库、真实界面演示与开源工程样板',
      hero_sub: '14 个经 CI 验证的开源项目与交互实验室（按最新时间倒序排列）。所有样例已按 NDA 规则用 ** 脱敏，欢迎直接联系 mr.husiling@gmail.com。',
      cat_all: '全部项目 (14)',
      cat_data: '数据清洗、PDF 与抓取 (8)',
      cat_vision: '视觉 AI、OCR 与公式排版 (3)',
      cat_infra: 'API、音视频与守护进程 (3)',
      pop_title: '直接联系 Raymond Hu',
      pop_gmail: '打开 Gmail 网页版写信',
      pop_mailto: '唤起本地默认邮件客户端',
      pop_copy: '复制联系邮箱',
      read_more: '查看案例详情 →',
      back_home: '← 返回全部案例首页',
      sec_visual: '分场景脱敏界面演示（NDA ** 遮罩）',
      sec_pso: '业务拆解与技术架构',
      lbl_challenge: '业务痛点',
      lbl_arch: '核心架构实现',
      lbl_result: '可验证交付结果',
      sec_code: '核心脱敏代码片段',
      sec_lab: '在线交互体验区',
      side_github: 'GitHub 源码与 CI 状态',
      side_view_gh: '前往 GitHub 仓库 ↗',
      side_ci: 'GitHub Actions 测试已通过',
      side_jump_sample: '填写 Free Sample 试做表单 ↓',
      side_jump_quote: '填写需求评估与报价单 ↓',
      form_title_sample: '申请免费试做样例（Free Sample）',
      form_sub_sample: '先看结果再决定合作。请在下方配置目标输出要求，并在发往 mr.husiling@gmail.com 的邮件中附上 1–2 份脱敏样例文件或公开目标网址。',
      form_attach_sample: '邮件必填提醒：请务必附上 1–2 份样例文件（或公开目标网址）及所需输出字段要求，以便为您生成实测样例。',
      form_title_quote: '项目需求评估与报价（Scope & Quote）',
      form_sub_quote: '视觉处理、API 接口与音视频管线需按输入复杂度评估。请在下方补充环境与规模并附上参考素材发往 mr.husiling@gmail.com，便于精准报价。',
      form_attach_quote: '邮件必填提醒：请随邮件附上 2–3 份参考素材/原图/接口文档与预期验收标准，便于快速评估工期与报价。',
      lbl_output: '期望交付形式',
      lbl_email: '您的回信邮箱（选填）',
      lbl_preview: '可直接发送的邮件正文（收件人：mr.husiling@gmail.com）',
      btn_gmail: '用 Gmail 网页版发送 ↗',
      btn_mailto: '用默认邮件客户端发送 ↗',
      btn_copy: '一键复制正文与邮箱',
      tab_png: '真实界面截图',
      tab_gif: '交互过程动图',
      tab_video: '真实 MP4 成片预览',
    },
    ar: {
      nav_home: 'الرئيسية',
      hero_eyebrow: 'مدونة أتمتة Python والرؤية الحاسوبية وهندسة البيانات',
      hero_title: 'دراسات حالة عملية، واجهات حقيقية ومستودعات برمجية مختبرة',
      hero_sub: '14 مشروعاً ومختبراً تفاعلياً مرتبة من الأحدث للأقدم. جميع العينات محمية بالرمز ** وفق NDA. تواصل مباشرة عبر mr.husiling@gmail.com.',
      cat_all: 'كل المشاريع (14)',
      cat_data: 'البيانات و PDF والاستخراج (8)',
      cat_vision: 'الرؤية الحاسوبية و KaTeX (3)',
      cat_infra: 'الخوادم والفيديو والأتمتة (3)',
      pop_title: 'تواصل مباشر — Raymond Hu',
      pop_gmail: 'فتح عبر Gmail الويب',
      pop_mailto: 'فتح تطبيق البريد الافتراضي',
      pop_copy: 'نسخ البريد الإلكتروني',
      read_more: 'اقرأ تفاصيل المشروع ←',
      back_home: '→ العودة لكل المشاريع',
      sec_visual: 'معاينة الواجهة الحقيقية (بيانات محمية **)',
      sec_pso: 'تحليل التحدي والبنية التقنية',
      lbl_challenge: 'مشكلة العميل',
      lbl_arch: 'البنية الهندسية',
      lbl_result: 'النتيجة المتحققة',
      sec_code: 'مقتطف الكود الأساسي',
      sec_lab: 'مختبر تفاعلي مباشر',
      side_github: 'المستودع البرمجي وحالة CI',
      side_view_gh: 'عرض المستودع على GitHub ↗',
      side_ci: 'اختبارات GitHub Actions ناجحة',
      side_jump_sample: 'انتقل لنموذج العينة المجانية ↓',
      side_jump_quote: 'انتقل لتقييم المتطلبات وعرض السعر ↓',
      form_title_sample: 'اطلب معاينة عينة مجانية (Free Sample)',
      form_sub_sample: 'تحقق من الدقة قبل الدفع. حدد المخرجات المطلوبة وأرفق 1–2 ملف عينة (أو رابطاً عاماً) في رسالتك إلى mr.husiling@gmail.com.',
      form_attach_sample: 'مطلوب في البريد: أرفق 1–2 ملف عينة أو الرابط العام مع أسماء الأعمدة المطلوبة.',
      form_title_quote: 'تقييم متطلبات المشروع وعرض السعر',
      form_sub_quote: 'تعتمد مشاريع الرؤية والواجهات والفيديو على مواصفات التشغيل. شارك تفاصيلك وأرفق الملفات المرجعية عبر mr.husiling@gmail.com.',
      form_attach_quote: 'مطلوب في البريد: أرفق 2–3 عينات مرجعية أو مواصفات البيئة التقنية لتقدير التكلفة والمدة بدقة.',
      lbl_output: 'صيغة التسليم المفضلة',
      lbl_email: 'بريدك الإلكتروني للرد (اختياري)',
      lbl_preview: 'نص البريد الجاهز للإرسال (إلى: mr.husiling@gmail.com)',
      btn_gmail: 'إرسال عبر Gmail الويب ↗',
      btn_mailto: 'فتح تطبيق البريد (mailto:) ↗',
      btn_copy: 'نسخ النص والبريد',
      tab_png: 'لقطة الواجهة',
      tab_gif: 'عرض متحرك GIF',
      tab_video: 'مقطع فيديو MP4',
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

    window.dispatchEvent(new CustomEvent('rh:langchange', { detail: { lang } }));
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

  function initMasonryFilters() {
    const pills = [...document.querySelectorAll('[data-cat-filter]')];
    const cards = [...document.querySelectorAll('.masonry-card[data-cat]')];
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

  function initPostMediaTabs() {
    const btns = [...document.querySelectorAll('[data-media-target]')];
    const panels = [...document.querySelectorAll('[data-media-panel]')];
    if (!btns.length) return;

    btns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const target = btn.dataset.mediaTarget;
        btns.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
        panels.forEach((p) => {
          p.hidden = p.dataset.mediaPanel !== target;
        });
      });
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
        ? '[Attachments included in this email: 1-2 redacted sample files or public URL]'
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

    if (copyBtn) {
      copyBtn.addEventListener('click', async () => {
        const text = `To: ${EMAIL}\nSubject: ${mode === 'free_sample' ? '[Free Sample]' : '[Scope & Quote]'} ${projectTitle}\n\n${previewBox.value}`;
        try {
          await navigator.clipboard.writeText(text);
          statusEl.textContent = `Copied brief & ${EMAIL} to clipboard!`;
        } catch {
          previewBox.select();
          statusEl.textContent = `Please copy above and send to ${EMAIL}.`;
        }
      });
    }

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
    if (fileInput) {
      fileInput.addEventListener('change', (e) => {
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
    }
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
    initMasonryFilters();
    initPostMediaTabs();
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
