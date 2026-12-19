"""Rich trilingual case study specs for the 8 core engineering repositories (newest first)."""

NEW_POSTS: list[dict] = [
    {
        "slug": "resilient-browser-daemon",
        "repo_url": "https://github.com/mrhusiling/resilient-browser-daemon",
        "category": "infra_media",
        "form_mode": "quote_scope",
        "badge": {"en": "CDP Supervisor", "zh": "守护进程", "ar": "مراقب CDP"},
        "stack": ["Python 3.12", "Chromium CDP", "msvcrt / fcntl", "openpyxl"],
        "title": {
            "en": "Resilient Cross-Platform CDP Browser Daemon & Lock Supervisor",
            "zh": "高可靠跨平台 CDP 浏览器守护循环与并发锁管理器",
            "ar": "مراقب متصفح CDP مقاوم للأعطال مع قفل التزامن وإيقاف آمن",
        },
        "excerpt": {
            "en": "Keeps unattended browser automation stable overnight via /json/version probes, msvcrt/fcntl profile locks, crash-bubble suppression, and .daemon.stop shutdown.",
            "zh": "专为长时间无人值守自动化打造：CDP 探活复用既有窗口、Win32/POSIX 并发锁防双开、禁崩溃气泡，支持 .daemon.stop 安全退出。",
            "ar": "يضمن استقرار الأتمتة الليلية عبر فحص /json/version وأقفال الملفات وإيقاف التشغيل الآمن.",
        },
        "benchmarks": [
            {"val": "/json/version", "label": {"en": "Live CDP health probe", "zh": "启动前活实例探活", "ar": "فحص جاهزية CDP"}},
            {"val": "msvcrt / fcntl", "label": {"en": "Cross-OS profile lock", "zh": "跨平台防冲突互斥锁", "ar": "قفل ملفات متوافق"}},
            {"val": ".daemon.stop", "label": {"en": "Zero-corruption exit", "zh": "信号文件无损停机", "ar": "إغلاق آمن بدون تلف"}},
        ],
        "challenge": {
            "en": "Scheduled cron/Task Scheduler jobs often launch duplicate Chromium instances against the same user-data-dir, triggering profile corruption, crash-restore popups, or child browser termination when the parent shell exits.",
            "zh": "定时脚本经常对同一个浏览器配置目录重复拉起实例，导致配置文件锁死闪退、弹出两个“崩溃恢复”窗口抢焦点，或母终端关闭连坐杀掉运行中的浏览器。",
            "ar": "تتسبب المهام المجدولة غالباً في تشغيل نسختين على نفس المجلد مما يؤدي لتعطل الجلسة ونوافذ استعادة مزعجة.",
        },
        "architecture": {
            "en": "Probes http://127.0.0.1:PORT/json/version first; if offline, acquires an exclusive OS file lock, launches Chromium with DETACHED_PROCESS + CREATE_BREAKAWAY_FROM_JOB and crash-bubble suppression flags, then executes alternating queue lanes against history.json.",
            "zh": "先探测 CDP /json/version 端口（存在即直接复用）；未启动则通过系统级排他文件锁防并发，附加脱离进程组与禁恢复气泡参数启动单窗口，并在循环中按主/副通道轮转读取任务写回 history.json。",
            "ar": "يفحص المنفذ أولاً لإعادة الاستخدام، ثم يستخدم قفل التزامن وإعدادات العزل لتشغيل نافذة نظيفة وتوزيع المهام بالتناوب.",
        },
        "result": {
            "en": "Runs multi-hour unattended workflows without dual-window popups or lost state checkpoints, exporting audited CSV/Excel telemetry logs every batch.",
            "zh": "通宵无人值守运行零锁死冲突，随时创建 .daemon.stop 信号即可在当前任务或休眠间隙安全结束并输出 Excel 执行日志。",
            "ar": "تشغيل ليلي مستقر بدون تضارب أقفال مع سجلات Excel ومعدل استرداد ذاتي موثوق.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Trigger & Health Probe", "zh": "1. 启动探活与排他加锁", "ar": "1. الفحص والقفل"},
                "detail": {"en": "Checks CDP /json/version + acquires .browser.lock (5s timeout) so overlapping cron runs never race the same profile.", "zh": "探测 127.0.0.1:9222/json/version，未就绪则通过 acquire_process_lock 加排他锁防止多脚本抢占同一目录。", "ar": "التحقق من المنفذ ثم حجز القفل الحصري لمنع التشغيل المتزامن."},
                "sample": "GET http://127.0.0.1:9222/json/version -> OFFLINE | lock acquired -> spawn detached",
            },
            {
                "stage": {"en": "2. Lane Picker & Checkpoint", "zh": "2. 通道轮转调度与断点落盘", "ar": "2. توزيع المسارات وحفظ الحالة"},
                "detail": {"en": "pick_next_task() alternates primary and secondary lanes while skipping task IDs already recorded in history.json.", "zh": "pick_next_task() 跳过 history.json 已完成单号，自动与上一轮相反通道优先交替执行任务。", "ar": "اختيار المهمة التالية بالتناوب وتخطي المهام المكتملة في history.json."},
                "sample": "Last=primary -> Pick JOB-11** (lane=secondary, client=No******* Lo******* LLC) -> COMPLETED",
            },
            {
                "stage": {"en": "3. Graceful Sentinel & Telemetry", "zh": "3. 信号优雅退出与台账导出", "ar": "3. الإيقاف الآمن وتقارير Excel"},
                "detail": {"en": "Checks .daemon.stop during sleep intervals, unlinks sentinel, and saves daemon_telemetry.xlsx + BOM CSV.", "zh": "休眠分段检测 .daemon.stop 文件，检测到即清理信号安全退出并导出冻结表头的 Excel 日志。", "ar": "مراقبة ملف .daemon.stop أثناء الانتظار وحفظ السجلات النهائية في Excel."},
                "sample": "daemon_telemetry.xlsx: 3 rows | status=COMPLETED (green) | cdp_status=ONLINE",
            },
        ],
        "params": [
            {"name": "port", "default": "9222", "desc": {"en": "CDP remote debugging HTTP port", "zh": "Chrome/Edge 远程调试端口号", "ar": "منفذ تصحيح CDP"}},
            {"name": "timeout_sec", "default": "5.0", "desc": {"en": "File lock wait limit before aborting collision", "zh": "进程启动互斥锁最大等待秒数", "ar": "مهلة انتظار القفل الحصري"}},
            {"name": "--hide-crash-restore-bubble", "default": "Enabled", "desc": {"en": "Suppresses dual-window restore UI after abrupt exits", "zh": "屏蔽异常退出后的崩溃恢复弹窗", "ar": "منع نوافذ استعادة الأعطال"}},
            {"name": ".daemon.stop", "default": "Sentinel file", "desc": {"en": "Touch file anywhere in state_dir for clean shutdown", "zh": "在状态目录新建该空文件即可触发安全退出", "ar": "ملف إشارة للإغلاق الآمن"}},
        ],
        "safeguards": [
            {"en": "Win32 CREATE_BREAKAWAY_FROM_JOB automatically falls back to DETACHED_PROCESS when nested inside restricted job objects.", "zh": "Win32 进程组标志支持在受限终端 Job 环境下自动降级回退，避免 OSError。", "ar": "تراجع تلقائي لعلميات فصل العمليات على Windows لتجنب الأخطاء."},
            {"en": "Cross-platform lock automatically switches between msvcrt.locking (Windows) and fcntl.flock (Linux/macOS).", "zh": "锁管理器自动适配 Windows msvcrt 与 Linux/macOS fcntl。", "ar": "تبديل تلقائي لأقفال الملفات بين Windows و Linux/macOS."},
            {"en": "Lock handle always releases inside try/finally even if subprocess spawn raises an exception.", "zh": "异常安全 finally 解锁，杜绝死锁残留。", "ar": "تحرير القفل دائماً ضمن كتلة finally حتى عند وقوع استثناء."},
        ],
        "schema": [
            {"field": "task_id / lane", "fmt": "Text", "note": {"en": "Unique job identifier & balanced queue lane", "zh": "任务单号与轮转队列标记", "ar": "معرف المهمة والمسار"}},
            {"field": "cdp_status / result", "fmt": "Enum + Fill", "note": {"en": "ONLINE / COMPLETED highlighted in green", "zh": "状态枚举与条件着色单元格", "ar": "الحالة مع التلوين الشرطي"}},
            {"field": "history.json", "fmt": "JSON State", "note": {"en": "Idempotent checkpoint preventing duplicate runs", "zh": "断点续跑历史记录防重做", "ar": "سجل الحالة لمنع التكرار"}},
        ],
        "cli_cmd": "python browser_daemon.py --state-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Mock HTTP server verifies cdp_alive() returns True on live /json/version and False on closed ports.", "zh": "本地 Mock HTTP 服务验证 cdp_alive() 端口存活与断开识别。", "ar": "اختبار فحص CDP عبر خادم محلي."},
            {"en": "Verifies acquire_process_lock() & hardened Chrome launch flag construction.", "zh": "验证文件并发锁与防双窗启动参数构建。", "ar": "اختبار القفل وبناء معاملات المتصفح."},
            {"en": "Tests primary/secondary lane alternation and instant 0-round exit when .daemon.stop exists.", "zh": "验证队列交替调度与 .daemon.stop 零轮次安全停机。", "ar": "اختبار تناوب المهام والإغلاق بملف الإشارة."},
        ],
        "similar_use_cases": [
            {"en": "24/7 ERP / portal browser RPA workers running on Windows Server", "zh": "Windows 服务器 24 小时后台 RPA 填报与监控守护", "ar": "أتمتة RPA مستمرة على خوادم Windows"},
            {"en": "Scheduled daily price/account health check workers sharing one Chromium profile", "zh": "多定时脚本共用同一登录态浏览器的防冲突调度器", "ar": "جدولة عدة مهام على ملف متصفح واحد"},
            {"en": "Headless Playwright PDF-printing microservices needing memory-leak auto-recovery", "zh": "长运行 Playwright 渲染服务的自动探活与自愈重启壳", "ar": "إعادة تشغيل تلقائية لخدمات Playwright"},
        ],
        "code": '''@contextlib.contextmanager
def acquire_process_lock(lock_path: Path, timeout_sec: float = 5.0):
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fh = lock_path.open("a+", encoding="utf-8")
    deadline = time.monotonic() + timeout_sec
    acquired = False
    try:
        while time.monotonic() < deadline:
            try:
                if sys.platform == "win32":
                    import msvcrt; msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl; fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                acquired = True; break
            except OSError:
                time.sleep(0.05)
        if not acquired:
            raise TimeoutError(f"Lock timed out: {lock_path}")
        yield
    finally:
        if acquired:
            if sys.platform == "win32":
                import msvcrt; fh.seek(0); msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl; fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
        fh.close()''',
        "form_config": {
            "outputs": ["Custom Python Daemon + Lock Wrapper", "Daemon + Playwright/CDP Worker Script", "Windows Service / Task Scheduler Setup"],
            "volume_label": {"en": "Target Browsers & Concurrency", "zh": "目标浏览器数量与并发需求", "ar": "عدد المتصفحات والتزامن"},
            "volume_default": "1–3 persistent Chromium CDP profiles (Windows / Linux)",
            "specs_label": {"en": "Required Reference Specs (OS, Login Flow, Logs)", "zh": "必备需求信息（操作系统、现有脚本流程或报错日志）", "ar": "المواصفات المطلوبة (النظام، تدفق العمل، السجلات)"},
            "specs_default": "Share your target OS, existing Playwright/Selenium script outline, and crash/concurrency issues to resolve.",
        },
    },
    {
        "slug": "ffmpeg-tts-video-assembler",
        "repo_url": "https://github.com/mrhusiling/ffmpeg-tts-video-assembler",
        "category": "infra_media",
        "form_mode": "quote_scope",
        "has_video": True,
        "badge": {"en": "MP4 Pipeline", "zh": "视频合成", "ar": "مونتاج FFmpeg"},
        "stack": ["Python 3.12", "FFmpeg", "Pillow", "openpyxl"],
        "title": {
            "en": "Modular 3-Stage FFmpeg + TTS Video Assembler & Multi-Track Mixer",
            "zh": "三阶段模块化 FFmpeg + TTS 配音视频自动合成与混音引擎",
            "ar": "محرك تجميع الفيديو ثلاثي المراحل عبر FFmpeg و TTS",
        },
        "excerpt": {
            "en": "Builds exact timeline.json & .srt captions from TTS audio, renders Ken Burns zoompan scenes, and mixes voice + ducked BGM + timed SFX into +faststart MP4s.",
            "zh": "Stage 1 自动计算配音时间轴与 .srt 字幕，Stage 2 渲染章节卡与 Ken Burns 运镜，Stage 3 三轨混音输出快启 MP4 与 QC 抽帧。",
            "ar": "بناء الخط الزمني وملفات .srt وحركة Ken Burns مع مزج 3 طبقات صوتية في فيديو MP4.",
        },
        "benchmarks": [
            {"val": "3 Stages", "label": {"en": "Audio -> Video -> Mux", "zh": "音/画/混流解耦分段", "ar": "معالجة على 3 مراحل"}},
            {"val": "3-Layer amix", "label": {"en": "Voice 0dB + BGM + SFX", "zh": "人声+背景闪避+音效", "ar": "مزج 3 مسارات صوتية"}},
            {"val": "+faststart", "label": {"en": "Web-ready MP4 + SRT", "zh": "秒开 MP4 与帧级字幕", "ar": "MP4 جاهز للبث و .srt"}},
        ],
        "challenge": {
            "en": "Manually syncing chapter cards, voiceovers, ducked background music, and timed SFX in desktop video editors wastes hours per video and makes single-scene revisions tedious.",
            "zh": "手工对齐几十个章节卡片、TTS 旁白、低音量背景乐与转场音效极其耗时，改一句台词往往要重剪整条时间轴。",
            "ar": "مزامنة التعليق الصوتي والبطاقات والموسيقى يدوياً تستغرق ساعات عند أي تعديل بسيط.",
        },
        "architecture": {
            "en": "Stage 1 generates TTS WAVs and writes cumulative offsets to timeline.json + subtitles.srt. Stage 2 renders 16:9 chapter bumpers and zoompan scenes cleanly. Stage 3 runs FFmpeg filter_complex adelay + amix with QC frame extraction and an Excel manifest.",
            "zh": "第一阶段生成配音音轨与精准累计偏移 timeline.json + .srt；第二阶段渲染章节卡与平滑 zoompan 运镜画面；第三阶段通过 filter_complex adelay/amix 合成音画、抽帧 QC 并导出清单。",
            "ar": "توليد الصوت والترجمة، ثم تحريك الشرائح، وأخيراً المزج الصوتي المتزامن واستخراج صورة الجودة.",
        },
        "result": {
            "en": "Turns structured script JSON into web-optimized MP4s, .srt captions, qc_frame_01.jpg, and production_timeline.xlsx without opening a GUI editor.",
            "zh": "无需打开剪辑软件，纯代码全自动产出网络秒开 MP4、精准字幕、质检图与章节时长表。",
            "ar": "تحويل النصوص مباشرة إلى فيديو متكامل مع ملفات الترجمة والرقابة.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Narration Input & Timeline", "zh": "1. 章节文稿与时间轴计算", "ar": "1. النص والخط الزمني"},
                "detail": {"en": "Generates WAV tracks per chapter and computes cumulative card_dur + voice_dur boundaries into timeline.json.", "zh": "为每章合成音轨并累加卡片转场与旁白时长，生成精确毫秒时间戳与 .srt 字幕文件。", "ar": "توليد الصوت وحساب الفواصل الزمنية بدقة لـ subtitles.srt."},
                "sample": "Ch1 start=0.000s, voice_start=0.500s | 00:00:00,500 --> 00:00:01,600",
            },
            {
                "stage": {"en": "2. Zoompan Visual Synthesis", "zh": "2. 章节卡与 Zoompan 画面渲染", "ar": "2. تحريك الشرائح"},
                "detail": {"en": "Renders crisp Pillow cards and applies 2x supersampled FFmpeg zoompan motion for smooth jitter-free pans.", "zh": "使用 Pillow 渲染标题卡与正文图，并通过 2 倍超采样 zoompan 消除静态帧抖动。", "ar": "توليد البطاقات وتطبيق حركة zoompan بدقة مضاعفة."},
                "sample": "scale=1280:720 -> zoompan z='1+0.08*on/N' -> video_clean.mp4",
            },
            {
                "stage": {"en": "3. 3-Layer Audio Mix + QC", "zh": "3. 三层混音与质检产出", "ar": "3. المزج الصوتي وفحص QC"},
                "detail": {"en": "Combines looped BGM (volume=0.08), delayed SFX, and chapter voices via amix normalize=0, muxes +faststart MP4, and extracts qc_frame_01.jpg.", "zh": "将低音 BGM、延迟转场音效与主旁白混音，无损封装为 MP4 并抽取 QC 首帧与 Excel 清单。", "ar": "دمج الموسيقى والمؤثرات والتعليق واستخراج لقطة الجودة وجدول Excel."},
                "sample": "assembled_demo.mp4 (179KB) + subtitles.srt + qc_frame_01.jpg + production_timeline.xlsx",
            },
        ],
        "params": [
            {"name": "card_dur", "default": "0.5s / 1.5s", "desc": {"en": "Chapter title card duration preceding scene audio", "zh": "每章开场标题卡片停留时长", "ar": "مدة بطاقة الفصل"}},
            {"name": "volume (BGM)", "default": "0.08", "desc": {"en": "Automatic background music attenuation below narration", "zh": "背景音乐自动压低比例以突出人声", "ar": "نسبة خفض موسيقى الخلفية"}},
            {"name": "zoompan rate", "default": "1 + 0.08 * progress", "desc": {"en": "Smooth optical push-in ratio across chapter duration", "zh": "画面缓缓推近缩放倍率", "ar": "معدل التقريب التدريجي"}},
            {"name": "-movflags", "default": "+faststart", "desc": {"en": "Moves moov atom to head for instant web playback", "zh": "前置索引实现网页端边下边播", "ar": "تهيئة التشغيل السريع عبر الويب"}},
        ],
        "safeguards": [
            {"en": "Bundles FFmpeg cleanly via imageio-ffmpeg so pipelines run identically on Windows and Ubuntu without system PATH setup.", "zh": "内置 imageio-ffmpeg 调用，Windows 与 Linux CI 开箱运行无需手工配环境变量。", "ar": "اعتماد imageio-ffmpeg لتفادي مشاكل تثبيت النظام."},
            {"en": "Uses normalize=0 inside amix so quiet BGM pauses never distort speech volume levels.", "zh": "amix 显式关闭音量自动归一化（normalize=0），防止空档期间背景噪声突然放大。", "ar": "تعطيل التطبيع التلقائي في amix لحماية ثبات مستوى الصوت."},
            {"en": "Validates file concat paths with .as_posix() and -safe 0 for Windows path compatibility.", "zh": "concat 清单路径统一转 POSIX 斜杠，规避 Windows 反斜杠转义失败。", "ar": "تنسيق المسارات بأسلوب POSIX لضمان التوافق."},
        ],
        "schema": [
            {"field": "assembled_demo.mp4", "fmt": "H.264 / AAC", "note": {"en": "Web-optimized MP4 (+faststart)", "zh": "网页快启封装成片", "ar": "فيديو MP4 متوافق"}},
            {"field": "subtitles.srt", "fmt": "UTF-8 SRT", "note": {"en": "Exact millisecond voice-synced captions", "zh": "精准毫秒对齐外挂字幕", "ar": "ملف ترجمة متزامن"}},
            {"field": "production_timeline.xlsx", "fmt": "OpenPyXL", "note": {"en": "Per-chapter timestamps, durations & scripts", "zh": "各章起止秒数与台本清单", "ar": "جدول الفصول والأزمنة"}},
        ],
        "cli_cmd": "python video_assembler.py --output-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Asserts exact SRT timestamp formatting (00:01:05,432).", "zh": "校验 SRT 毫秒级时间格式格式化正确。", "ar": "اختبار تنسيق أزمنة SRT."},
            {"en": "End-to-end FFmpeg test renders a real multi-chapter MP4 (>5KB), extracts QC frame JPEG, SRT, and Excel manifest.", "zh": "端到端真实 FFmpeg 合成测试：验证 MP4 成片、QC 抽帧图、SRT 与 Excel 清单生成。", "ar": "اختبار إنتاج فعلي لملف MP4 وصورة الجودة."},
        ],
        "similar_use_cases": [
            {"en": "Automated YouTube / Shorts explainer videos generated from Notion/Markdown scripts", "zh": "Notion/文稿批量自动化生产长视频与 9:16 短视频", "ar": "أتمتة فيديوهات الشرح والـ Shorts"},
            {"en": "Multilingual product training decks combining AI voiceovers + slide decks", "zh": "多语种产品培训课件配音 + 字幕自动合成", "ar": "دمج الدورات التدريبية متعددة اللغات"},
            {"en": "E-commerce catalog showcase reels generated from SKU images & pricing sheets", "zh": "商品图与价格表自动生成带配音营销短视频", "ar": "توليد فيديوهات لكتالوجات المتاجر"},
        ],
        "code": '''# Stage 3: 3-Layer Audio Mix (BGM + SFX + Chapter Narration) + Faststart Mux
inputs = ["-stream_loop", "-1", "-i", str(bgm_wav), "-i", str(sfx_wav)]
fc_parts = ["[0:a]volume=0.08[bgm]", "[1:a]adelay=0|0,volume=0.20[sfx0]"]
mix_labels = ["[bgm]", "[sfx0]"]
for ch in timeline["chapters"]:
    in_idx = inputs.count("-i")
    inputs.extend(["-i", ch["wav_path"]])
    delay_ms = int(round(ch["voice_start"] * 1000))
    lbl = f"[v{ch['index']}]"
    fc_parts.append(f"[{in_idx}:a]adelay={delay_ms}|{delay_ms},volume=1.0{lbl}")
    mix_labels.append(lbl)
fc_parts.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=longest:normalize=0[aout]")''',
        "form_config": {
            "outputs": ["16:9 + 9:16 MP4 Pipeline Script", "TTS + SRT + 3-Layer Audio Mix Automation", "Batch Render Pipeline + QC Workbook"],
            "volume_label": {"en": "Video Length & Monthly Output", "zh": "单条时长与月产出量", "ar": "مدة الفيديو والكمية الشهرية"},
            "volume_default": "3–8 min landscape 16:9 + optional 45s 9:16 Shorts",
            "specs_label": {"en": "Reference Materials (Sample Script, TTS Voice, Brand Assets)", "zh": "请附参考资料（试作脚本格式、TTS 引擎与片头尾规范）", "ar": "المواد المرجعية (نص عينة، نوع الصوت، الأبعاد)"},
            "specs_default": "Attach a sample chapter script, target aspect ratios (16:9 / 9:16), subtitle styling, and preferred TTS provider.",
        },
    },
    {
        "slug": "web-crawl-to-api-pipeline",
        "repo_url": "https://github.com/mrhusiling/web-crawl-to-api-pipeline",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "badge": {"en": "Crawl → API", "zh": "增量同步", "ar": "مزامنة API"},
        "stack": ["Python 3.12", "HTMLParser", "SQLite SHA-256", "httpx", "openpyxl"],
        "title": {
            "en": "Public HTML Crawl, SHA-256 Change Detection & Backoff API Sync",
            "zh": "公开网页增量采集、SHA-256 哈希判重与指数退避入库管线",
            "ar": "زحف الويب وكشف التغييرات بـ SHA-256 والمزامنة مع API",
        },
        "excerpt": {
            "en": "Zero-C-dependency HTMLParser strips scripts/ads, prioritizes same-host product routes, skips unchanged SHA-256 pages in SQLite, and retries 429/5xx pushes automatically.",
            "zh": "纯标准库 HTMLParser 自动剔除脚本与外站广告链接，SQLite 比对内容 SHA-256 跳过未变更页面，遇 429/503 自动指数退避重试。",
            "ar": "تحليل HTML خفيف مع تتبع تغييرات SHA-256 في SQLite وتجاهل الصفحات الثابتة مع إعادة المحاولة.",
        },
        "benchmarks": [
            {"val": "SHA-256", "label": {"en": "Skip unchanged pages", "zh": "未改版页面自动跳过", "ar": "تخطي الصفحات الثابتة"}},
            {"val": "0 C-Deps", "label": {"en": "Stdlib HTMLParser", "zh": "纯标准库零编译依赖", "ar": "بدون مكتبات C معقدة"}},
            {"val": "2^n Backoff", "label": {"en": "429/5xx resilient sync", "zh": "瞬时限流退避重传", "ar": "إعادة محاولة تصاعدية"}},
        ],
        "challenge": {
            "en": "Blindly re-crawling and pushing every supplier catalog page wastes API rate quotas, while off-host ad links and transient HTTP 503 errors interrupt synchronization.",
            "zh": "每天全量抓取推送会浪费接口配额并污染更新记录，页面内的外链广告和偶发 503 网关错误更会让同步任务半途失败。",
            "ar": "إعادة رفع الصفحات الثابتة تهدر حصص API كما تقطع أخطاء 503 العابرة المزامنة.",
        },
        "architecture": {
            "en": "CleanHTMLParser removes <script>/<style>/<svg>, retains same-host priority links (/products, /services, /spec), checks SHA-256 digests in SQLite crawl_state, and executes configurable backoff HTTP POSTs.",
            "zh": "CleanHTMLParser 剥离脚本样式标签并筛选同域高价值路由；与 SQLite crawl_state 哈希比对区分为 CREATED/UPDATED/UNCHANGED，按指数退避策略推送入库并导出台账。",
            "ar": "تنظيف HTML وتصفية الروابط ثم مقارنة البصمة في SQLite ودفع التعديلات مع إعادة المحاولة.",
        },
        "result": {
            "en": "Zero duplicate uploads for unmodified pages and deterministic audit reporting in crawl_sync_ledger.xlsx + utf-8-sig CSV.",
            "zh": "内容未变零冗余推送，每次执行自动归档含哈希值与 HTTP 状态码的 Excel 同步审计表。",
            "ar": "صفر تكرار للصفحات غير المتغيرة مع تقرير Excel شامل للحالة.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Raw Multi-Host HTML", "zh": "1. 含噪音与外链的原始网页", "ar": "1. صفحة HTML الأصلية"},
                "detail": {"en": "Raw pages contain inline <script> blocks, tracking links, and off-host ad anchors.", "zh": "原始页面充斥 <script>、<style> 代码以及外站广告跳出链接。", "ar": "صفحات تحتوي على سكربتات وروابط إعلانية خارجية."},
                "sample": "<script>track()</script><h1>Precision Series</h1><a href='/products/v20'>Specs</a><a href='https://ad.example'>Ad</a>",
            },
            {
                "stage": {"en": "2. Clean Parse + Hash Diff", "zh": "2. 洁净提取与 SHA-256 比对", "ar": "2. التنظيف وفحص التجزئة"},
                "detail": {"en": "Extracts clean prose + normalized slug + 16-char SHA-256 hash; marks identical hashes UNCHANGED to bypass POST.", "zh": "剥离非文本节点并计算 16 位内容哈希，库内一致即标 UNCHANGED 直接省去接口写入。", "ar": "استخلاص النص الصافي ومقارنة البصمة لتخطي الصفحات غير المعدلة."},
                "sample": "slug='ap-bu-valves' | hash='9f4a21c8e0b71204' | Attempt 1 (503) -> Backoff -> Attempt 2 (200 OK)",
            },
            {
                "stage": {"en": "3. API Payload & Sync Ledger", "zh": "3. 接口入库与台账交付", "ar": "3. المزامنة وجدول Excel"},
                "detail": {"en": "Outputs verified JSON payloads and writes frozen-header crawl_sync_ledger.xlsx + BOM CSV.", "zh": "推送标准化 JSON 至目标后端，同时输出带状态列与哈希指纹的 Excel 台账。", "ar": "دفع البيانات للواجهة الخلفية وتصدير crawl_sync_ledger.xlsx."},
                "sample": "crawl_sync_ledger.xlsx -> CREATED (HTTP 200) | UNCHANGED (Skipped API)",
            },
        ],
        "params": [
            {"name": "PRIORITY_KEYWORDS", "default": "product, service, spec...", "desc": {"en": "Same-host URL whitelist tokens to crawl deeper", "zh": "同域优先下钻路径关键词列表", "ar": "كلمات مسارات الأولوية"}},
            {"name": "max_retries", "default": "3", "desc": {"en": "Retry count on 429 / 5xx status codes", "zh": "遇到 429/5xx 响应时的最大重试次数", "ar": "عدد محاولات الإعادة"}},
            {"name": "base_delay_sec", "default": "0.25", "desc": {"en": "Initial delay scaled by 2^attempt", "zh": "指数退避基础等待秒数（按 2 的幂增长）", "ar": "فترة الانتظار الأولية"}},
            {"name": "INGEST_API_URL", "default": "env var", "desc": {"en": "Configurable target webhook or CMS endpoint", "zh": "通过环境变量配置的目标入库接口地址", "ar": "نقطة نهاية API من البيئة"}},
        ],
        "safeguards": [
            {"en": "Strips javascript:, mailto:, tel:, and off-domain URLs before queuing sub-pages.", "zh": "入队前强制过滤 javascript:/mailto: 及跨站外链，防止爬虫跑偏。", "ar": "تصفية الروابط الخارجية والزائفة قبل الزحف."},
            {"en": "Auto-detects HTTP header and <meta charset> encodings with graceful UTF-8 fallback.", "zh": "自动嗅探响应头与 meta charset 编码，彻底解决老旧网页乱码。", "ar": "اكتشاف ترميز الصفحة تلقائياً لتفادي تشوه الحروف."},
            {"en": "4xx client configuration errors fail fast instead of wasting backoff retries.", "zh": "对 400/401/404 等非瞬时错误立即终止，不盲目空转重试。", "ar": "إيقاف فوري لأخطاء العميل غير المؤقتة."},
        ],
        "schema": [
            {"field": "slug / url", "fmt": "Text Key", "note": {"en": "Deterministic host+title SQLite primary key", "zh": "由域名与标题生成的稳定唯一键", "ar": "مفتاح فريد من النطاق والعنوان"}},
            {"field": "content_hash", "fmt": "16-char Hex", "note": {"en": "SHA-256 fingerprint for delta detection", "zh": "正文变更检测 SHA-256 摘要", "ar": "بصمة SHA-256 للمقارنة"}},
            {"field": "sync_action / http_status", "fmt": "Enum + Int", "note": {"en": "CREATED / UPDATED / UNCHANGED + HTTP code", "zh": "同步动作状态与接口响应码", "ar": "حالة المزامنة ورمز الاستجابة"}},
        ],
        "cli_cmd": "python crawler_pipeline.py --output-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Verifies <script>/<style> removal and filtering of off-host / non-priority links.", "zh": "验证脚本文本剥离与跨站/低优先链接过滤逻辑。", "ar": "اختبار إزالة الضوضاء وتصفية الروابط."},
            {"en": "Simulates 503 -> 503 -> 200 recovery via push_with_backoff() injectable transport.", "zh": "模拟两次 503 抖动后第三次重试 200 成功恢复。", "ar": "اختبار التعافي من أخطاء 503."},
            {"en": "Tests CREATED vs UNCHANGED SQLite idempotency and Excel ledger output.", "zh": "测试同内容重复推送返回 UNCHANGED 及 Excel 导出。", "ar": "اختبار منع الرفع المكرر في SQLite."},
        ],
        "similar_use_cases": [
            {"en": "B2B distributor / vendor product page synchronization into Shopify, Django, or Notion", "zh": "供应商官网产品变更增量同步至 Shopify / 自建商城", "ar": "مزامنة صفحات الموردين مع المتاجر"},
            {"en": "Compliance/policy monitor alerting Slack or internal databases only when text diffs occur", "zh": "法规公告与条款页面文本变化监控告警系统", "ar": "مراقبة تحديثات اللوائح والصفحات"},
            {"en": "Knowledge base / documentation indexer feeding vector databases incrementally", "zh": "公开技术文档增量拉取并切片推送至向量库", "ar": "تحديث قواعد المعرفة والوثائق تلقائياً"},
        ],
        "code": '''def push_with_backoff(payload, endpoint=None, transport_fn=None, max_retries=3, base_delay_sec=0.25):
    target = endpoint or os.getenv("INGEST_API_URL", "https://api.example.com/v1/ingest")
    for attempt in range(max_retries):
        status, body = transport_fn(target, payload, headers) if transport_fn else _post(target, payload)
        if 200 <= status < 300:
            return {"ok": True, "status": status, "attempts": attempt + 1}
        if status not in (429, 500, 502, 503, 504):
            break
        if attempt + 1 < max_retries and base_delay_sec > 0:
            time.sleep(base_delay_sec * (2 ** attempt))
    return {"ok": False, "status": status, "attempts": max_retries}''',
        "form_config": {
            "outputs": ["Formatted Excel (.xlsx) + Sync Ledger", "JSON API Ingest Payload + SQLite State", "Reusable Python Crawler + Retry Script"],
            "volume_label": {"en": "Target Public Sites & Frequency", "zh": "目标公开站点数 / 同步频率", "ar": "عدد المواقع ومعدل المزامنة"},
            "volume_default": "Free 20-row sample crawl from 1–2 public URLs",
            "specs_label": {"en": "Attach Public URL(s) & Required Output Fields", "zh": "请随邮件附上公开网址与需要提取同步的字段", "ar": "أرفق الروابط العامة والحقول المطلوبة"},
            "specs_default": "Public URLs + required fields (Title, Specs, Price, Description) and whether incremental diffing is needed.",
        },
    },
    {
        "slug": "chrome-mv3-sidepanel-scraper",
        "repo_url": "https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "badge": {"en": "Chrome MV3", "zh": "浏览器插件", "ar": "إضافة Chrome"},
        "stack": ["Chrome MV3", "Side Panel API", "WebCrypto AES-GCM", "Python openpyxl"],
        "title": {
            "en": "Chrome Manifest V3 Side-Panel DOM Scraper & AES-GCM Vault",
            "zh": "Chrome MV3 侧边栏只读 DOM 采集插件与 AES-GCM 密钥保险箱",
            "ar": "إضافة Chrome MV3 بلوحة جانبية لاستخراج الجداول وخزنة AES-GCM",
        },
        "excerpt": {
            "en": "Persistent MV3 side panel extracts active-tab tables with 4-field deduplication, secures API settings inside IndexedDB WebCrypto AES-GCM, and exports BOM CSV + Excel.",
            "zh": "符合 MV3 规范的持久化侧边栏插件，支持翻页不关闭抓取、IndexedDB WebCrypto 不可导出密钥加密存储，以及配套 Python 成品 Excel 转换器。",
            "ar": "لوحة جانبية ثابتة تستخرج الجداول مع منع التكرار وتشفير المفاتيح عبر WebCrypto AES-GCM.",
        },
        "benchmarks": [
            {"val": "AES-256-GCM", "label": {"en": "Non-extractable WebCrypto", "zh": "浏览器非导出硬件级密钥", "ar": "تشفير مفاتيح محلي"}},
            {"val": "4-Field Key", "label": {"en": "DOM + Python dedup", "zh": "端到端四字段联合去重", "ar": "منع تكرار رباعي الحقول"}},
            {"val": "Zero eval()", "label": {"en": "Strict MV3 CSP hygiene", "zh": "严格零不安全 DOM 注入", "ar": "توافق أمني مع CSP"}},
        ],
        "challenge": {
            "en": "Extension popups collapse the moment a user clicks pagination controls on a portal, while storing integration tokens in plaintext chrome.storage exposes credentials.",
            "zh": "传统 Popup 弹窗一点网页翻页就自动关闭，多页之间常采出重复行，而且直接明文保存接口 Token 存在安全审计隐患。",
            "ar": "تختفي نوافذ Popup عند التنقل بين الصفحات، وتخزين مفاتيح الربط نصياً يعرضها للخطر.",
        },
        "architecture": {
            "en": "Registers chrome.sidePanel.setPanelBehavior({ openPanelOnActionClick: true }), injects a read-only content.js DOM collector on demand via scripting, encrypts tokens with non-extractable WebCrypto AES-GCM keys in IndexedDB, and exports BOM CSV or formatted .xlsx.",
            "zh": "Service Worker 注册点击图标自动打开侧边栏；按需通过 scripting 注入只读脚本采集表格行并构建 4 字段去重键；配置由 IndexedDB 生成非导出 AES-GCM 密钥密文落盘。",
            "ar": "تفعيل اللوحة الجانبية وفق MV3، حقن مستخرج DOM عند الطلب، تشفير الإعدادات وتصدير CSV/Excel.",
        },
        "result": {
            "en": "Enables side-by-side manual browsing + one-click capture workflows across paginated web tables with automated MV3 schema/icon tests.",
            "zh": "客户边浏览分页边点击扫描即可累加去重记录并导出防乱码 CSV 与格式化 Excel。",
            "ar": "تصفح واستخراج متزامن عبر الصفحات مع تصدير فوري لملفات نظيفة.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Active Tab DOM Rows", "zh": "1. 网页表格 DOM 与重叠分页", "ar": "1. صفوف الجدول النشط"},
                "detail": {"en": "Portal displays overlapping paginated rows (LST-90** repeated across page boundaries).", "zh": "网页列表在翻页时重复返回 LST-90** 记录。", "ar": "تظهر الجداول صفوفاً مكررة عبر الصفحات."},
                "sample": "<tr><td>LST-90**</td><td>Ac** Su**** Co.</td><td>Hardware</td><td>2026-12-09</td></tr> (x2)",
            },
            {
                "stage": {"en": "2. Side-Panel Extract + Vault", "zh": "2. 侧边栏提取与 AES-GCM 加密", "ar": "2. الاستخراج وخزنة AES-GCM"},
                "detail": {"en": "content.js builds refId|entity|category|dateStr Set dedup and renders rows via safe textContent (no innerHTML).", "zh": "content.js 计算四字段去重键后仅用 textContent 渲染表格，并将 Webhook 配置 AES-GCM 加密。", "ar": "تصفية التكرار وبناء الواجهة عبر textContent الآمن مع تشفير الإعدادات."},
                "sample": "AES-GCM { iv: [12 bytes], ct: [cipher] } | Unique Rows: 2 / 3",
            },
            {
                "stage": {"en": "3. BOM CSV + Python .xlsx", "zh": "3. 防乱码 CSV 与 Python 成品 Excel", "ar": "3. تصدير CSV و .xlsx"},
                "detail": {"en": "Downloads UTF-8 BOM CSV directly from side panel or pipes JSON snapshot through export_to_excel.py.", "zh": "侧边栏直接下载 BOM CSV，或用配套 Python 脚本导出冻结表头 .xlsx 工作簿。", "ar": "تنزيل CSV بترميز BOM أو تحويل لقطات JSON إلى .xlsx منسق."},
                "sample": "sidepanel_records.xlsx: RefId | Entity | Category | Date | DedupKey (Frozen Header)",
            },
        ],
        "params": [
            {"name": "openPanelOnActionClick", "default": "true", "desc": {"en": "Opens docked MV3 Side Panel cleanly (never the invalid 'Icon' property)", "zh": "点击扩展图标打开持久侧边栏的正确 MV3 属性", "ar": "تفعيل فتح اللوحة عند النقر"}},
            {"name": "AES-GCM length", "default": "256-bit", "desc": {"en": "Non-extractable CryptoKey stored in IndexedDB", "zh": "IndexedDB 托管的 256 位不可导出密钥", "ar": "مفتاح تشفير 256 بت"}},
            {"name": "CSV prefix", "default": "\\uFEFF", "desc": {"en": "Prepends UTF-8 BOM so Microsoft Excel reads CJK/Arabic cleanly", "zh": "写入 BOM 头确保 Excel 打开不乱码", "ar": "إضافة BOM لتوافق Excel"}},
        ],
        "safeguards": [
            {"en": "Verifies actual 16x16, 48x48, and 128x128 PNG icon dimensions in unittest so Chrome Web Store packaging never rejects.", "zh": "单元测试校验 16/48/128 真实图标尺寸，防止 Chrome 商店打包失败。", "ar": "اختبار أبعاد الأيقونات الفعلية وفق متطلبات Chrome."},
            {"en": "Automated test scans all JS files for zero eval() and zero innerHTML sinks.", "zh": "测试脚本强制扫描 JS 代码禁用 eval() 与 innerHTML。", "ar": "فحص تلقائي لخلو الكود من eval و innerHTML."},
            {"en": "No conflicting default_popup defined alongside setPanelBehavior.", "zh": "移除冲突的 default_popup 字段确保侧边栏正常唤起。", "ar": "تجنب تعارض default_popup مع اللوحة الجانبية."},
        ],
        "schema": [
            {"field": "refId / entity", "fmt": "Text", "note": {"en": "Primary listing identifier & normalized name", "zh": "条目编号与实体名称", "ar": "المرجع والاسم"}},
            {"field": "category / dateStr", "fmt": "Text / ISO", "note": {"en": "Classification and timestamp field", "zh": "分类与日期字段", "ar": "الفئة والتاريخ"}},
            {"field": "dedupKey", "fmt": "Composite", "note": {"en": "Deterministic 4-field uniqueness key", "zh": "四字段唯一联合去重键", "ar": "مفتاح التفرد رباعي الحقول"}},
        ],
        "cli_cmd": "python export_to_excel.py --output-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Validates MV3 manifest_version==3, sidePanel permission, icon dimensions, and zero eval/innerHTML.", "zh": "校验 MV3 清单规范、真实图标尺寸及脚本 CSP 安全规范。", "ar": "فحص توافق Manifest V3 وسياسة CSP."},
            {"en": "Asserts export_to_excel.py collapses duplicate rows and creates sidepanel_records.xlsx + .csv.", "zh": "验证 Python 转换器准确剔除重复行并生成 .xlsx 与 .csv。", "ar": "اختبار إزالة التكرار والتصدير إلى Excel."},
        ],
        "similar_use_cases": [
            {"en": "Internal browser assistant for operations teams copying order/invoice tables into Google Sheets or ERP", "zh": "运营/外勤团队在内部系统边看边抓入库的 Chrome 效率侧边栏工具", "ar": "مساعد متصفح لنقل الجداول إلى أنظمة ERP"},
            {"en": "Recruiting / supplier sourcing extension bookmarking verified profile cards without leaving the page", "zh": "B2B 寻源与候选人档案侧边栏采集整理扩展", "ar": "إضافة تجميع ملفات الموردين أو المرشحين"},
            {"en": "Authenticated human-in-the-loop workflow helper (user logs in manually, extension reads current visible DOM safely)", "zh": "人工登录后的合法半自动辅助采集插件（不绕过权限，仅读取用户当前可见数据）", "ar": "أداة مساعدة للقراءة الآمنة بعد تسجيل دخول المستخدم"},
        ],
        "code": '''// Non-extractable IndexedDB WebCrypto AES-256-GCM vault + safe DOM table rendering
async function encryptPayload(obj) {
  const key = await getOrCreateAesKey();
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const data = new TextEncoder().encode(JSON.stringify(obj));
  const cipher = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, data);
  return { iv: Array.from(iv), ct: Array.from(new Uint8Array(cipher)) };
}''',
        "form_config": {
            "outputs": ["20-Row Free Sample Export (.xlsx / .csv)", "Custom Chrome MV3 Side-Panel Extension", "Extension + Python Webhook Receiver"],
            "volume_label": {"en": "Target Portal & Sample Scope", "zh": "目标站点类型 / 免费试提样例", "ar": "نوع الموقع ونطاق العينة"},
            "volume_default": "Free 20-row sample extraction from 1 public table/listing page",
            "specs_label": {"en": "Attach Target URL / HTML Sample & Desired Columns", "zh": "请随邮件附上公开页面链接（或保存的 HTML）及所需字段", "ar": "أرفق الرابط العام أو ملف HTML والأعمدة المطلوبة"},
            "specs_default": "Include your public page URL + table columns to extract and whether API push / Excel export is needed.",
        },
    },
    {
        "slug": "document-ocr-intake-api",
        "repo_url": "https://github.com/mrhusiling/document-ocr-intake-api",
        "category": "infra_media",
        "form_mode": "quote_scope",
        "badge": {"en": "FastAPI OCR", "zh": "后端 API", "ar": "خادم FastAPI"},
        "stack": ["FastAPI", "SQLite", "Pillow", "ISO 7064 Mod 11-2", "openpyxl"],
        "title": {
            "en": "FastAPI Structured Document OCR Intake, Dedup & Audit Service",
            "zh": "FastAPI 文档结构化 OCR 接入、四字段去重与合规审计服务",
            "ar": "خدمة FastAPI لاستقبال مستندات OCR والتحقق ومنع التكرار",
        },
        "excerpt": {
            "en": "Production FastAPI ingestion endpoint featuring EXIF-safe 1280px downscaling, ISO 7064 Mod 11-2 ID checksum validation, 4-field SQLite dedup, CIDR/Bearer guards, and Excel export.",
            "zh": "文档入库 API 骨架：EXIF 摆正与 1280px 自适应降采样、18 位证件号 Mod 11-2 校验码验证、4 字段 SQLite 去重、每日频次限流与 hmac Bearer + CIDR 鉴权。",
            "ar": "نقطة نهاية FastAPI آمنة مع فحص Mod 11-2 وتقليص الصور وتصدير Excel.",
        },
        "benchmarks": [
            {"val": "1280px Cap", "label": {"en": "Fast CPU OCR sizing", "zh": "自适应降采样提速推理", "ar": "تقليص ذكي لسرعة OCR"}},
            {"val": "Mod 11-2", "label": {"en": "ISO 7064 ID check digit", "zh": "18 位证件号严格验算", "ar": "فحص رقم الهوية رياضياً"}},
            {"val": "HMAC + CIDR", "label": {"en": "Constant-time API auth", "zh": "恒定时间鉴权与网段限制", "ar": "توثيق وحماية الشبكة"}},
        ],
        "challenge": {
            "en": "Uploading 12MP phone photos directly to CPU OCR workers causes timeouts, while duplicate webhook retries and single-digit OCR misreads silently corrupt filing databases.",
            "zh": "高分辨率原图直传易把 CPU OCR 服务拖到超时，重复提交会在数据库堆出脏数据，且 18 位证件号识别错一位如果直接入库，后续对账极难排查。",
            "ar": "الصور كبيرة الحجم تبطئ المعالجة، وإعادة الإرسال وأخطاء الأرقام تتلف قاعدة البيانات.",
        },
        "architecture": {
            "en": "FastAPI router verifies Bearer tokens via hmac.compare_digest and optional CIDR allowlists, EXIF-transposes and downscales images to 1280px, extracts structured fields + checks Mod 11-2 checksums, then upserts SQLite by composite key with per-item daily hit caps.",
            "zh": "FastAPI 层执行恒定时间 Bearer 与 CIDR IP 校验；图像管线自动转正并限制最长边为 1280px；解析后验证 18 位检验码，经 4 字段复合键写入 SQLite 并记录单日频次防止刷爆。",
            "ar": "توثيق عبر HMAC و CIDR، ضبط حجم الصور، التحقق الرياضي، ثم التحديث الذكي في SQLite.",
        },
        "result": {
            "en": "All API auth failures (401/403), duplicate upserts, daily rate limits, and Excel ledger generation verified automatically in FastAPI TestClient.",
            "zh": "鉴权拦截、重复幂等更新、日限流拦截与审计 Excel 导出均通过 TestClient 全自动化验证。",
            "ar": "التحقق الكامل من الحماية ومنع التكرار وتقارير Excel عبر اختبارات TestClient.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Authenticated Request & Image Prep", "zh": "1. 鉴权接入与图片预处理", "ar": "1. التوثيق وتجهيز الصورة"},
                "detail": {"en": "Validates Bearer token + CIDR IP, decodes base64/bytes with EXIF transpose, and downscales max dimension to 1280px.", "zh": "验证 Bearer 令牌与白名单 IP，对 base64/原图按 EXIF 摆正并自适应缩放至 1280px 以内。", "ar": "فحص التصريح وتصحيح اتجاه EXIF وتقليص الحجم إلى 1280px."},
                "sample": "POST /api/v1/intake/parse (Authorization: Bearer ***) | 2000x1000 -> 1280x640 PNG",
            },
            {
                "stage": {"en": "2. Field Parse, Checksum & Dedup Key", "zh": "2. 字段提取、校验码与去重键", "ar": "2. الاستخلاص والفحص ومنع التكرار"},
                "detail": {"en": "Parses reg_no/type/date/category, validates 18-char Mod 11-2 check digit, and computes deterministic 4-field key.", "zh": "正则提取文号、文种、日期与类别，检验 Mod 11-2 校验位，合成唯一复合去重键。", "ar": "فحص خانة التحقق وتوليد المفتاح الرباعي الفريد."},
                "sample": "dedup_key = 'TM-2026-88**|Acceptance Notice|2026-12-10|Class-09' | Mod11-2=True",
            },
            {
                "stage": {"en": "3. Idempotent SQLite & Audit Excel", "zh": "3. SQLite 幂等入库与台账导出", "ar": "3. الحفظ وتصدير Excel"},
                "detail": {"en": "First hit inserts CREATED; repeated hits update within daily_limit or return rate_limited, then export intake_ledger.xlsx.", "zh": "首次入库返回 created，同一天重复推送在限流内幂等更新，超限保护返回 rate_limited，并导出 Excel 台账。", "ar": "إدراج السجل أو تحديثه وفق الحد اليومي وتصدير intake_ledger.xlsx."},
                "sample": "3 submissions -> 2 unique DB rows (TM-2026-88** updated, 3rd rate_limited at limit=1)",
            },
        ],
        "params": [
            {"name": "max_dim", "default": "1280px", "desc": {"en": "Longest side cap preserving OCR accuracy while slashing latency", "zh": "保留识别率的同时大幅降低 CPU 推理耗时的尺寸上限", "ar": "الحد الأقصى للأبعاد لتسريع OCR"}},
            {"name": "daily_limit", "default": "5", "desc": {"en": "Maximum daily updates permitted per dedup_key", "zh": "单条文书每日允许重复更新的最高次数保护", "ar": "الحد اليومي للتحديث لكل سجل"}},
            {"name": "INTAKE_API_TOKEN", "default": "env var", "desc": {"en": "Compared via constant-time hmac.compare_digest", "zh": "服务端环境变量令牌，防止时序攻击", "ar": "مفتاح الحماية في البيئة"}},
            {"name": "INTAKE_IP_CIDRS", "default": "env var", "desc": {"en": "Optional comma-separated CIDR network allowlist", "zh": "可选的 CIDR 网段白名单限制", "ar": "قائمة شبكات CIDR المسموحة"}},
        ],
        "safeguards": [
            {"en": "Uses hmac.compare_digest() for token validation to eliminate timing side-channels.", "zh": "使用 hmac.compare_digest 对比令牌，规避时序泄露风险。", "ar": "استخدام مقارنة ثابتة الزمن لتوكن المصادقة."},
            {"en": "Closes SQLite connections cleanly via contextlib.closing() avoiding Windows file-lock errors.", "zh": "使用 contextlib.closing 确保 Windows 下数据库文件锁即时释放。", "ar": "إغلاق اتصالات SQLite بأمان لتفادي قفل الملفات."},
            {"en": "Pluggable OCREngine protocol allows dropping in RapidOCR, PaddleOCR, or Tesseract cleanly.", "zh": "抽象 OCREngine 协议，可无缝替换 RapidOCR / PaddleOCR / Tesseract 引擎。", "ar": "تصميم قابل للتبديل لدعم RapidOCR أو Tesseract بسهولة."},
        ],
        "schema": [
            {"field": "dedup_key", "fmt": "UNIQUE Text", "note": {"en": "reg_no|doc_type|issue_date|category", "zh": "四字段复合唯一索引", "ar": "فهرس فريد من 4 حقول"}},
            {"field": "id_checksum_valid", "fmt": "Bool / Int", "note": {"en": "ISO 7064 Mod 11-2 verification result", "zh": "证件号校验码真伪标识", "ar": "نتيجة فحص خانة التدقيق"}},
            {"field": "daily_hits / hit_date", "fmt": "Int / ISO", "note": {"en": "Per-item rate limiter counter resetting daily", "zh": "按自然日重置的单条频次计数器", "ar": "عداد الطلبات اليومي لكل سجل"}},
        ],
        "cli_cmd": "python ocr_intake.py --output-dir out\nuvicorn api_server:app --reload",
        "tests": [
            {"en": "Verifies ISO 7064 Mod 11-2 valid checksum acceptance and corrupted digit rejection.", "zh": "校验合法 18 位 Mod 11-2 编码通过与篡改末位拒绝。", "ar": "اختبار خوارزمية التدقيق Mod 11-2."},
            {"en": "Tests base64 EXIF image downscaling to 1280px longest edge.", "zh": "测试 base64 超大图自适应缩放至 1280px。", "ar": "اختبار تصغير الصور مع الحفاظ على EXIF."},
            {"en": "Uses FastAPI TestClient to assert 401 unauthorized rejection, 200 created, daily rate_limited guard, and .xlsx creation.", "zh": "FastAPI TestClient 实测 401 鉴权拦截、200 建档、日限流触发与 Excel 产出。", "ar": "اختبارات TestClient للحماية والحد اليومي و Excel."},
        ],
        "similar_use_cases": [
            {"en": "Trademark, patent, or legal notice docketing ingestion webhook + deduplication backend", "zh": "知产官文、法务回执与工商档案自动入库查重后端服务", "ar": "نظام أرشفة الإشعارات الرسمية ومنع تكرارها"},
            {"en": "KYC / onboarding ID card + business license verification API with masked audit logs", "zh": "KYC 营业执照与证件识别校验合规 API", "ar": "واجهة برمجة للتحقق من الوثائق والهوية"},
            {"en": "Internal ERP expense receipt intake server throttling duplicate mobile uploads", "zh": "企业报销单据手机拍照接口服务（防重复报销拦截）", "ar": "خادم استقبال فواتير المصروفات ومنع تكرارها"},
        ],
        "code": '''@router.post("/parse")
def parse_and_ingest(body: IntakePayload, request: Request, authorization: str | None = Header(default=None)):
    _verify_bearer_and_ip(authorization, request.client.host if request.client else None)
    parsed = parse_document_fields(body.raw_text)
    result = upsert_intake_record(DEFAULT_DB, parsed)
    return {
        "code": "0000",
        "dedup_key": make_dedup_key(parsed),
        "ingest_status": result["status"],
        "record": parsed,
    }''',
        "form_config": {
            "outputs": ["FastAPI Microservice + SQLite", "FastAPI + RapidOCR/ONNX Adapter", "Full Intake API + Excel Audit Exporter"],
            "volume_label": {"en": "Daily Volume & Hosting Target", "zh": "日均文档量与部署环境", "ar": "حجم الطلبات اليومي وبيئة التشغيل"},
            "volume_default": "500–5,000 docs/day on Linux VPS / Docker",
            "specs_label": {"en": "Reference Materials (Document Templates & JSON Schema)", "zh": "请附参考资料（样本文书结构、JSON 字段要求与鉴权规范）", "ar": "المواد المرجعية (نماذج المستندات وهيكلة JSON)"},
            "specs_default": "Attach 1–2 redacted document templates + target database fields and IP/Bearer security requirements.",
        },
    },
    {
        "slug": "latex-katex-stem-renderer",
        "repo_url": "https://github.com/mrhusiling/latex-katex-stem-renderer",
        "category": "vision_stem",
        "form_mode": "quote_scope",
        "interactive_lab": "katex",
        "badge": {"en": "Interactive STEM Lab", "zh": "可交互公式实验室", "ar": "مختبر KaTeX التفاعلي"},
        "stack": ["Python 3.12", "KaTeX", "mhchem", "Unicode AST", "openpyxl"],
        "title": {
            "en": "AST Token-Isolated LaTeX, KaTeX & mhchem Normalizer",
            "zh": "LaTeX / KaTeX / mhchem 令牌隔离归一化与 Unicode 转写引擎",
            "ar": "محرك تطبيع صيغ LaTeX و KaTeX و mhchem مع عزل الرموز",
        },
        "excerpt": {
            "en": "Fixes U+1D400–U+1D7FF math tofu glyphs, protects $a < b$ inequalities during HTML escaping via 4-phase token isolation, and exports clean Unicode formulas to Excel.",
            "zh": "修复数学字体方块乱码，通过四阶段 AST Token 隔离保护不等式与化学式不被 HTML 转义破坏，同时产出网页 KaTeX 代码与 Excel 可读 Unicode 文本。",
            "ar": "إصلاح الرموز الرياضية المشوهة وحماية المتباينات أثناء تنسيق HTML وتصدير Unicode لـ Excel.",
        },
        "benchmarks": [
            {"val": "U+1D400–7FF", "label": {"en": "Full math tofu repair", "zh": "全区间数学字体豆腐块修复", "ar": "إصلاح جميع نطاقات Unicode"}},
            {"val": "4 Phases", "label": {"en": "Token-isolated pipeline", "zh": "四阶段公式隔离防转义", "ar": "عزل الرموز على 4 مراحل"}},
            {"val": "Web + Excel", "label": {"en": "KaTeX HTML + Unicode", "zh": "KaTeX 网页与表格双输出", "ar": "مخرجات ويب و Excel معاً"}},
        ],
        "challenge": {
            "en": "OCR tools and LLMs frequently output Unicode math italics (like 𝒙 U+1D465 that render as empty square tofu boxes on Android/PDF fonts) mixed with raw $a < b$ inequalities and bare \\ce{H2O} chemistry formulas. Escaping Markdown HTML directly corrupts < and > inside formulas and crashes KaTeX.",
            "zh": "OCR 与大模型常混杂输出 Unicode 数学斜体字符（如 𝒙 在手机端显示成空白豆腐块）以及未包裹的化学式 \\ce{H2O} 与不等式 $a < b$；如果直接跑 html.escape 防止注入，就会把 $a < b$ 变成 &lt; 导致前端 KaTeX 报错。",
            "ar": "تنتج أدوات OCR والذكاء الاصطناعي رموزاً رياضية تظهر كمربعات فارغة مع متباينات يتلفها ترميز HTML المباشر.",
        },
        "architecture": {
            "en": "1) Normalize U+1D400–U+1D7FF bold/italic/sans/mono blocks to clean ASCII. 2) Stash $$...$$, $...$, \\ce{...}, and /IPA/ phonetics into @@KATEX_TOKEN_idx@@ placeholders. 3) Upgrade △/∠/⊥/∥/° geometry glyphs and escape Markdown tables safely outside tokens. 4) Detokenize untouched math OR convert to plain Excel Unicode.",
            "zh": "1）将全区间数学字母数字还原为标准 ASCII；2）按显示公式、行内公式、化学式、IPA 音标顺序抽取并替换为安全占位符；3）对外部文本升级几何符号并做 HTML 转义与 Markdown 表格渲染；4）无损还原公式或转写为 Excel 纯文本。",
            "ar": "توحيد الرموز ثم استبدال المعادلات برموز مؤقتة قبل تنسيق Markdown ثم إعادتها سليمة.",
        },
        "result": {
            "en": "Zero KaTeX parse errors across complex mixed STEM exams, readable spreadsheet exports for non-technical reviewers, plus an interactive normalizer below.",
            "zh": "复杂理科题库与技术报告零渲染故障，同时支持导给运营人员的纯文本表格不带杂乱反斜杠。",
            "ar": "صفر أخطاء عرض عبر KaTeX مع تصدير نظيف للجداول ومختبر تفاعلي مباشر.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "Stage 1: Messy OCR / LLM Raw Text", "zh": "阶段 1：OCR / 大模型原始乱码文本", "ar": "المرحلة 1: النص الخام المشوه"},
                "detail": {"en": "Contains U+1D465 mathematical italic tofu symbols, bare \\ce{} chemistry, un-isolated inequality $, and stray ° geometry symbols.", "zh": "含数学字母斜体豆腐块 𝒙、裸露化学式 \\ce{}、含 < 的不等式以及普通度数几何文本。", "ar": "يحتوي على رموز مفقودة وصيغ كيميائية غير مغلفة وإشارات <."},
                "sample": "Find roots of 𝒙^2 - 5𝒙 + 6 = 0 when $a < b$ & \\ce{2H2 + O2 -> 2H2O} at 25° (△ABC)",
            },
            {
                "stage": {"en": "Stage 2: Normalized + Token-Isolated AST", "zh": "阶段 2：大模型清洗 + Token 隔离中间态", "ar": "المرحلة 2: التطبيع وعزل الرموز"},
                "detail": {"en": "Repairs 𝒙 -> x, wraps \\ce{} inside $...$, upgrades △ABC -> $\\triangle ABC$, and protects every formula before HTML escaping &.", "zh": "修复 𝒙→x，自动给化学式和几何符号补齐 $ 边界，并将全部公式暂存为占位符，只把外部 & 转义为 &amp;。", "ar": "إصلاح الحروف وحفظ المعادلات داخل رموز مؤقتة آمنة."},
                "sample": "... @@KATEX_TOKEN_0@@ &amp; @@KATEX_TOKEN_1@@ at $25^\\circ$ ($\\triangle ABC$)",
            },
            {
                "stage": {"en": "Stage 3: Dual Final Output (Web KaTeX + Excel)", "zh": "阶段 3：双端最终成品（KaTeX 网页 + Unicode 表格）", "ar": "المرحلة 3: مخرجات KaTeX و Excel"},
                "detail": {"en": "Browser receives intact KaTeX math ($a < b$ uncorrupted); Excel workbook receives readable Unicode without LaTeX commands.", "zh": "前端网页收到原汁原味无损坏的 KaTeX 块；Excel 交付件自动变成运营人员直接能看懂的下标箭头 Unicode。", "ar": "عرض معادلات KaTeX سليمة للويب وتحويلها لرموز Unicode مقروءة في Excel."},
                "sample": "Web: $a < b$, $\\ce{2H2 + O2 -> 2H2O}$ | Excel: x² - 5x + 6 = 0 | 2H₂ + O₂ → 2H₂O | △ABC",
            },
        ],
        "params": [
            {"name": "_MATH_RANGES", "default": "U+1D400..1D7FF", "desc": {"en": "Covers Bold, Italic, Sans-serif, Monospace & digits", "zh": "映射粗体/斜体/无衬线/等宽数学字母与数字全表", "ar": "نطاقات الحروف والأرقام الرياضية"}},
            {"name": "ipa_pattern", "default": "Strict IPA guard", "desc": {"en": "Isolates /ˈeksəsaɪz/ without catching normal slashes like km/h", "zh": "精确识别含音标字符的 /.../，不误伤普通单位斜杠", "ar": "تمييز الرموز الصوتية بدقة"}},
            {"name": "_SUP / _SUB", "default": "maketrans tables", "desc": {"en": "Converts ^2 and H2O into native Unicode superscript/subscript", "zh": "把指数与化学脚标转换为真 Unicode 上下标", "ar": "تحويل الأسس والرموز الكيميائية"}},
        ],
        "safeguards": [
            {"en": "Uses lambda replacements in every re.sub() call so LaTeX backslashes like \\triangle never trigger Python template escape errors.", "zh": "所有 re.sub 统一使用 lambda 替换函数，杜绝反斜杠触发 re.PatternError。", "ar": "استخدام دوال lambda في re.sub لتفادي أخطاء الهروب."},
            {"en": "Skips Markdown separator rows (| :--- | :--- |) cleanly when rendering HTML tables.", "zh": "渲染 Markdown 表格时精准识别并跳过对齐分隔线行。", "ar": "تخطي أسطر محاذاة الجداول في Markdown."},
            {"en": "Protects special math constant exceptions (Planck ℎ, ℝ, ℂ, ℕ, ℤ, ℚ) from naive ASCII range shifts.", "zh": "内置 ℎ、ℝ、ℂ、ℤ 等特殊数学常数例外字典。", "ar": "جدول استثناءات للثوابت والمجموعات الرياضية."},
        ],
        "schema": [
            {"field": "katex_html_snippet", "fmt": "Safe HTML + TeX", "note": {"en": "Token-restored HTML ready for auto-render + mhchem", "zh": "可直接送入 KaTeX + mhchem 渲染的安全 HTML", "ar": "HTML جاهز لمحرك KaTeX"}},
            {"field": "unicode_export", "fmt": "Plain UTF-8", "note": {"en": "Human-readable Unicode for Excel/CSV/SMS", "zh": "适合导出表格与短信推送的可读纯文本公式", "ar": "نص Unicode نظيف لـ Excel"}},
            {"field": "normalized_stem.xlsx", "fmt": "OpenPyXL", "note": {"en": "Side-by-side raw, Unicode & HTML audit workbook", "zh": "包含原文/纯文本/渲染片段的对照审计工作簿", "ar": "ملف مقارنة وتدقيق Excel"}},
        ],
        "cli_cmd": "python stem_normalizer.py --output-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Asserts U+1D465 𝒙² + 𝒚² = 𝒓² and bold blocks convert cleanly to x² + y² = r².", "zh": "验证数学斜体/粗体字符无损修复为普通可渲染字符。", "ar": "اختبار تحويل رموز الرياضيات المفقودة."},
            {"en": "Asserts $x < y$ stays unescaped inside math tokens while & outside escapes to &amp;.", "zh": "断言数学内 < 不被转义，公式外 & 正常转成 &amp;。", "ar": "اختبار بقاء علامات < سليمة داخل الصيغ."},
            {"en": "Verifies \\frac{-b}{2a} and \\ce{2H2 + O2 -> 2H2O} translate to (-b)/(2a) and 2H₂ + O₂ → 2H₂O.", "zh": "测试分式与化学方程式正确转为表格可读 Unicode。", "ar": "اختبار تحويل الكسور والمعادلات الكيميائية."},
        ],
        "similar_use_cases": [
            {"en": "EdTech / LMS quiz banks sanitizing GPT-4 / Gemini OCR math & chemistry outputs for mobile WebViews", "zh": "在线教育题库批量清洗大模型生成的数理化 LaTeX 与网页渲染故障", "ar": "منصات التعليم لمعالجة مخرجات الذكاء الاصطناعي"},
            {"en": "Scientific publishing & engineering spec pipelines exporting clean Word/Excel tables from LaTeX", "zh": "科研出版与工程说明书把复杂公式转写至 Excel/CSV 审核表", "ar": "تحويل المعادلات العلمية لتقارير Excel"},
            {"en": "Multilingual STEM datasets requiring safe Markdown + IPA + formula mixed HTML rendering", "zh": "含音标、几何符号与化学方程式的混合文本排版引擎", "ar": "محرك عرض للنصوص العلمية متعددة الرموز"},
        ],
        "code": r'''# Phase 1: Isolate math, mhchem & IPA tokens BEFORE escaping HTML outside text
s = re.sub(r"(\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\])", lambda m: save_token(m.group(0)), s)
s = re.sub(r"(\$[^$\n]+?\$|\\\([\s\S]*?\\\))", lambda m: save_token(m.group(0)), s)
s = re.sub(r"(\\ce\{((?:[^{}]|\{[^{}]*\})*)\})", lambda m: save_token(f"${m.group(0)}$"), s)
# Phase 2 & 3: Upgrade △/∠/⊥ outside math, escape HTML prose & tables cleanly
# Phase 4: Restore tokens untouched -> $a < b$ arrives intact for KaTeX''',
        "form_config": {
            "outputs": ["Python Normalizer Package + Tests", "WebView / KaTeX HTML Pipeline", "Batch LaTeX-to-Unicode Excel Converter"],
            "volume_label": {"en": "Content Volume & Target UI", "zh": "公式数据量与渲染终端", "ar": "حجم المحتوى والمنصة"},
            "volume_default": "10,000+ STEM records rendered in WebView / React / Print PDF",
            "specs_label": {"en": "Reference Materials (Attach Broken Raw Samples)", "zh": "必备参考素材（请附 5–10 条出现乱码/渲染报错的原文）", "ar": "المرفقات (5-10 نصوص خام بها أخطاء عرض)"},
            "specs_default": "Attach raw OCR/LLM strings showing your exact math, chemistry, or Markdown rendering glitches.",
        },
    },
    {
        "slug": "viewfinder-crop-llm-extractor",
        "repo_url": "https://github.com/mrhusiling/viewfinder-crop-llm-extractor",
        "category": "vision_stem",
        "form_mode": "quote_scope",
        "badge": {"en": "Camera & LLM", "zh": "取景裁剪 + AI", "ar": "رؤية LLM"},
        "stack": ["Python 3.12", "Pillow", "httpx", "Vision LLM", "openpyxl"],
        "title": {
            "en": "FILL_CENTER Camera Viewfinder Inverse Crop & Vision LLM Extractor",
            "zh": "取景框逆矩阵精准裁剪与 Vision LLM 结构化提取器",
            "ar": "خوارزمية قص عدسة الكاميرا بالمصفوفة العكسية واستخراج Vision LLM",
        },
        "excerpt": {
            "en": "Inverse-projects 9:16 mobile viewfinder boxes onto rotated 4:3 camera sensors with 7% (min 28px) margin, compresses via EXIF-safe LANCZOS, and enforces strict JSON to Excel.",
            "zh": "精确把 9:16 手机预览框选区反算回 4:3 传感器物理像素（含 7%/28px 防切边边距），EXIF 摆正压缩后经开放视觉大模型抽成严格 JSON 写入 Excel。",
            "ar": "إسقاط عكسي دقيق لإطار الكاميرا مع هامش أمان 7% وتقليص EXIF ثم استخراج JSON إلى Excel.",
        },
        "benchmarks": [
            {"val": "FILL_CENTER", "label": {"en": "Exact inverse matrix math", "zh": "严格按预览缩放居中反算", "ar": "حساب عكسي دقيق"}},
            {"val": "7% / 28px", "label": {"en": "Elastic edge-safety margin", "zh": "防边界裁字弹性安全边距", "ar": "هامش أمان لمنع القطع"}},
            {"val": "<= 1600px", "label": {"en": "EXIF LANCZOS payload cap", "zh": "EXIF 摆正压缩降延迟", "ar": "ضغط ذكي مع تدوير EXIF"}},
        ],
        "challenge": {
            "en": "When a 4:3 sensor (2400x1800) fills a 9:16 phone preview (1080x1920), left and right edges are cropped off-screen. Applying normalized UI box ratios directly to the raw image clips invoice totals and creates misaligned OCR crops.",
            "zh": "手机相机传感器（4:3）铺满竖屏取景器（9:16）时会发生居中裁边，如果直接拿 UI 框选比例去裁原始图片，不仅坐标全错位，贴边数字还会被一刀切掉。",
            "ar": "اختلاف نسبة شاشة الهاتف عن الحساس يقص الحواف عند تطبيق نسب الواجهة مباشرة على الصورة الأصلية.",
        },
        "architecture": {
            "en": "Recomputes exact PreviewView FILL_CENTER scale = max(pw/rw, ph/rh) and center offsets, inversely maps UI coordinates onto rotated upright sensor pixels, pads 7% (min 28px), downscales to 1600px JPEG, and strips markdown fences from Vision LLM JSON responses.",
            "zh": "先按 EXIF 旋转交换宽高，计算 FILL_CENTER 等比缩放与居中偏移量将 UI 选区逆向投射回真实像素；四周自动外扩 7%（不低于 28px）后高质量缩放至 1600px 送入通用 Vision LLM 并清洗入表。",
            "ar": "حساب معامل التحجيم والإزاحة عكسياً، إضافة الهامش، تقليص الصورة، ثم تنظيف مخرجات JSON وتصدير Excel.",
        },
        "result": {
            "en": "Eliminates clipped boundary characters on mobile scans and delivers structured line items directly into styled Excel spreadsheets.",
            "zh": "彻底消除手机框选偏位与贴边切字问题，精准抽取出明细行并生成货币格式 Excel。",
            "ar": "قص دقيق بدون اقتطاع الحروف مع استخراج منظم للفواتير إلى Excel.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Mobile Viewfinder Selection", "zh": "1. 移动端 9:16 框选输入", "ar": "1. تحديد إطار الهاتف"},
                "detail": {"en": "User drags box (0.15, 0.14, 0.85, 0.84) inside 1080x1920 preview over rotated 2400x1800 photo.", "zh": "用户在 1080x1920 竖屏框选目标区域，原图传感器实际尺寸为 2400x1800（含 EXIF 方向）。", "ar": "تحديد المستخدم لإطار المعاينة فوق صورة الحساس."},
                "sample": "Sensor 1600x1200 inside 1080x1920 -> scale=1.60, offset_x=740px",
            },
            {
                "stage": {"en": "2. Inverse Matrix Crop + Optimize", "zh": "2. 逆矩阵扩边裁切与压缩", "ar": "2. القص العكسي وضبط الحجم"},
                "detail": {"en": "Maps UI pixels back to [462..1138, 300..900] with +7% elastic margin and optimizes to <=1600px JPEG.", "zh": "精准反算真实裁切矩形并四周外扩 7% 边距，压成体积友好的 JPEG Payload。", "ar": "تحويل الإحداثيات مع هامش 7% وضغط JPEG حتى 1600px."},
                "sample": "viewfinder_cropped.jpg (EXIF upright, <=1600px) -> Vision LLM base64 payload",
            },
            {
                "stage": {"en": "3. Fence-Stripped JSON → Excel", "zh": "3. 清洗 JSON 围栏并写入 Excel", "ar": "3. تنظيف JSON وتصدير Excel"},
                "detail": {"en": "Strips ```json fences returned by models and writes typed currency summary + item counts to extracted_records.xlsx.", "zh": "自动剥离模型附带的 ```json 代码块围栏与多余解释文字，输出格式化账单表。", "ar": "إزالة علامات Markdown وحفظ الإجماليات في extracted_records.xlsx."},
                "sample": "#ORD-70** | Ac** Su**** Co. | 2026-12-11 | $725.00 | 2 line items",
            },
        ],
        "params": [
            {"name": "margin_ratio", "default": "0.07", "desc": {"en": "7% elastic padding around cropped target box", "zh": "取景裁剪框四周外扩 7% 防截断安全余量", "ar": "هامش أمان بنسبة 7%"}},
            {"name": "min_margin_px", "default": "28", "desc": {"en": "Minimum pixel padding for tight small selections", "zh": "极小选区时的保底像素边距（不低于 28px）", "ar": "الحد الأدنى للهامش بالبكسل"}},
            {"name": "max_dim", "default": "1600", "desc": {"en": "Longest dimension before JPEG Vision upload", "zh": "发送视觉模型前的最长边尺寸限制", "ar": "أقصى أبعاد قبل الإرسال"}},
            {"name": "LLM_API_KEY / BASE_URL", "default": "env var", "desc": {"en": "Any OpenAI-compatible Vision endpoint (offline mock supported)", "zh": "支持任意 OpenAI 兼容视觉接口环境变量（含离线测试）", "ar": "متغيرات البيئة لمزود الرؤية"}},
        ],
        "safeguards": [
            {"en": "Explicitly swaps sensor_width/height when rotation_degrees is 90 or 270 before computing scale factors.", "zh": "90°/270° 旋转时严格交换传感器宽高后再计算 FILL_CENTER 比例。", "ar": "تبديل الطول والعرض تلقائياً عند التدوير 90/270 درجة."},
            {"en": "Applies ImageOps.exif_transpose() so sideways phone JPEGs never arrive upside-down at Vision models.", "zh": "强制执行 EXIF 自动摆正，避免侧拍照片识别率暴跌。", "ar": "ضبط اتجاه EXIF قبل إرسال الصورة للنموذج."},
            {"en": "Rejects malformed non-JSON responses clearly with ValueError instead of crashing down-stream Excel writers.", "zh": "遇到非规范模型返回明确抛出结构化异常，不污染下游工作簿。", "ar": "التعامل الآمن مع استجابات النموذج غير الصالحة."},
        ],
        "schema": [
            {"field": "doc_ref / counterparty", "fmt": "Text", "note": {"en": "Extracted reference ID & vendor name", "zh": "提取的单据编号与往来实体", "ar": "الرقم المرجعي واسم الجهة"}},
            {"field": "currency_total", "fmt": "$#,##0.00", "note": {"en": "Typed numeric total rounded to 2 decimals", "zh": "强类型浮点金额（非纯文本）", "ar": "المبلغ المالي بصيغة رقمية"}},
            {"field": "line_items", "fmt": "JSON Array", "note": {"en": "Structured {sku, qty, unit_price} detail array", "zh": "包含 SKU、数量与单价的明细数组", "ar": "مصفوفة بنود الفاتورة"}},
        ],
        "cli_cmd": "python vision_extractor.py --output-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Mathematically verifies 4:3 sensor inside 9:16 portrait preview inverse projection within ±2px.", "zh": "数学断言验证 4:3 传感器在 9:16 竖屏取景中的逆投影坐标精确到 ±2px。", "ar": "التحقق الرياضي من دقة الإسقاط العكسي."},
            {"en": "Asserts optimize_image_for_ai() downscales 2400x1800 to exact max_dim=1200.", "zh": "测试 2400x1800 原图正确压缩至 1200px。", "ar": "اختبار تقليص أبعاد الصورة."},
            {"en": "Tests markdown-fenced Vision JSON parsing + .xlsx and .csv deliverable export.", "zh": "测试剥离 ```json 围栏与产出 Excel/CSV 文件。", "ar": "اختبار تنظيف مخرجات JSON وتصدير Excel."},
        ],
        "similar_use_cases": [
            {"en": "Mobile field expense & warehouse packing-slip scanner apps feeding accounting ERPs", "zh": "外勤发票、仓库装箱单手机框选拍照直入财务 ERP", "ar": "مسح فواتير المصروفات وقوائم الشحن ميدانياً"},
            {"en": "Logistics waybill / meter / nameplate photo-crop-and-OCR mobile backends", "zh": "电表读数、物流面单、设备铭牌移动端取景识别后端", "ar": "قراءة العدادات وبوالص الشحن بالكاميرا"},
            {"en": "EdTech / exam crop-and-solve apps needing crisp isolated region capture before LLM inference", "zh": "拍照搜题/批改类 App 高精度框选裁剪与模型预处理网关", "ar": "تطبيقات التصوير الميداني وتحليل المقاطع المحددة"},
        ],
        "code": '''scale = max(preview_width / float(rot_w), preview_height / float(rot_h))
offset_x = (rot_w * scale - preview_width) / 2.0
offset_y = (rot_h * scale - preview_height) / 2.0
raw_left = (norm_l * preview_width + offset_x) / scale
raw_right = (norm_r * preview_width + offset_x) / scale
margin_x = max(float(min_margin_px), (raw_right - raw_left) * margin_ratio)
left, right = max(0, int(round(raw_left - margin_x))), min(rot_w, int(round(raw_right + margin_x)))''',
        "form_config": {
            "outputs": ["Python Crop + Vision API Backend", "Kotlin/Web Geometry Port + FastAPI Extractor", "End-to-End JSON + Excel Output Pipeline"],
            "volume_label": {"en": "Client Platform & Expected Schema", "zh": "前端相机平台与抽取字段", "ar": "منصة الكاميرا والمخرجات المطلوبة"},
            "volume_default": "Android CameraX / Web canvas viewfinder + OpenAI-compatible Vision LLM",
            "specs_label": {"en": "Reference Materials (Attach Sample Captures & Target JSON)", "zh": "请附参考素材（2–3 张真实拍照样本与目标 JSON 结构）", "ar": "المواد المرجعية (صور تجريبية وهيكلة JSON)"},
            "specs_default": "Attach 2–3 representative camera captures + target JSON fields and latency expectations.",
        },
    },
    {
        "slug": "document-diagram-whitener-lab",
        "repo_url": "https://github.com/mrhusiling/document-diagram-whitener-lab",
        "category": "vision_stem",
        "form_mode": "quote_scope",
        "interactive_lab": "whitener",
        "badge": {"en": "Interactive OpenCV Lab", "zh": "可交互 OpenCV 漂白", "ar": "مختبر OpenCV التفاعلي"},
        "stack": ["Python 3.12", "OpenCV", "NumPy", "Pillow", "openpyxl"],
        "title": {
            "en": "OpenCV Illumination-Division Diagram Whitener & box_2d Cropper",
            "zh": "OpenCV 文档与工程配图光照漂白及 box_2d 裁剪实验室",
            "ar": "مختبر تبييض إضاءة المخططات والوثائق عبر OpenCV",
        },
        "excerpt": {
            "en": "Neutralizes diagonal shadows via MORPH_CLOSE illumination division, preserves fine strokes with MORPH_BLACKHAT, stretches paper background to pure #FFFFFF, and parses Vision box_2d safely.",
            "zh": "通过形态学闭运算光照除法抹除手机斜射阴影与纸底发灰，结合黑帽算子保留细小标注线条，还原 95%+ 纯白 #FFFFFF 打印图并安全裁剪 box_2d 区域。",
            "ar": "إزالة الظلال عبر قسمة الإضاءة المورفولوجية للوصول إلى خلفية #FFFFFF نقية مع مختبر تفاعلي.",
        },
        "benchmarks": [
            {"val": "194 → 255", "label": {"en": "Paper background luma", "zh": "纸底亮度拉伸至纯白", "ar": "تبييض سطوع الخلفية"}},
            {"val": "96.8%", "label": {"en": "Pure #FFFFFF coverage", "zh": "成片纯白背景占比", "ar": "نسبة البياض النقي"}},
            {"val": "box_2d Safe", "label": {"en": "0–1000 Vision grounding crop", "zh": "视觉大模型坐标防越界裁剪", "ar": "قص إحداثيات آمن"}},
        ],
        "challenge": {
            "en": "Simple global thresholding ruins photos taken under uneven desk lamps: either shaded corners turn black or thin ink lines vanish on bright areas.",
            "zh": "普通全局二值化面对桌面台灯斜射阴影必然翻车——暗处阴影变成大片黑块，亮处细线条却被漂没掉；同时打印还会疯狂费墨。",
            "ar": "العتبة الثابتة تفشل مع الإضاءة غير المتساوية: إما أن تسود الزوايا أو تختفي الخطوط الدقيقة.",
        },
        "architecture": {
            "en": "Applies 3x3 medianBlur fiber denoise, estimates smooth local illumination with 31x31 elliptical MORPH_CLOSE + 45x45 GaussianBlur, divides foreground by background, extracts fine stroke mask with 15x15 MORPH_BLACKHAT, and stretches the 80th-percentile paper floor to pure #FFFFFF.",
            "zh": "3x3 中值滤除纸纹噪点 → 31x31 椭圆闭运算 + 45x45 高斯估计局部光场 → 前景除以背景拉平阴影 → 15x15 黑帽保护细线笔画 → 80 分位白场自适应拉伸输出纯白 PNG。",
            "ar": "إزالة تشويش الورق، تقدير خريطة الإضاءة وقسمتها، تعزيز الخطوط بـ BLACKHAT، ثم سحب الخلفية للأبيض النقي.",
        },
        "result": {
            "en": "Consistently produces toner-saving pure-white print deliverables with deep legible ink lines, audited via whitening_audit.xlsx and testable live below.",
            "zh": "批量产出省墨清晰、白底黑字的出版级配图，每张处理前后亮度自动记入审计 Excel；下方可上传图片实时拖动滑块体验。",
            "ar": "نتائج جاهزة للطباعة بنقاء كامل مع تقرير تدقيق ومختبر تفاعلي مباشر أدناه.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Shadowed Photo + Grounding JSON", "zh": "1. 阴影原图与视觉定位输出", "ar": "1. صورة مظللة وإحداثيات"},
                "detail": {"en": "720x480 diagram carries a diagonal gradient (194.2 background luma) and fenced Vision grounding box_2d.", "zh": "原图受灯光倾斜影响，80 分位底色亮度仅 194.2，附带大模型 markdown 围栏框坐标。", "ar": "خلفية رمادية بدرجة سطوع 194.2 وإحداثيات box_2d غير منقحة."},
                "sample": "Before 80th-pct Luma = 194.2 | Raw: ```json {\"box_2d\": [-12, 92, 895, 1020]} ```",
            },
            {
                "stage": {"en": "2. Illumination Division + Blackhat", "zh": "2. 光照除法与黑帽笔画保护", "ar": "2. قسمة الإضاءة وتعزيز الخطوط"},
                "detail": {"en": "Background illumination map divides out shadows evenly while 15x15 blackhat clamps ink pixels <= 150.", "zh": "光照除法彻底消除阴影梯度，同时 15x15 黑帽算子将细文字/几何线像素锁定在深色区不失真。", "ar": "إزالة التدرج الظلي مع حماية الحبر الداكن."},
                "sample": "divided = (gray / bg_illum) * 255 | box_2d clamped -> [0, 92, 895, 1000]",
            },
            {
                "stage": {"en": "3. Pure #FFFFFF PNG + Audit Excel", "zh": "3. 纯白打印 PNG 与质检 Excel", "ar": "3. صورة #FFFFFF وتقرير Excel"},
                "detail": {"en": "Outputs print-ready grayscale-preserved PNG (96.8% #FFFFFF) and logs before/after metrics to whitening_audit.xlsx.", "zh": "导出保留抗锯齿灰度的纯白打印图（96.8% 像素 ≥250）并生成前后指标对比工作簿。", "ar": "إنتاج صورة صافية بنسبة 96.8% بياض مع سجل whitening_audit.xlsx."},
                "sample": "After 80th-pct Luma = 255.0 (96.8% #FFFFFF) | Status = Print-Ready",
            },
        ],
        "params": [
            {"name": "white_point", "default": "220", "desc": {"en": "Adaptive upper white-floor cutoff coupled with 80th-percentile sampling", "zh": "结合 80 分位采样动态下探的纯白门限阈值", "ar": "نقطة البياض التكيفية"}},
            {"name": "contrast", "default": "1.3", "desc": {"en": "Power gamma curve strengthening faded pencil/printer ink", "zh": "加深淡墨迹与铅笔线条的伽马对比曲线", "ar": "منحنى التباين للخطوط الباهتة"}},
            {"name": "stroke_deepen", "default": "1.2", "desc": {"en": "MORPH_BLACKHAT weight preserving sub-pixel diagram ticks", "zh": "黑帽算子细笔画增强权重", "ar": "وزن تعزيز الخطوط الدقيقة"}},
            {"name": "preserve_gray", "default": "True", "desc": {"en": "Anti-aliased smooth print gray vs hard binary threshold", "zh": "开启保留抗锯齿灰度平滑度，关闭则输出纯黑白二值", "ar": "الحفاظ على تنعيم الحواف الرمادية"}},
        ],
        "safeguards": [
            {"en": "Adaptive white_point clamps to (80th_percentile - 5) on darker sheets so shadowed paper never turns grey.", "zh": "自适应白场会根据纸底实际 80 分位亮度动态调整，防止偏暗照片洗不白。", "ar": "ضبط نقطة البياض تلقائياً حسب سطوع الورقة الفعلي."},
            {"en": "parse_bounding_box_safe() validates [0..1000] bounds and rejects inverted boxes (ymax <= ymin) cleanly.", "zh": "box_2d 解析器自动钳位越界坐标并拦截退化倒置框。", "ar": "تقييد إحداثيات box_2d ورفض الصناديق المعكوسة."},
            {"en": "Applies ImageOps.exif_transpose() prior to NumPy conversion so rotated phone scans process upright.", "zh": "转 NumPy 前先做 EXIF 摆正，保证手机竖拍横向不出错。", "ar": "تطبيق exif_transpose قبل المعالجة."},
        ],
        "schema": [
            {"field": "*_whitened.png", "fmt": "Lossless PNG", "note": {"en": "Pure #FFFFFF print-ready diagram output", "zh": "背景纯白可用于直接印刷排版的 PNG", "ar": "صورة PNG جاهزة للطباعة"}},
            {"field": "before / after_bg_luma", "fmt": "Float (0.0)", "note": {"en": "Quantified 80th-percentile background brightness shift", "zh": "处理前后纸底亮度量化对比", "ar": "مقياس السطوع قبل وبعد"}},
            {"field": "pure_white_pct", "fmt": "0.0%", "note": {"en": "Percentage of canvas achieving >=250 white floor", "zh": "达到纯白背景标准的画布百分比", "ar": "نسبة المساحة البيضاء النقية"}},
        ],
        "cli_cmd": "python diagram_whitener.py --output-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Generates synthetic diagonal-shadowed diagram and asserts after_bg_luma >= 250 while strokes stay < 100.", "zh": "用合成斜射阴影图验证背景亮度被拉至 >=250 且线条依然深黑 <100。", "ar": "التحقق من تبييض الخلفية مع بقاء الخطوط داكنة."},
            {"en": "Tests parse_bounding_box_safe() on markdown fences, out-of-range [-12..1045] clamping, and inverted boxes.", "zh": "测试安全框解析器对围栏格式、负数/超界钳位与非法框过滤。", "ar": "اختبار محلل إحداثيات box_2d."},
            {"en": "Verifies normalized crop_normalized_box() dimensions & elastic padding.", "zh": "验证归一化安全裁切输出尺寸准确。", "ar": "اختبار دقة القص النسبي."},
        ],
        "similar_use_cases": [
            {"en": "Exam worksheet & textbook diagram cleaning pipelines for EdTech print-on-demand platforms", "zh": "教育科技试卷、教辅插图批量去阴影漂白印刷流水线", "ar": "تنظيف رسومات أوراق العمل والكتب التعليمية"},
            {"en": "Contract, receipt & handwritten-form background whitening prior to archival PDF/A conversion", "zh": "合同、回执与档案扫描件归档前纯白清晰化预处理", "ar": "تبييض العقود والإيصالات قبل الأرشفة"},
            {"en": "Blueprint / CAD schematic mobile photo enhancement for field engineering apps", "zh": "现场施工图纸手机翻拍增强与标注清晰化接口", "ar": "تحسين صور المخططات الهندسية الميدانية"},
        ],
        "code": '''# Illumination division + Blackhat stroke deepening + 80th percentile white stretch
bg = cv2.morphologyEx(clean_gray, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
bg = cv2.GaussianBlur(bg, (45, 45), 0)
divided = np.clip((gray.astype(np.float32) / np.maximum(bg.astype(np.float32), 1.0)) * 255.0, 0, 255)
blackhat = cv2.morphologyEx(clean_gray, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))).astype(np.float32)
detail = cv2.bilateralFilter(np.clip(divided - blackhat * (stroke_deepen * 0.45), 0, 255).astype(np.uint8), 5, 25, 25)''',
        "form_config": {
            "outputs": ["Batch OpenCV Python CLI + Audit Excel", "FastAPI Image Cleaning Endpoint", "Vision box_2d Auto-Crop + Whitener Pipeline"],
            "volume_label": {"en": "Image Batch Size & Print Target", "zh": "图片批次规模与打印/清晰度要求", "ar": "حجم الدفعة ودقة الطباعة"},
            "volume_default": "100–2,000 scanned diagrams/photos per batch (300 DPI print)",
            "specs_label": {"en": "Reference Materials (Attach 2–3 Sample Scans)", "zh": "必备参考素材（请附 2–3 张带典型阴影的原图）", "ar": "المواد المرجعية (أرفق 2-3 صور تجريبية)"},
            "specs_default": "Attach 2–3 shadowed scan/photo examples + preferred mode (grayscale-preserved vs crisp binary).",
        },
    },
]
