"""Centralized catalog of all 14 showcase repositories in reverse chronological order (newest first).

To add a 15th project in the future:
1. Append/prepend 1 entry dict here (newest first).
2. Copy its preview.png / demo.gif into assets/repos/<slug>/.
3. Run `python build_site.py` to regenerate index.html and posts/<slug>.html.
"""

from __future__ import annotations

POSTS: list[dict] = [
    # 1 (Newest): resilient-browser-daemon
    {
        "slug": "resilient-browser-daemon",
        "repo_url": "https://github.com/mrhusiling/resilient-browser-daemon",
        "category": "infra_media",
        "form_mode": "quote_scope",
        "date": "2026-12-19",
        "stack": ["Python 3.12", "Chromium CDP", "msvcrt / fcntl", "openpyxl"],
        "badge_en": "CDP Supervisor",
        "badge_zh": "守护进程",
        "badge_ar": "مراقب CDP",
        "title": {
            "en": "Resilient Cross-Platform CDP Browser Daemon & Lock Supervisor",
            "zh": "高可靠跨平台 CDP 浏览器守护循环与并发锁管理器",
            "ar": "مراقب متصفح CDP مقاوم للأعطال مع قفل التزامن وإيقاف آمن",
        },
        "excerpt": {
            "en": "Keeps overnight browser automation stable via /json/version health probes, msvcrt/fcntl profile locks, crash-bubble suppression, and .daemon.stop graceful shutdown.",
            "zh": "专为长时间无人值守自动化打造：CDP 探活复用、Win32/POSIX 文件锁防双开、禁崩溃弹窗与 .daemon.stop 优雅停机。",
            "ar": "يضمن استقرار الأتمتة الليلية عبر فحص /json/version وأقفال الملفات وإيقاف التشغيل الآمن.",
        },
        "challenge": {
            "en": "Concurrent cron jobs racing the same Chromium profile crash browsers or spawn crash-restore dual windows when parent shells close.",
            "zh": "并发脚本争抢同一浏览器配置目录易触发闪退、锁死，非正常退出后的崩溃恢复弹窗更会多弹窗口扰乱脚本。",
            "ar": "تزامن المهام على نفس ملف المتصفح يسبب أعطالاً ونوافذ استعادة مزدوجة تربك الأتمتة.",
        },
        "architecture": {
            "en": "Probes HTTP /json/version before launch, serializes startup with cross-platform file locks, detaches Win32/POSIX process groups, and alternates primary/secondary task queues.",
            "zh": "启动前探活 /json/version 优先复用，跨平台文件锁序列化拉起，独立进程组脱离母终端，结合 history.json 交替轮转任务通道。",
            "ar": "فحص منفذ CDP قبل التشغيل مع قفل متزامن وعزل العمليات وتبديل المسارات تلقائياً.",
        },
        "result": {
            "en": "Zero profile lock collisions across overnight unattended runs, clean Excel telemetry logs, and instant sentinel shutdown.",
            "zh": "通宵无人值守运行零锁死冲突，支持随时放置 .daemon.stop 优雅停机并产出 Excel 运行台账。",
            "ar": "تشغيل مستقر دون تضارب في الأقفال مع تقارير Excel ومعدل استرداد ذاتي كامل.",
        },
        "code": '''def cdp_alive(port: int = 9222, host: str = "127.0.0.1", timeout: float = 1.5) -> bool:
    try:
        with urllib.request.urlopen(f"http://{host}:{port}/json/version", timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return isinstance(data, dict) and ("Browser" in data or "webSocketDebuggerUrl" in data)
    except Exception:
        return False''',
        "form_config": {
            "outputs": ["Custom Python Daemon + Lock Wrapper", "Daemon + Playwright/CDP Worker Script", "Docker/Windows Task Scheduler Setup"],
            "volume_label": {"en": "Target Browsers / Concurrency", "zh": "目标浏览器实例 / 并发规模", "ar": "عدد المتصفحات والتزامن"},
            "volume_default": "1–3 persistent Chrome/Edge CDP profiles on Windows/Linux",
            "specs_label": {"en": "Required Attachments & Workflow Specs", "zh": "必备附件说明与稳定性要求", "ar": "المرفقات المطلوبة ومتطلبات التشغيل"},
            "specs_default": "Please describe target OS, existing Playwright/CDP script flow, and attach sample task queue JSON or error logs.",
        },
    },
    # 2: ffmpeg-tts-video-assembler
    {
        "slug": "ffmpeg-tts-video-assembler",
        "repo_url": "https://github.com/mrhusiling/ffmpeg-tts-video-assembler",
        "category": "infra_media",
        "form_mode": "quote_scope",
        "has_video": True,
        "date": "2026-12-19",
        "stack": ["Python 3.12", "FFmpeg", "Pillow", "openpyxl"],
        "badge_en": "MP4 Pipeline",
        "badge_zh": "视频合成",
        "badge_ar": "مونتاج FFmpeg",
        "title": {
            "en": "Modular 3-Stage FFmpeg + TTS Video Assembler & Multi-Track Mixer",
            "zh": "三阶段模块化 FFmpeg + TTS 配音视频自动合成与混音引擎",
            "ar": "محرك تجميع الفيديو ثلاثي المراحل عبر FFmpeg و TTS",
        },
        "excerpt": {
            "en": "Generates exact timeline.json & .srt captions from TTS audio, renders Ken Burns zoompan scenes, and mixes voice + ducked BGM + timed SFX into +faststart MP4s.",
            "zh": "Stage 1 自动计算配音时间轴与 .srt 字幕，Stage 2 渲染章节卡与 Ken Burns 运镜，Stage 3 实现三轨混音快启 MP4 与 QC 抽帧。",
            "ar": "بناء الخط الزمني وملفات الترجمة .srt وحركة Ken Burns مع مزج 3 طبقات صوتية في فيديو MP4.",
        },
        "challenge": {
            "en": "Manually aligning chapter title cards, narration voiceovers, ducked background music, and timed SFX in GUI editors takes hours per batch.",
            "zh": "手工在剪辑软件里对齐几十条旁白、章节卡片、背景音乐闪避与转场音效极耗时，且局部微调容易整条音画错位。",
            "ar": "مزامنة التعليق الصوتي والبطاقات والموسيقى الخلفية يدوياً تستغرق ساعات لكل مشروع.",
        },
        "architecture": {
            "en": "Deterministic 3-stage pipeline bundling FFmpeg via imageio-ffmpeg: exact timeline offsets, zoompan filters, filter_complex amix, and Excel manifests.",
            "zh": "基于 imageio-ffmpeg 零环境依赖串联三阶段脚本流水线，精准计算累计毫秒偏移并通过 adelay + amix 混音封装。",
            "ar": "خط معالجة من 3 مراحل يدمج FFmpeg و Pillow لحساب الأزمنة بدقة ومزج الصوت تلقائياً.",
        },
        "result": {
            "en": "Produces streaming-ready +faststart .mp4 deliverables, frame-accurate .srt subtitles, QC inspection frames, and timeline workbooks.",
            "zh": "一键产出快启 +faststart MP4、精准 .srt 字幕、QC 抽帧图及完整章节时长 Excel 清单。",
            "ar": "تصدير فيديو MP4 جاهز للبث مع ملف .srt ولقطات فحص الجودة وجدول Excel.",
        },
        "code": '''fc_parts = ["[0:a]volume=0.08[bgm]", "[1:a]adelay=0|0,volume=0.20[sfx0]"]
for ch in timeline["chapters"]:
    delay_ms = int(round(ch["voice_start"] * 1000))
    fc_parts.append(f"[{in_idx}:a]adelay={delay_ms}|{delay_ms},volume=1.0[v{ch['index']}]")
fc_parts.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=longest:normalize=0[aout]")''',
        "form_config": {
            "outputs": ["16:9 + 9:16 MP4 Pipeline Script", "TTS + SRT + 3-Layer Audio Mix Automation", "Batch Render Pipeline + QC Workbook"],
            "volume_label": {"en": "Video Length & Monthly Output", "zh": "单条时长与月产出条数", "ar": "مدة الفيديو والكمية الشهرية"},
            "volume_default": "3–8 min landscape 16:9 + optional 45s 9:16 Shorts",
            "specs_label": {"en": "Required Attachments & Media Specs", "zh": "必备附件与素材规格说明", "ar": "المرفقات المطلوبة ومواصفات الوسائط"},
            "specs_default": "Please attach sample script JSON/text, reference aspect ratio (16:9 / 9:16), BGM/SFX policy, and target TTS voice.",
        },
    },
    # 3: web-crawl-to-api-pipeline
    {
        "slug": "web-crawl-to-api-pipeline",
        "repo_url": "https://github.com/mrhusiling/web-crawl-to-api-pipeline",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "date": "2026-12-19",
        "stack": ["Python 3.12", "HTMLParser", "SQLite SHA-256", "httpx", "openpyxl"],
        "badge_en": "Crawl → API",
        "badge_zh": "增量同步",
        "badge_ar": "مزامنة API",
        "title": {
            "en": "Public HTML Crawl, SHA-256 Change Detection & Backoff API Sync",
            "zh": "公开网页增量采集、SHA-256 哈希判重与指数退避入库管线",
            "ar": "زحف الويب وكشف التغييرات بـ SHA-256 والمزامنة مع API",
        },
        "excerpt": {
            "en": "Zero C-dependency HTMLParser strips noise, prioritizes same-host product/service pages, skips unchanged SHA-256 hashes in SQLite, and pushes diffs with 429/5xx backoff.",
            "zh": "纯标准库 HTMLParser 自动去除脚本噪音与外部广告链接，SQLite 哈希比对跳过未修改页面，支持 429/5xx 指数退避重试与 Excel 同步台账。",
            "ar": "تحليل HTML خفيف مع تتبع تغييرات SHA-256 في SQLite وتجاهل الصفحات غير المتغيرة مع إعادة المحاولة.",
        },
        "challenge": {
            "en": "Re-crawling and re-uploading unchanged supplier pages daily wastes API quotas while transient 503 errors abort naive batch scripts.",
            "zh": "每日全量重抓重推未改版网页浪费接口额度，偶发 429/503 更会导致同步中断。",
            "ar": "إعادة رفع الصفحات غير المتغيرة تهدر حصص API بينما توقف أخطاء 503 السكربتات العادية.",
        },
        "architecture": {
            "en": "Stdlib HTMLParser extracts prose + priority internal links, stores 16-byte SHA-256 digests in SQLite, and retries HTTP pushes with exponential backoff.",
            "zh": "CleanHTMLParser 提取正文与同域高优链接，SQLite 判重标记 CREATED/UPDATED/UNCHANGED，异常自动退避重传。",
            "ar": "استخلاص النصوص النظيفة ومقارنة البصمة في SQLite مع دفع التعديلات فقط.",
        },
        "result": {
            "en": "Eliminates redundant API writes on unchanged pages and exports a clean crawl_sync_ledger.xlsx audit report.",
            "zh": "未改版页面零重复调用，同步产出状态可追踪的 .xlsx 与 utf-8-sig .csv 台账。",
            "ar": "توفير استهلاك API وتصدير سجل تدقيق crawl_sync_ledger.xlsx بالكامل.",
        },
        "code": '''row = conn.execute("SELECT content_hash FROM crawl_state WHERE slug = ?", (item["slug"],)).fetchone()
if row and row[0] == item["content_hash"]:
    return "UNCHANGED"''',
        "form_config": {
            "outputs": ["Formatted Excel (.xlsx) + Sync Ledger", "JSON API Ingest Payload + SQLite State", "Reusable Python Crawler + Retry Script"],
            "volume_label": {"en": "Target URLs / Refresh Frequency", "zh": "目标网址数 / 更新频率", "ar": "عدد الروابط وتكرار التحديث"},
            "volume_default": "20-row free preview across 1–2 public site URLs",
            "specs_label": {"en": "Sample URLs & Required Fields (Attach in Email)", "zh": "请随邮件附上公开网址与所需字段要求", "ar": "أرفق الروابط العامة والحقول المطلوبة في البريد"},
            "specs_default": "Target public URL(s), fields to extract (Title, Specs, Summary, Price), and whether you want diff-only sync.",
        },
    },
    # 4: chrome-mv3-sidepanel-scraper
    {
        "slug": "chrome-mv3-sidepanel-scraper",
        "repo_url": "https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "date": "2026-12-19",
        "stack": ["Chrome MV3", "Side Panel API", "WebCrypto AES-GCM", "Python openpyxl"],
        "badge_en": "Chrome MV3",
        "badge_zh": "浏览器插件",
        "badge_ar": "إضافة Chrome",
        "title": {
            "en": "Chrome Manifest V3 Side-Panel DOM Scraper & AES-GCM Vault",
            "zh": "Chrome MV3 侧边栏只读 DOM 采集插件与 AES-GCM 密钥保险箱",
            "ar": "إضافة Chrome MV3 بلوحة جانبية لاستخراج الجداول وخزنة AES-GCM",
        },
        "excerpt": {
            "en": "Persistent MV3 side panel extracts public tab tables with 4-field deduplication, encrypts user tokens in IndexedDB via AES-256-GCM, and exports BOM CSV + Excel.",
            "zh": "采用 MV3 原生侧边栏（翻页不关闭），IndexedDB WebCrypto 非导出密钥加密配置，4 字段去重导出 utf-8-sig CSV 与 Python 成品 .xlsx。",
            "ar": "لوحة جانبية ثابتة تستخرج الجداول مع منع التكرار وتشفير التوكن عبر WebCrypto AES-GCM.",
        },
        "challenge": {
            "en": "Traditional popup extensions close on every page click while plaintext localStorage credentials introduce security audit risks.",
            "zh": "老式 Popup 插件点击网页即消失导致翻页采集中断，明文保存接口 Token 也极不安全。",
            "ar": "نوافذ Popup تغلق عند النقر على الصفحة بينما تخزين المفاتيح نصياً غير آمن.",
        },
        "architecture": {
            "en": "Manifest V3 service worker + persistent sidePanel + read-only content.js selector + IndexedDB AES-GCM vault + Python openpyxl companion.",
            "zh": "MV3 Service Worker + 持久侧边栏 UI + 零 eval 安全的 DOM 提取器 + 配套 Python .xlsx 格式化脚本。",
            "ar": "هيكل Manifest V3 كامل خالٍ من eval مع محوّل Python المرافق إلى Excel.",
        },
        "result": {
            "en": "Passes automated MV3 CSP checks cleanly and converts multi-page portal tables into deduplicated spreadsheets.",
            "zh": "全面通过自动化 CSP 安全检测与图标校验，多页表格去重导出一步到位。",
            "ar": "توافق كامل مع سياسات CSP وإخراج جداول نظيفة بدون تكرار.",
        },
        "code": '''const key = await crypto.subtle.generateKey({ name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
const iv = crypto.getRandomValues(new Uint8Array(12));
const cipher = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify(obj)));''',
        "form_config": {
            "outputs": ["20-Row Free Sample Export (.xlsx / .csv)", "Custom Chrome MV3 Side-Panel Extension", "Extension + Python Webhook Receiver"],
            "volume_label": {"en": "Portal Type & Sample Rows", "zh": "目标站点类型 / 试做样例行数", "ar": "نوع البوابة وعدد صفوف العينة"},
            "volume_default": "Free 20-row sample extraction from 1 public table/listing page",
            "specs_label": {"en": "Target Page URL & Table Columns (Include in Email)", "zh": "请在邮件附上目标公开页面链接与所需列名", "ar": "أرفق رابط الصفحة العامة والأعمدة المطلوبة"},
            "specs_default": "Target public page URL or saved HTML snippet + exact table fields to extract and deduplicate.",
        },
    },
    # 5: document-ocr-intake-api
    {
        "slug": "document-ocr-intake-api",
        "repo_url": "https://github.com/mrhusiling/document-ocr-intake-api",
        "category": "infra_media",
        "form_mode": "quote_scope",
        "date": "2026-12-19",
        "stack": ["FastAPI", "SQLite", "Pillow", "ISO 7064 Mod 11-2", "openpyxl"],
        "badge_en": "FastAPI OCR",
        "badge_zh": "后端 API",
        "badge_ar": "خادم FastAPI",
        "title": {
            "en": "FastAPI Structured Document OCR Intake, Dedup & Audit Service",
            "zh": "FastAPI 文档结构化 OCR 接入、四字段去重与合规审计服务",
            "ar": "خدمة FastAPI لاستقبال مستندات OCR والتحقق ومنع التكرار",
        },
        "excerpt": {
            "en": "Production FastAPI ingestion endpoint featuring EXIF-safe 1280px downscaling, ISO 7064 Mod 11-2 ID validation, 4-field SQLite dedup, CIDR/Bearer guards, and Excel export.",
            "zh": "包含 1280px 自适应降采样、18 位证件号 Mod 11-2 校验码验证、4 字段 SQLite 幂等去重、每日频次限流与 hmac Bearer + CIDR 鉴权。",
            "ar": "نقطة نهاية FastAPI آمنة مع فحص Mod 11-2 وتقليص الصور وتصدير Excel.",
        },
        "challenge": {
            "en": "High-resolution mobile scans stall OCR workers while duplicate submissions and 1-digit ID OCR typos corrupt compliance ledgers.",
            "zh": "超高清原图阻塞 CPU OCR 推理，重复上传与身份证/税号末位识别误差直接污染台账。",
            "ar": "الصور الضخمة تبطئ المعالجة كما أن تكرار الرفع وأخطاء الأرقام تفسد السجلات.",
        },
        "architecture": {
            "en": "FastAPI APIRouter guarded by constant-time hmac Bearer & CIDR allowlists, EXIF downscale, Mod 11-2 validator, and SQLite composite-key upsert.",
            "zh": "FastAPI 路由整合恒定时间鉴权与网段白名单，前端限高宽压缩后经由 4 字段复合唯一键幂等落库。",
            "ar": "واجهة FastAPI محمية مع التحقق الرياضي وإدارة قاعدة بيانات SQLite.",
        },
        "result": {
            "en": "Verified via FastAPI TestClient across auth rejection, Mod 11-2 validation, rate limits, and styled Excel ledger generation.",
            "zh": "完整通过 TestClient 鉴权、校验、日限流与 Excel 台账导出全链路测试。",
            "ar": "مختبرة بالكامل عبر TestClient للأمان ومنع التكرار وتصدير Excel.",
        },
        "code": '''def make_dedup_key(rec: dict[str, Any]) -> str:
    doc_no = str(rec.get("reg_no") or rec.get("doc_no") or "").strip()
    doc_type = str(rec.get("doc_type") or "").strip()
    issue_date = str(rec.get("issue_date") or "").strip()
    category = str(rec.get("category") or "").strip()
    return f"{doc_no}|{doc_type}|{issue_date}|{category}"''',
        "form_config": {
            "outputs": ["FastAPI Microservice + Docker/SQLite", "FastAPI Router + RapidOCR/ONNX Adapter", "Full Intake API + Excel Audit Exporter"],
            "volume_label": {"en": "Daily Volume & OCR Engine Preference", "zh": "日均单量与部署环境要求", "ar": "حجم الطلبات اليومي وبيئة الاستضافة"},
            "volume_default": "500–5,000 docs/day on Linux VPS or local server",
            "specs_label": {"en": "Required Attachments & Schema Notes", "zh": "必备附件（样例字段/接口规范）", "ar": "المرفقات المطلوبة ومخطط البيانات"},
            "specs_default": "Please attach 1–2 redacted sample document templates, target JSON fields, and authentication/IP whitelist rules.",
        },
    },
    # 6: latex-katex-stem-renderer
    {
        "slug": "latex-katex-stem-renderer",
        "repo_url": "https://github.com/mrhusiling/latex-katex-stem-renderer",
        "category": "vision_stem",
        "form_mode": "quote_scope",
        "interactive_lab": "katex",
        "date": "2026-12-19",
        "stack": ["Python 3.12", "KaTeX", "mhchem", "Unicode AST", "openpyxl"],
        "badge_en": "Interactive STEM Lab",
        "badge_zh": "可交互公式实验室",
        "badge_ar": "مختبر KaTeX التفاعلي",
        "title": {
            "en": "AST Token-Isolated LaTeX, KaTeX & mhchem Normalizer",
            "zh": "LaTeX / KaTeX / mhchem 令牌隔离归一化与 Unicode 转写引擎",
            "ar": "محرك تطبيع صيغ LaTeX و KaTeX و mhchem مع عزل الرموز",
        },
        "excerpt": {
            "en": "Fixes U+1D400–U+1D7FF math tofu boxes, isolates $a < b$ inequalities from HTML escaping, upgrades geometry glyphs, and converts equations into Excel-readable Unicode.",
            "zh": "修复数学字母豆腐块乱码，通过四阶段 Token 隔离防止 html.escape 破坏 $a < b$ 不等式，并能将化学式与分式转成 Excel 可读 Unicode。",
            "ar": "إصلاح الرموز الرياضية المشوهة وحماية المتباينات أثناء تنسيق HTML وتصدير Unicode لـ Excel.",
        },
        "challenge": {
            "en": "LLM/OCR outputs mix U+1D465 math italics (displaying as square tofu) with raw inequalities inside Markdown that html.escape corrupts.",
            "zh": "OCR 与大模型经常混合输出数学字体 Unicode 变体（客户端变方块）与未保护的不等式，导致 KaTeX 渲染崩溃。",
            "ar": "نصوص الذكاء الاصطناعي تخلط رموزاً رياضية مفقودة مع علامات < التي يتلفها ترميز HTML.",
        },
        "architecture": {
            "en": "4-phase token isolation stashes $$...$$, $...$, \\ce{...}, and /IPA/ tokens before escaping Markdown tables/headings, plus an interactive KaTeX normalizer.",
            "zh": "先剥离数学/化学/音标 Token 占位，对外部 Markdown 安全转义与建表后再无损还原，并支持导出普通 Excel 纯文本公式。",
            "ar": "عزل المعادلات بـ 4 مراحل قبل تنسيق Markdown ثم استعادتها مع أداة تحويل لـ Unicode.",
        },
        "result": {
            "en": "Zero KaTeX parser failures across complex STEM batches, cleanly tested in Python unittest and live in the interactive playground below.",
            "zh": "彻底消除混合公式网页渲染报错与 Excel 方块乱码，下方内置实时交互调试台可直接测试。",
            "ar": "صفر أخطاء في عرض KaTeX مع مختبر تفاعلي مباشر في هذه الصفحة.",
        },
        "code": r'''s = re.sub(r"(\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\])", lambda m: save_token(m.group(0)), s)
s = re.sub(r"(\$[^$\n]+?\$|\\\([\s\S]*?\\\))", lambda m: save_token(m.group(0)), s)
s = re.sub(r"(\\ce\{((?:[^{}]|\{[^{}]*\})*)\})", lambda m: save_token(f"${m.group(0)}$"), s)''',
        "form_config": {
            "outputs": ["Python Normalizer Package + Tests", "WebView / KaTeX HTML Pipeline", "Batch LaTeX-to-Unicode Excel Converter"],
            "volume_label": {"en": "Content Volume & Target Platform", "zh": "内容规模与渲染终端（Web / Android / PDF）", "ar": "حجم المحتوى والمنصة المستهدفة"},
            "volume_default": "10,000+ STEM records rendered in WebView / React / Print PDF",
            "specs_label": {"en": "Required Attachments (Attach Raw Broken Examples)", "zh": "必备附件（请附原始乱码文本样本）", "ar": "المرفقات المطلوبة (أمثلة من النصوص المشوهة)"},
            "specs_default": "Please attach 5–10 representative messy LaTeX/OCR/mhchem strings showing the exact rendering glitches to fix.",
        },
    },
    # 7: viewfinder-crop-llm-extractor
    {
        "slug": "viewfinder-crop-llm-extractor",
        "repo_url": "https://github.com/mrhusiling/viewfinder-crop-llm-extractor",
        "category": "vision_stem",
        "form_mode": "quote_scope",
        "date": "2026-12-19",
        "stack": ["Python 3.12", "Pillow", "httpx", "Vision LLM", "openpyxl"],
        "badge_en": "Camera & LLM",
        "badge_zh": "取景裁剪 + AI",
        "badge_ar": "رؤية LLM",
        "title": {
            "en": "FILL_CENTER Camera Viewfinder Inverse Crop & Vision LLM Extractor",
            "zh": "取景框逆矩阵精准裁剪与 Vision LLM 结构化提取器",
            "ar": "خوارزمية قص عدسة الكاميرا بالمصفوفة العكسية واستخراج Vision LLM",
        },
        "excerpt": {
            "en": "Inverse-projects 9:16 mobile viewfinder selections onto 4:3 rotated sensor bitmaps with a 7% (min 28px) margin, optimizes JPEGs, and enforces strict JSON output.",
            "zh": "精确将 9:16 预览框选区反算回 4:3 传感器原图物理像素（含 7%/28px 弹性防切边），EXIF 摆正压缩至 1600px 后调用大模型提取 JSON 写入 Excel。",
            "ar": "إسقاط عكسي دقيق لإطار الكاميرا مع هامش أمان 7% وتقليص EXIF ثم استخراج JSON إلى Excel.",
        },
        "challenge": {
            "en": "Naive percentage crops slice off invoice edges when preview aspect ratios differ from camera sensors, while raw 12MP uploads waste Vision LLM tokens.",
            "zh": "直接按百分比裁剪会在屏幕与传感器宽高比不同时切掉边缘文字，原图直传也会拖慢多模态推理并浪费成本。",
            "ar": "القص بالنسبة المئوية المباشرة يقتطع الحواف عند اختلاف أبعاد الشاشة عن الحساس.",
        },
        "architecture": {
            "en": "Calculates max(pw/rw, ph/rh) scale + center offset, maps UI coordinates inversely, applies LANCZOS resize + EXIF transpose, and strips markdown fences from JSON.",
            "zh": "完整实现 FILL_CENTER 逆矩阵公式，自动处理 90°/270° 旋转交换与 7% 扩边，并使用 env 变量驱动开放视觉模型端点。",
            "ar": "حساب معامل التحجيم والإزاحة عكسياً مع تنظيف مخرجات JSON وتصدير Excel.",
        },
        "result": {
            "en": "Exact boundary preservation on mobile captures and deterministic JSON-to-.xlsx parsing tested in CI.",
            "zh": "移动端框选裁切精度严格对齐，完整覆盖旋转与边框边界测试。",
            "ar": "دقة قص عالية للصور الميدانية مع اختبارات وحدة متكاملة.",
        },
        "code": '''scale = max(preview_width / float(rot_w), preview_height / float(rot_h))
offset_x = (rot_w * scale - preview_width) / 2.0
offset_y = (rot_h * scale - preview_height) / 2.0
raw_left = (norm_l * preview_width + offset_x) / scale
raw_right = (norm_r * preview_width + offset_x) / scale''',
        "form_config": {
            "outputs": ["Python Backend Crop + Vision API Service", "Kotlin/Web Geometry Port + FastAPI Extractor", "End-to-End JSON + Excel Output Pipeline"],
            "volume_label": {"en": "Client Platform & Expected Schema", "zh": "前端相机平台与目标提取字段", "ar": "منصة الكاميرا والمخرجات المطلوبة"},
            "volume_default": "Android CameraX / Web canvas viewfinder + OpenAI-compatible Vision LLM",
            "specs_label": {"en": "Required Attachments (Sample Photos & Target JSON)", "zh": "必备附件（请附原始拍照样本与目标 JSON 字段）", "ar": "المرفقات المطلوبة (صور تجريبية وهيكلة JSON)"},
            "specs_default": "Please attach 2–3 redacted camera photos + target JSON schema so I can scope accuracy and latency.",
        },
    },
    # 8: document-diagram-whitener-lab
    {
        "slug": "document-diagram-whitener-lab",
        "repo_url": "https://github.com/mrhusiling/document-diagram-whitener-lab",
        "category": "vision_stem",
        "form_mode": "quote_scope",
        "interactive_lab": "whitener",
        "date": "2026-12-19",
        "stack": ["Python 3.12", "OpenCV", "NumPy", "Pillow", "openpyxl"],
        "badge_en": "Interactive OpenCV Lab",
        "badge_zh": "可交互 OpenCV 漂白",
        "badge_ar": "مختبر OpenCV التفاعلي",
        "title": {
            "en": "OpenCV Illumination-Division Diagram Whitener & box_2d Cropper",
            "zh": "OpenCV 文档与工程配图光照漂白及 box_2d 裁剪实验室",
            "ar": "مختبر تبييض إضاءة المخططات والوثائق عبر OpenCV",
        },
        "excerpt": {
            "en": "Neutralizes diagonal shadows via MORPH_CLOSE illumination division, deepens fine strokes with MORPH_BLACKHAT, stretches paper background to #FFFFFF, and parses box_2d safely.",
            "zh": "通过形态学闭运算光照除法彻底抹除斜射阴影，结合黑帽算子加深细小线条与文字，导出 95%+ 纯白 #FFFFFF 打印级线稿，并内置下方实时 Canvas 滑块对比。",
            "ar": "إزالة الظلال عبر قسمة الإضاءة المورفولوجية للوصول إلى خلفية #FFFFFF نقية مع مختبر تفاعلي مباشر.",
        },
        "challenge": {
            "en": "Phone photos of worksheets and technical diagrams suffer from dark lamp shadows that turn printed copies grey and smear fine labels.",
            "zh": "手机翻拍配图带有的大面积底灰与灯光阴影，直接打印既费墨又让细小标注模糊不清。",
            "ar": "الصور الملتقطة بالهاتف تحمل ظلال إضاءة تجعل الطباعة داكنة وتطمس التفاصيل.",
        },
        "architecture": {
            "en": "medianBlur denoise -> 31x31 elliptical MORPH_CLOSE + Gaussian illumination map -> division -> 15x15 MORPH_BLACKHAT ink preservation -> 80th-percentile white-point stretch.",
            "zh": "中值降噪 → 31x31 椭圆闭运算估计背景光场 → 光照除法归一化 → 15x15 黑帽保笔画 → 80 分位白场自适应拉伸至纯白。",
            "ar": "تقدير خريطة الإضاءة وقسمتها مع الحفاظ على الخطوط الدقيقة عبر MORPH_BLACKHAT.",
        },
        "result": {
            "en": "Turns shaded 194-luma paper floors into 96.8% pure #FFFFFF print-ready PNGs; test the live Canvas whitener directly inside this post.",
            "zh": "灰暗纸底（亮度 194）一键洗净为 96.8% 纯白（255）打印成片，下方可直接拖动体验实时漂白对比。",
            "ar": "تحويل الخلفيات الرمادية إلى 96.8% أبيض نقي #FFFFFF مع أداة تجربة مباشرة أدناه.",
        },
        "code": '''bg = cv2.morphologyEx(clean_gray, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
bg = cv2.GaussianBlur(bg, (45, 45), 0)
divided = np.clip((gray.astype(np.float32) / np.maximum(bg.astype(np.float32), 1.0)) * 255.0, 0, 255)
blackhat = cv2.morphologyEx(clean_gray, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))).astype(np.float32)''',
        "form_config": {
            "outputs": ["Batch OpenCV Python CLI + Excel Audit", "FastAPI Image Cleaning Endpoint", "Vision box_2d Auto-Crop + Whitener Pipeline"],
            "volume_label": {"en": "Image Batch Size & Resolution", "zh": "图片批次数量与分辨率要求", "ar": "حجم الدفعة ودقة الصور"},
            "volume_default": "100–2,000 scanned diagrams/photos per batch (300 DPI print)",
            "specs_label": {"en": "Required Attachments (2–3 Representative Scans)", "zh": "必备附件（请附 2–3 张有代表性的带阴影原图）", "ar": "المرفقات المطلوبة (2-3 صور تجريبية بها ظلال)"},
            "specs_default": "Please attach 2–3 raw shadowed scans/diagrams plus target output mode (grayscale preserve vs binary print).",
        },
    },
    # 9: api-to-sheets-etl-starter
    {
        "slug": "api-to-sheets-etl-starter",
        "repo_url": "https://github.com/mrhusiling/api-to-sheets-etl-starter",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "date": "2026-12-18",
        "stack": ["Python 3.12", "JSON ETL", "SQLite Upsert", "openpyxl"],
        "badge_en": "API → Excel ETL",
        "badge_zh": "接口入库 ETL",
        "badge_ar": "مزامنة API",
        "title": {
            "en": "Paginated REST API to SQLite Upsert & Excel Sync Pipeline",
            "zh": "分页 REST JSON 接口拉取、SQLite 幂等入库与 Excel 同步器",
            "ar": "سحب JSON متعدد الصفحات ومزامنته مع SQLite و Excel",
        },
        "excerpt": {
            "en": "Flattens nested paginated JSON API feeds, deduplicates via SQLite ON CONFLICT DO UPDATE, and exports typed currency Excel workbooks & BOM CSVs.",
            "zh": "自动遍历分页嵌套 JSON 接口，利用 SQLite 唯一主键幂等更新（不产生重复行），同步导出格式化 .xlsx 与 utf-8-sig .csv。",
            "ar": "تفكيك استجابات JSON وتحديث SQLite بدون تكرار مع تصدير Excel احترافي.",
        },
        "challenge": {
            "en": "Teams manually export paginated JSON endpoints or lose update history when overwriting CSV snapshots daily.",
            "zh": "人工翻页导出 API JSON 费时易漏，每天全量覆盖表格又难以追踪历史增量变更。",
            "ar": "التصدير اليدوي من واجهات API متعب ويفقد سجل التحديثات المتكررة.",
        },
        "architecture": {
            "en": "Cursor/page-number fetcher -> nested JSON flattener -> idempotent SQLite upsert -> styled openpyxl master workbook.",
            "zh": "分页采集器 → 嵌套字段展平 → SQLite ON CONFLICT DO UPDATE → 自动列宽货币格式 Excel 输出。",
            "ar": "ساحب صفحات API وتسطيح JSON وتحديث SQLite وتصدير جدول منسق.",
        },
        "result": {
            "en": "Zero duplicate records across repeated sync runs and ready-to-share client workbooks.",
            "zh": "多次重跑零重复记录，直接输出客户可用的规范财务/运营工作簿。",
            "ar": "صفر تكرارات عبر المزامنة المتكررة مع ملفات جاهزة للإدارة.",
        },
        "code": '''conn.execute("""
    INSERT INTO etl_records (record_id, client, date_iso, total_usd)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(record_id) DO UPDATE SET client=excluded.client, total_usd=excluded.total_usd
""", (rec["id"], rec["client"], rec["date"], rec["amount"]))''',
        "form_config": {
            "outputs": ["Formatted Excel (.xlsx) + SQLite DB", "UTF-8-SIG CSV + Sync Summary", "Reusable Python ETL Sync Script"],
            "volume_label": {"en": "Pages / Endpoints / Sample Size", "zh": "接口页数 / 试做样例行数", "ar": "عدد الصفحات وحجم العينة"},
            "volume_default": "Free 20-row sample flattened from your sample JSON/API endpoint",
            "specs_label": {"en": "API Docs / Sample JSON & Columns (Attach in Email)", "zh": "请随邮件附上样例 JSON 或公开接口文档与目标列名", "ar": "أرفق عينة JSON أو وثائق API والأعمدة المطلوبة"},
            "specs_default": "Attach a redacted JSON payload or public API endpoint docs + target spreadsheet columns.",
        },
    },
    # 10: bank-invoice-reconciler
    {
        "slug": "bank-invoice-reconciler",
        "repo_url": "https://github.com/mrhusiling/bank-invoice-reconciler",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "date": "2026-12-18",
        "stack": ["Python 3.12", "openpyxl", "Bookkeeping Diff", "±3d Window"],
        "badge_en": "3-Tab Reconciler",
        "badge_zh": "银行发票对账",
        "badge_ar": "مطابقة مالية",
        "title": {
            "en": "3-Tab Bank Statement & Invoice Reconciler (±3 Day Settlement Window)",
            "zh": "银行流水与账单自动对账引擎（3 页签输出 + ±3 天到账容差）",
            "ar": "أداة مطابقة كشوف الحساب البنكية والفواتير في 3 أوراق Excel",
        },
        "excerpt": {
            "en": "Matches bank transactions against issued invoices within a ±3 day settlement lag, splitting Verified Matches, Amount Mismatches, and Unmatched exceptions into 3 color-coded Excel sheets.",
            "zh": "自动匹配考虑 ±3 天银行结算时差的流水与发票，精确分拆为 Matched / Mismatch / Unmatched 三个彩色页签，让财务一眼定位坏账与差额。",
            "ar": "مطابقة تلقائية ضمن هامش ±3 أيام مع تقسيم النتائج إلى Matched و Mismatch و Unmatched.",
        },
        "challenge": {
            "en": "Finance teams spend Fridays cross-checking CSV bank feeds against PDFs when wire clearing delays dates by 1–3 days.",
            "zh": "银行入账常比开票晚 1–3 天，VLOOKUP 无法直接匹配，人工逐笔核对极其耗时。",
            "ar": "تأخر التحويلات البنكية 1-3 أيام يربك مطابقة Excel اليدوية ويهدر وقت المحاسبين.",
        },
        "architecture": {
            "en": "Counterparty + reference normalizer, ±3 day date-distance tolerance matcher, and 3-worksheet openpyxl exception workbook.",
            "zh": "收付款方归一化 → 日期 ±3 天窗口容差配对 → 三页签差异高亮工作簿导出。",
            "ar": "توحيد الأسماء ومطابقة نافذة التواريخ مع تلوين الفروقات في 3 أوراق.",
        },
        "result": {
            "en": "Turns hours of Friday manual bookkeeping reconciliation into a deterministic 2-second script run.",
            "zh": "将每周几小时的手工对账压缩为 2 秒全自动差异审计。",
            "ar": "تحويل ساعات المراجعة الأسبوعية إلى ثوانٍ معدودة بدقة متناهية.",
        },
        "code": '''delta_days = abs((bank_date - inv_date).days)
if delta_days <= 3:
    status = "Matched" if abs(bank_amt - inv_amt) < 0.01 else "Amount Mismatch"''',
        "form_config": {
            "outputs": ["3-Tab Audited Excel (.xlsx)", "Exception Summary CSV + .xlsx", "Reusable Reconciliation Python Script"],
            "volume_label": {"en": "Monthly Transactions / Sample Size", "zh": "月度流水笔数 / 免费试对账样例", "ar": "عدد المعاملات وحجم العينة"},
            "volume_default": "Free 20-row sample reconciliation across redacted bank + invoice CSVs",
            "specs_label": {"en": "Attach 20-Row Masked Bank & Invoice CSVs in Email", "zh": "请随邮件附上两份脱敏样例表格及对账容差规则", "ar": "أرفق عينتين مخفيتين لكشف البنك والفواتير مع قواعد المطابقة"},
            "specs_default": "Attach 15–20 masked rows from both your bank export and invoice ledger + date/amount tolerance rules.",
        },
    },
    # 11: ecommerce-price-stock-monitor
    {
        "slug": "ecommerce-price-stock-monitor",
        "repo_url": "https://github.com/mrhusiling/ecommerce-price-stock-monitor",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "date": "2026-12-18",
        "stack": ["Python 3.12", "Snapshot Diff", "Webhook JSON", "openpyxl"],
        "badge_en": "Price & Stock",
        "badge_zh": "价格库存监控",
        "badge_ar": "مراقبة الأسعار",
        "title": {
            "en": "E-Commerce Competitor Price Drop & Stockout Snapshot Monitor",
            "zh": "跨境电商价格波动、缺货下架监控与差异告警管线",
            "ar": "مراقب تغيّر أسعار المتاجر ونفاد المخزون عبر مقارنة اللقطات",
        },
        "excerpt": {
            "en": "Diffs daily catalog snapshots against yesterday's baseline to highlight exact price drops, hikes, restocks, and stockouts in dual-tab Excel & webhook JSON.",
            "zh": "每日自动比对前后两期商品目录快照，精准捕获降价、涨价、补货与缺货 SKU，生成双页签差异报告与 Webhook 告警 JSON。",
            "ar": "مقارنة يومية للقطات الأسعار والمخزون مع تنبيهات فورية في Excel و Webhook JSON.",
        },
        "challenge": {
            "en": "Merchandising managers miss supplier stockouts or competitor flash discounts buried inside 2,000-row exports.",
            "zh": "几千条商品导出表里哪几个 SKU 突然断货或降价，肉眼很难第一时间发现。",
            "ar": "اكتشاف تغيرات الأسعار ونفاد المخزون وسط آلاف المنتجات يدوياً شبه مستحيل.",
        },
        "architecture": {
            "en": "SKU-keyed baseline diff engine -> % delta calculation -> dual-sheet openpyxl (Alerts + Full Snapshot) + webhook JSON payload.",
            "zh": "SKU 主键对比引擎 → 涨跌幅百分比计算 → Alerts 重点告警表与全量快照双页签输出。",
            "ar": "محرك مقارنة بالرمز SKU وحساب النسبة المئوية وتوليد تنبيهات مخصصة.",
        },
        "result": {
            "en": "Surfaces actionable price/stock deltas immediately without drowning teams in unchanged catalog noise.",
            "zh": "直击有变动的商品告警，屏蔽 95% 未变动冗余数据。",
            "ar": "إبراز التغيرات المهمة فوراً وتقارير يومية جاهزة للربط.",
        },
        "code": '''delta = round(curr_price - prev_price, 2)
if prev_stock > 0 and curr_stock == 0:
    alert = "STOCKOUT ALERT"
elif delta < 0:
    alert = f"PRICE DROP ({delta:+.2f})"''',
        "form_config": {
            "outputs": ["Dual-Tab Alert Excel (.xlsx)", "Webhook JSON + Diff CSV", "Scheduled Python Monitor Script"],
            "volume_label": {"en": "Public Catalog SKUs / Cadence", "zh": "商品 SKU 数量 / 监控频率", "ar": "عدد المنتجات ومعدل الفحص"},
            "volume_default": "Free 20-row public SKU snapshot + simulated diff preview",
            "specs_label": {"en": "Public Catalog URLs & Alert Rules (Attach in Email)", "zh": "请随邮件附上公开商品目录网址与告警阈值", "ar": "أرفق روابط المنتجات العامة وقواعد التنبيه"},
            "specs_default": "Public product category URLs + price/stock thresholds and alert output format (Excel / Slack / Webhook).",
        },
    },
    # 12: excel-csv-merge-cleaner (Embeds Interactive Excel Diff Lab!)
    {
        "slug": "excel-csv-merge-cleaner",
        "repo_url": "https://github.com/mrhusiling/excel-csv-merge-cleaner",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "interactive_lab": "excel",
        "date": "2026-12-18",
        "stack": ["Python 3.12", "pandas", "openpyxl", "UTF-8 BOM"],
        "badge_en": "Interactive Excel Lab",
        "badge_zh": "可交互清洗台",
        "badge_ar": "مختبر Excel التفاعلي",
        "title": {
            "en": "Multi-CSV/Excel Merger, Encoding Fixer & Live Diff Workbench",
            "zh": "多表 CSV/Excel 合并去重、乱码修复与实时 Diff 实验室",
            "ar": "دمج وتنظيف ملفات CSV و Excel مع مختبر مقارنة تفاعلي",
        },
        "excerpt": {
            "en": "Consolidates dozens of split regional spreadsheets, fixes UTF-8 BOM & mixed currency strings, standardizes ISO dates, removes duplicates, and includes the live interactive lab inside.",
            "zh": "把几十份格式各异的分部报表合并为 1 份防乱码成品工作簿，统一日期与美元数值并生成 Audit Summary 页签；下方可直接上传本地 CSV 在线体验！",
            "ar": "دمج الملفات المتفرقة وإصلاح الترميز والعملات والتواريخ مع تجربة محلية مباشرة داخل الصفحة.",
        },
        "challenge": {
            "en": "Merging dozens of monthly CSVs crashes Excel while leading zeroes, mixed currency symbols ($1,200 vs USD 850), and duplicate rows break pivot tables.",
            "zh": "几十万行分散报表合并让 Excel 卡死，各种货币写法与乱码符号还会毁掉透视表统计。",
            "ar": "دمج عشرات الملفات يسبب بطء Excel وتلف الأرقام والترميز عند اختلاف التنسيقات.",
        },
        "architecture": {
            "en": "Schema normalizer -> whitespace/title-case cleaner -> ISO date + currency parser -> composite dedup -> styled openpyxl workbook + Audit Summary.",
            "zh": "全链路可开关 Pandas 规则流水线 + utf-8-sig 防乱码导出 + 自动审计汇总页签。",
            "ar": "معالجة قواعد التنظيف وإخراج Excel بترميز BOM وورقة تدقيق شاملة.",
        },
        "result": {
            "en": "Cuts 4-hour manual Excel merges to ~12 seconds; upload a local CSV in the interactive diff workbench below to test live.",
            "zh": "将 4 小时手工合表压缩至 12 秒内完成；下方工作台支持直接导入你的本地 CSV 查看 Diff 与自动生成 Pandas 代码。",
            "ar": "تقليص 4 ساعات عمل يدوي إلى 12 ثانية مع إمكانية اختبار ملف CSV محلياً أدناه.",
        },
        "code": '''df["date"] = df["date"].apply(to_iso_date)
df["amount_usd"] = df["amount"].astype(str).str.replace(r"[^0-9.]", "", regex=True).astype(float)
df = df.drop_duplicates(subset=["email", "date"], keep="first")''',
        "form_config": {
            "outputs": ["Formatted Master Excel (.xlsx)", "UTF-8-SIG Cleaned CSV + Audit Summary", "Cleaned Data + Reusable Pandas Script"],
            "volume_label": {"en": "Files Count / Total Rows", "zh": "待合并文件数 / 总行数", "ar": "عدد الملفات وإجمالي الصفوف"},
            "volume_default": "Free 20-row cleaned preview from 1–2 messy spreadsheets",
            "specs_label": {"en": "Attach Sample Spreadsheets & Cleaning Rules in Email", "zh": "请随邮件附上 1–2 份脱敏表格样例并写明清洗规则", "ar": "أرفق 1-2 ملف عينة مع قواعد التنظيف المطلوبة"},
            "specs_default": "Attach 1–2 sample CSV/XLSX files + required dedup keys, date format, currency normalization, and target columns.",
        },
    },
    # 13: public-web-scraper-starter (Embeds Interactive Scraper IDE!)
    {
        "slug": "public-web-scraper-starter",
        "repo_url": "https://github.com/mrhusiling/public-web-scraper-starter",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "interactive_lab": "scraper",
        "date": "2026-12-18",
        "stack": ["Python 3.12", "Playwright", "BeautifulSoup", "openpyxl"],
        "badge_en": "Interactive Scraper IDE",
        "badge_zh": "可交互采集台",
        "badge_ar": "منصة استخراج حية",
        "title": {
            "en": "Public Web Directory Scraper & Domain-Deduplicated Excel Pipeline",
            "zh": "公开网页目录分页采集、域名去重与 Playwright 实操控制台",
            "ar": "مستخرج أدلة الويب العامة مع إزالة التكرار والتجربة التفاعلية",
        },
        "excerpt": {
            "en": "Extracts paginated public listings politely with domain deduplication, detail-URL enrichment, styled Excel output, and includes the interactive Telemetry Scraper IDE inside.",
            "zh": "针对公开目录站点礼貌限流翻页抓取并按域名去重导出成品表格；文章内嵌 Dark Telemetry 交互采集控制台可动态选列并生成 Playwright 代码。",
            "ar": "استخراج الصفحات العامة وتنظيف النطاقات المكررة مع وحدة تحكم تفاعلية متكاملة.",
        },
        "challenge": {
            "en": "Manual copy-pasting from multi-page directories leaves duplicate branch offices and broken numeric quote columns.",
            "zh": "人工翻上百页黄页/目录极其低效，同一公司多家分店重复出现且报价字段无法排序求和。",
            "ar": "النسخ اليدوي من مئات الصفحات يخلف تكرارات وأخطاء في الأرقام.",
        },
        "architecture": {
            "en": "Polite paginated fetcher -> HTML card parser -> normalized domain dedup -> currency parser -> .xlsx / .csv / .json.",
            "zh": "分页拉取器 → 卡片节点提取 → 域名归一去重 → 数值货币化导出，绝不绕过登录墙或验证码。",
            "ar": "استخلاص الصفحات العامة دون تجاوز أي قيود وصول مع تصدير نظيف.",
        },
        "result": {
            "en": "Delivers clean, deduplicated B2B directories ready for CRM import—test column selection and logs interactively below.",
            "zh": "直接输出可导入 CRM 的去重名录表；下方交互控制台支持增删抓取列并预览实时日志。",
            "ar": "بيانات نظيفة جاهزة للاستيراد في CRM مع تجربة تفاعلية أدناه.",
        },
        "code": '''seen_domains = set()
for card in soup.select("article.listing-card"):
    domain = card.select_one(".domain").get_text(strip=True).lower()
    if domain not in seen_domains:
        seen_domains.add(domain)
        rows.append(parse_card(card))''',
        "form_config": {
            "outputs": ["Formatted Excel (.xlsx)", "UTF-8-SIG CSV + JSON", "Dataset + Commented Playwright Python Script"],
            "volume_label": {"en": "Pages / Estimated Rows", "zh": "预计抓取页数 / 行数", "ar": "عدد الصفحات والصفوف المتوقعة"},
            "volume_default": "Free 20-row sample from your target public directory URL",
            "specs_label": {"en": "Public Target URL & Desired Columns (Include in Email)", "zh": "请随邮件附上公开目标网址及需要的列字段", "ar": "أرفق الرابط العام والحقول المطلوب استخراجها"},
            "specs_default": "Public non-gated URL + required columns (Company, City, Website, Category, Price) and dedup rules.",
        },
    },
    # 14: pdf-to-excel-extractor (Embeds Interactive PDF Studio!)
    {
        "slug": "pdf-to-excel-extractor",
        "repo_url": "https://github.com/mrhusiling/pdf-to-excel-extractor",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "interactive_lab": "pdf",
        "date": "2026-12-18",
        "stack": ["Python 3.12", "pdfplumber", "Regex Anchors", "openpyxl"],
        "badge_en": "Interactive PDF Studio",
        "badge_zh": "可交互 PDF 工作台",
        "badge_ar": "استوديو PDF تفاعلي",
        "title": {
            "en": "Multi-Page PDF Invoice & Statement Extractor to Reconciled Excel",
            "zh": "多页供应商发票与账单 PDF 提取到成品对账 Excel 工作台",
            "ar": "استخراج فواتير وكشوف PDF متعددة الصفحات إلى Excel منسق",
        },
        "excerpt": {
            "en": "Parses messy vendor PDFs with layout anchors, standardizes mixed dates to ISO, formats typed USD currency, flags missing tax IDs, and embeds the live PDF Extraction Studio.",
            "zh": "解析混排多页供应商发票与海关清单，自动统一日期格式与美元数值，异常缺税号标黄提醒；下方可直接粘贴文本或传 .txt 实时提取体验！",
            "ar": "تحليل فواتير PDF وتوحيد التواريخ والعملات وتمييز النواقص مع أداة تجربة حية بالصفحة.",
        },
        "challenge": {
            "en": "Teams manually re-type hundreds of supplier PDFs where MM/DD vs DD-MM dates and missing tax IDs cause reconciliation errors.",
            "zh": "月均上百份供应商 PDF 格式各异，人工抄录极易漏掉缺失税号或混淆月/日日期格式。",
            "ar": "إعادة إدخال مئات ملفات PDF يدوياً يسبب أخطاء في التواريخ والأرقام الضريبية.",
        },
        "architecture": {
            "en": "Page chunker -> anchor & regex parser -> ISO date + float currency normalizer -> Review Needed audit flags -> styled openpyxl .xlsx.",
            "zh": "版面分块 → 正则锚点解析 → ISO 日期与货币转换 → 缺漏标黄稽核 → 成品 Excel + BOM CSV + JSON。",
            "ar": "تقطيع الصفحات واستخراج الحقول وتصدير .xlsx مع تنبيهات المراجعة.",
        },
        "result": {
            "en": "Saves 18+ hours/week with 99.4% extraction accuracy—try custom raw PDF text directly inside the interactive studio below.",
            "zh": "每周节省 18+ 小时人工录入，零静默丢漏；下方交互工作台可立即实测提取规则。",
            "ar": "توفير أكثر من 18 ساعة أسبوعياً بدقة 99.4% مع تجربة حية أدناه.",
        },
        "code": '''flagged = bool(re.search(r"MISSING", chunk, re.IGNORECASE))
records.append({
    "ref_id": id_m.group(0),
    "counterparty": vendor,
    "date": normalize_date(date_m.group(0)),
    "amount_usd": round(float(money_matches[-1].replace(",", "")), 2),
    "audit_status": "Review Needed" if flagged else "Verified",
})''',
        "form_config": {
            "outputs": ["Formatted Excel (.xlsx)", "UTF-8-SIG CSV + JSON", "Full Data + Reusable pdfplumber Script"],
            "volume_label": {"en": "PDF Count / Pages per Batch", "zh": "PDF 份数 / 免费试提样例", "ar": "عدد الملفات والصفحات"},
            "volume_default": "Free 20-row sample preview from 1–2 representative PDFs",
            "specs_label": {"en": "Attach 1–2 Redacted PDFs & Target Columns in Email", "zh": "请随邮件附上 1–2 份（可打码）PDF 样例与所需字段", "ar": "أرفق 1-2 ملف PDF (مع إخفاء البيانات الحساسة) والأعمدة المطلوبة"},
            "specs_default": "Attach 1–2 representative supplier PDFs/statements + target columns (Ref ID, Vendor, ISO Date, Tax, Total).",
        },
    },
]
