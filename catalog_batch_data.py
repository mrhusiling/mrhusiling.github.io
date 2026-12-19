"""Rich trilingual case study specs for the 6 foundational data automation repositories."""

DATA_POSTS: list[dict] = [
    {
        "slug": "api-to-sheets-etl-starter",
        "repo_url": "https://github.com/mrhusiling/api-to-sheets-etl-starter",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "badge": {"en": "API → Excel ETL", "zh": "接口入库 ETL", "ar": "مزامنة API"},
        "stack": ["Python 3.12", "JSON ETL", "SQLite Upsert", "openpyxl"],
        "title": {
            "en": "Paginated REST API to SQLite Upsert & Excel Sync Pipeline",
            "zh": "分页 REST JSON 接口拉取、SQLite 幂等入库与 Excel 同步器",
            "ar": "سحب JSON متعدد الصفحات ومزامنته مع SQLite و Excel",
        },
        "excerpt": {
            "en": "Flattens nested paginated JSON API feeds, deduplicates via SQLite ON CONFLICT DO UPDATE, and exports typed currency Excel workbooks & BOM CSVs.",
            "zh": "自动遍历分页嵌套 JSON 接口，通过 SQLite 唯一键幂等更新（不产生重复行），同步导出货币格式 .xlsx 与 utf-8-sig .csv。",
            "ar": "تفكيك استجابات JSON وتحديث SQLite بدون تكرار مع تصدير Excel احترافي.",
        },
        "benchmarks": [
            {"val": "ON CONFLICT", "label": {"en": "Idempotent SQLite upsert", "zh": "重复拉取幂等零冗余", "ar": "تحديث بدون تكرار"}},
            {"val": "$#,##0.00", "label": {"en": "Typed currency workbooks", "zh": "数值货币格式支持求和", "ar": "تنسيق عملات رقمي"}},
            {"val": "UTF-8-SIG", "label": {"en": "BOM-safe Excel CSV", "zh": "双击打开零乱码编码", "ar": "توافق أحرف Excel"}},
        ],
        "challenge": {
            "en": "Operations analysts waste hours manually clicking through paginated admin APIs or overwriting CSV snapshots that drop updated records and corrupt multi-byte characters.",
            "zh": "运营同学人工翻页导出 REST API JSON 极其繁琐，每天覆盖 CSV 既容易丢历史增量状态，又经常在 Excel 里打开变成乱码。",
            "ar": "التصدير اليدوي لصفحات API المتعددة يضيع الوقت ويفقد سجل التحديثات ويفسد الترميز.",
        },
        "architecture": {
            "en": "Fetches paginated JSON envelopes, extracts and flattens nested attributes cleanly, upserts records into SQLite via primary key ON CONFLICT DO UPDATE, and formats frozen-header Excel workbooks.",
            "zh": "分页抓取器解析嵌套载荷 → 字段标准化展平 → SQLite 唯一索引冲突更新 → 自动冻结表头与自适应列宽导出 Excel。",
            "ar": "جلب الصفحات وتسطيح الحقول وتحديث SQLite ثم تصدير ملفات Excel منسقة.",
        },
        "result": {
            "en": "Repeatable one-command sync producing clean relational history in SQLite plus ready-to-share .xlsx & BOM .csv files.",
            "zh": "一条命令反复重跑始终保持零重复行，兼顾本地历史库留痕与可直接发老板的成品表。",
            "ar": "تشغيل متكرر بدون تكرارات مع ملفات Excel جاهزة للمشاركة.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Paginated Nested JSON Feed", "zh": "1. 分页嵌套 JSON 原始输入", "ar": "1. تدفق JSON المتعدد"},
                "detail": {"en": "API pages return nested objects (customer.name, meta.amount_str) with overlapping records across page boundaries.", "zh": "API 按页返回深层嵌套 JSON（含重复跨页数据与字符串金额）。", "ar": "استجابات API متداخلة مع تكرار عبر الصفحات."},
                "sample": "{\"page\": 1, \"items\": [{\"id\": \"TXN-90**\", \"client\": {\"name\": \"Ac** Su****\"}, \"total\": \"$1,240.00\"}]}",
            },
            {
                "stage": {"en": "2. Flatten & SQLite Upsert", "zh": "2. 字段展平与 SQLite 幂等更新", "ar": "2. التسطيح وتحديث SQLite"},
                "detail": {"en": "Flattens fields, strips currency formatting to float, and upserts on record_id so re-runs update rather than duplicate.", "zh": "展平嵌套字段转浮点数值后写入 SQLite 主键，重复 ID 自动刷新字段而非新增重复行。", "ar": "تحويل الأرقام وتحديث السجلات القائمة بالمعرف الفريد."},
                "sample": "INSERT ... ON CONFLICT(record_id) DO UPDATE SET total_usd=1240.00",
            },
            {
                "stage": {"en": "3. Styled Workbook & BOM CSV", "zh": "3. 成品工作簿与防乱码 CSV", "ar": "3. تصدير Excel و CSV"},
                "detail": {"en": "Exports frozen top row, typed $#,##0.00 columns, and utf-8-sig CSV.", "zh": "产出首行冻结、数值金额格式化 .xlsx 与带 BOM CSV。", "ar": "ملف .xlsx منسق مع تجميد العناوين و CSV آمن."},
                "sample": "etl_master.xlsx: TXN-90** | Ac** Su**** | 2026-12-10 | $1,240.00 | Active",
            },
        ],
        "params": [
            {"name": "page_size", "default": "50 / 100", "desc": {"en": "Records fetched per pagination request", "zh": "单页分页拉取条数上限", "ar": "عدد السجلات لكل صفحة"}},
            {"name": "ON CONFLICT", "default": "record_id", "desc": {"en": "Deterministic upsert key preventing duplicate rows", "zh": "SQLite 幂等防重复主键", "ar": "مفتاح التفرد والتحديث"}},
            {"name": "encoding", "default": "utf-8-sig", "desc": {"en": "Ensures zero-garble CSV opening in Microsoft Excel", "zh": "Excel 双击不乱码的 BOM 编码", "ar": "ترميز متوافق مع Excel"}},
        ],
        "safeguards": [
            {"en": "Explicitly closes SQLite handles cleanly with contextlib.closing() across repeated sync loops.", "zh": "严格关闭 SQLite 连接句柄，杜绝定时任务文件占用冲突。", "ar": "إغلاق اتصالات قاعدة البيانات بأمان."},
            {"en": "Handles missing optional nested JSON keys gracefully with safe defaults instead of KeyError.", "zh": "深层字段缺失提供安全默认值，不因单条缺项整批崩溃。", "ar": "معالجة آمنة للحقول الاختيارية المفقودة."},
            {"en": "Casts currency strings into numeric Excel cells so SUM/Pivot formulas work natively.", "zh": "金额统一转为真正数字类型而非带引号文本。", "ar": "تحويل المبالغ إلى أرقام قابلة للجمع في Excel."},
        ],
        "schema": [
            {"field": "record_id", "fmt": "Primary Key", "note": {"en": "Deterministic external API object ID", "zh": "源接口唯一主键编号", "ar": "المعرف الرئيسي"}},
            {"field": "total_usd", "fmt": "$#,##0.00", "note": {"en": "Numeric float formatted for accounting pivots", "zh": "强类型美元数值列", "ar": "القيمة الرقمية"}},
            {"field": "synced_at", "fmt": "ISO Timestamp", "note": {"en": "UTC synchronization timestamp", "zh": "UTC 最后同步时间戳", "ar": "وقت المزامنة"}},
        ],
        "cli_cmd": "python etl_sync.py --output-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Verifies multi-page JSON ingestion + idempotent SQLite re-sync yields exact unique row count + valid .xlsx.", "zh": "测试分页 JSON 多次重跑写入 SQLite 不产生重复行并产出 .xlsx。", "ar": "اختبار تعدد الصفحات ومنع التكرار."},
        ],
        "similar_use_cases": [
            {"en": "Stripe / Shopify / HubSpot REST API nightly sync to local reporting Excel sheets", "zh": "Stripe / Shopify / CRM 接口夜间自动拉取汇总 Excel", "ar": "مزامنة تقارير Stripe و Shopify الليلية"},
            {"en": "SaaS webhook queue archive into SQLite + weekly finance export", "zh": "业务系统 Webhook 队列落库与周度财务导出", "ar": "أرشفة Webhook وتصديرها مالياً"},
            {"en": "Public GraphQL/REST open-data catalog flattening into clean analyst CSVs", "zh": "公开行业开放接口数据展平并清洗为分析表格", "ar": "تبسيط بيانات API العامة للتحليل"},
        ],
        "code": '''conn.execute("""
    INSERT INTO etl_records (record_id, counterparty, date_iso, total_usd, status)
    VALUES (?, ?, ?, ?, ?)
    ON CONFLICT(record_id) DO UPDATE SET
        counterparty=excluded.counterparty, total_usd=excluded.total_usd, status=excluded.status
""", (rec["id"], rec["counterparty"], rec["date"], rec["amount"], rec["status"]))''',
        "form_config": {
            "outputs": ["Formatted Excel (.xlsx) + SQLite DB", "UTF-8-SIG CSV + Sync Summary", "Reusable Python ETL Sync Script"],
            "volume_label": {"en": "Endpoints / Monthly Records", "zh": "接口数量 / 试做样例行数", "ar": "عدد النقاط وحجم العينة"},
            "volume_default": "Free 20-row sample flattened from your API/JSON sample",
            "specs_label": {"en": "Attach Sample JSON / API Docs & Target Columns", "zh": "请随邮件附上样例 JSON 或接口文档及目标列名", "ar": "أرفق عينة JSON أو وثائق API والأعمدة المطلوبة"},
            "specs_default": "Attach a redacted JSON payload or public API docs + desired spreadsheet columns.",
        },
    },
    {
        "slug": "bank-invoice-reconciler",
        "repo_url": "https://github.com/mrhusiling/bank-invoice-reconciler",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "badge": {"en": "3-Tab Reconciler", "zh": "银行发票对账", "ar": "مطابقة مالية"},
        "stack": ["Python 3.12", "openpyxl", "Bookkeeping Diff", "±3d Window"],
        "title": {
            "en": "3-Tab Bank Statement & Invoice Reconciler (±3 Day Settlement Window)",
            "zh": "银行流水与账单自动对账引擎（3 页签输出 + ±3 天到账容差）",
            "ar": "أداة مطابقة كشوف الحساب البنكية والفواتير في 3 أوراق Excel",
        },
        "excerpt": {
            "en": "Matches bank transactions against issued invoices across ±3 day wire delays, isolating Verified Matches, Amount Mismatches, and Unmatched exceptions into 3 color-coded sheets.",
            "zh": "解决跨行到账 1–3 天时差无法用 VLOOKUP 直匹的痛点，自动分拆 Matched / Mismatch / Unmatched 三个彩色审计页签，差额一眼定位。",
            "ar": "مطابقة تلقائية ضمن هامش ±3 أيام مع تقسيم النتائج إلى Matched و Mismatch و Unmatched.",
        },
        "benchmarks": [
            {"val": "±3 Days", "label": {"en": "Wire settlement tolerance", "zh": "支持银行清算时差容差", "ar": "هامش تأخير التحويل"}},
            {"val": "3 Tabs", "label": {"en": "Matched / Mismatch / Unmatched", "zh": "三页签差异自动分流", "ar": "3 أوراق تصنيف تلقائي"}},
            {"val": "$0.01 Tol", "label": {"en": "Exact penny variance check", "zh": "逐笔核查分厘差额", "ar": "دقة فحص الفروقات"}},
        ],
        "challenge": {
            "en": "Wire settlement delays shift bank deposit dates 1–3 days after invoice issue dates, breaking naive Excel VLOOKUP formulas and forcing hours of manual Friday reconciliation.",
            "zh": "银行入账日期通常比开票晚 1 到 3 天，传统 Excel VLOOKUP 匹配不到，财务每到月底或周五就要逐笔翻查流水与发票。",
            "ar": "تأخر التحويلات البنكية 1-3 أيام يربك معادلات Excel ويجبر المحاسبين على المراجعة اليدوية.",
        },
        "architecture": {
            "en": "Normalizes counterparty keys & ISO dates, evaluates candidate invoice/bank pairs inside a configurable ±3 day date window, checks penny-level amount delta, and builds a 3-worksheet styled openpyxl workbook.",
            "zh": "归一化客户名与 ISO 日期 → 在 ±3 天窗口内搜索配对 → 核算实收与开票差额 → 分流生成绿/黄/红三页签合规审计 Excel。",
            "ar": "توحيد الأسماء والتواريخ ثم المطابقة ضمن ±3 أيام وتوليد ملف Excel ثلاثي الأوراق.",
        },
        "result": {
            "en": "Automates weekly bookkeeping reconciliation in under 2 seconds while isolating fee deductions and missing payments clearly.",
            "zh": "几小时的手工核对压缩为 2 秒自动出表，手续费扣款少收与未到账单据全部隔离标色。",
            "ar": "تحويل ساعات المراجعة إلى ثوانٍ مع كشف الفروقات والمدفوعات الناقصة.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Offset Bank & Invoice Feeds", "zh": "1. 错位日期的流水与开票表", "ar": "1. بيانات البنك والفواتير"},
                "detail": {"en": "Bank deposit arrives Dec 07 ($1,248.40) for Dec 05 invoice; another shows $25 wire fee deduction.", "zh": "发票 12-05 开出，银行 12-07 才入账；另有部分笔扣除了 25 美元银行电汇手续费。", "ar": "إيداع بنكي متأخر يومين وحوالة مقتطع منها رسوم."},
                "sample": "INV #0842 (2026-12-05, $1,248.40) <-> BANK TXN-90** (2026-12-07, $1,248.40)",
            },
            {
                "stage": {"en": "2. Window Match + Variance Check", "zh": "2. 时差窗口配对与差额计算", "ar": "2. مطابقة النافذة وحساب الفرق"},
                "detail": {"en": "Computes abs(bank_date - inv_date) <= 3 and splits exact matches from partial-payment variances.", "zh": "校验日期差 <=3 天后逐笔计算金额差额，区分完全一致与金额偏差。", "ar": "فحص فرق الأيام <=3 وحساب الفرق المالي."},
                "sample": "delta_days=2 <= 3 | #0842 -> Matched ($0.00 diff) | #0843 -> Mismatch (-$25.00)",
            },
            {
                "stage": {"en": "3. 3-Worksheet Audited .xlsx", "zh": "3. 三页签分级审计 Excel 交付", "ar": "3. ملف Excel من 3 أوراق"},
                "detail": {"en": "Populates Matched, Amount Mismatch, and Unmatched sheets with currency formats and variance columns.", "zh": "输出三张独立 Sheet，冻结表头并配置货币格式方便财务直接批注核销。", "ar": "تعبئة الأوراق الثلاث مع تلوين الحالات وتنسيق العملات."},
                "sample": "reconciliation_report.xlsx [Matched (3) | Mismatch (1) | Unmatched (1)]",
            },
        ],
        "params": [
            {"name": "date_window_days", "default": "3", "desc": {"en": "Maximum settlement lag allowed for candidate matches", "zh": "允许入账晚于开票的最大容差天数", "ar": "أقصى فرق أيام مسموح به"}},
            {"name": "amount_tolerance", "default": "0.01", "desc": {"en": "Rounding tolerance threshold before flagging Mismatch", "zh": "触发金额差异告警的最小分厘阈值", "ar": "حد فرق المبلغ المسموح"}},
        ],
        "safeguards": [
            {"en": "Marks matched IDs as consumed 1-to-1 so one bank wire can never satisfy two identical invoices accidentally.", "zh": "严格一对一消耗锁，防止同一笔银行收款重复核销两张同金额发票。", "ar": "استهلاك مطابق واحد لواحد لمنع المطابقة المزدوجة."},
            {"en": "Preserves every unmatched row cleanly on Tab 3 instead of silently dropping orphan records.", "zh": "所有孤立无对应单据完整保留在 Unmatched 页签，零静默丢失。", "ar": "حفظ السجلات غير المطابقة في ورقة مستقلة."},
        ],
        "schema": [
            {"field": "Sheet 1: Matched", "fmt": "Green Status", "note": {"en": "Settled transactions within ±3 day window", "zh": "核销一致已到账流水明细", "ar": "المعاملات المطابقة"}},
            {"field": "Sheet 2: Mismatch", "fmt": "Amber Delta", "note": {"en": "Matched counterparties with exact $ variance", "zh": "扣手续费或短付金额差异清单", "ar": "فروقات المبالغ"}},
            {"field": "Sheet 3: Unmatched", "fmt": "Red Flag", "note": {"en": "Open unpaid invoices or unidentified deposits", "zh": "未核销发票与待认领入账流水", "ar": "السجلات المعلقة"}},
        ],
        "cli_cmd": "python reconcile.py\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Tests ±3 day settlement lag match, partial payment variance isolation, and 3-tab Excel creation.", "zh": "验证 ±3 天容差配对、差额隔离与 3 页签 Excel 生成。", "ar": "اختبار نافذة 3 أيام وتوليد 3 أوراق."},
        ],
        "similar_use_cases": [
            {"en": "Shopify / Amazon / Stripe payout CSV vs accounting software invoice reconciliation", "zh": "跨境平台回款结算单与内部 ERP 订单逐笔对账", "ar": "مطابقة دفعات المتاجر مع الفواتير"},
            {"en": "Logistics carrier freight bill audit vs quoted shipping manifest rates", "zh": "货代账单运费与报价合同费率自动逐笔稽核", "ar": "تدقيق فواتير الشحن مقابل الأسعار"},
            {"en": "Corporate credit card statement matching against employee expense claims", "zh": "企业对公信用卡月结单与员工报销明细对账", "ar": "مطابقة كشوف البطاقات مع المصروفات"},
        ],
        "code": '''delta_days = abs((bank_date - inv_date).days)
if delta_days <= date_window_days:
    variance = round(bank_amt - inv_amt, 2)
    target_sheet = "Matched" if abs(variance) < 0.01 else "Mismatch"''',
        "form_config": {
            "outputs": ["3-Tab Audited Excel (.xlsx)", "Exception Summary CSV + .xlsx", "Reusable Reconciliation Python Script"],
            "volume_label": {"en": "Monthly Rows / Sample Scope", "zh": "月流水笔数 / 免费试对账样例", "ar": "عدد المعاملات ونطاق العينة"},
            "volume_default": "Free 20-row sample reconciliation across bank + invoice CSVs",
            "specs_label": {"en": "Attach 15–20 Row Sample Bank & Invoice CSVs + Tolerance Rules", "zh": "请随邮件附上 15–20 行（可脱敏）银行与账单样例表及匹配规则", "ar": "أرفق عينتين لكشف البنك والفواتير مع شروط المطابقة"},
            "specs_default": "Attach 15–20 masked rows from both bank & invoice exports + date tolerance and matching keys.",
        },
    },
    {
        "slug": "ecommerce-price-stock-monitor",
        "repo_url": "https://github.com/mrhusiling/ecommerce-price-stock-monitor",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "badge": {"en": "Price & Stock", "zh": "价格库存监控", "ar": "مراقبة الأسعار"},
        "stack": ["Python 3.12", "Snapshot Diff", "Webhook JSON", "openpyxl"],
        "title": {
            "en": "E-Commerce Competitor Price Drop & Stockout Snapshot Monitor",
            "zh": "跨境电商价格波动、缺货下架监控与差异告警管线",
            "ar": "مراقب تغيّر أسعار المتاجر ونفاد المخزون عبر مقارنة اللقطات",
        },
        "excerpt": {
            "en": "Compares daily product catalog snapshots against baseline prices and stock flags, isolating exact drops, hikes, restocks, and stockouts into dual-tab Excel & webhook JSON.",
            "zh": "每日自动比对商品目录前后两期快照，精准定位降价、涨价、补货与缺货 SKU，生成重点告警工作簿与 Webhook 通知载荷。",
            "ar": "مقارنة يومية للقطات الأسعار والمخزون مع تنبيهات فورية في Excel و Webhook JSON.",
        },
        "benchmarks": [
            {"val": "2 Tabs", "label": {"en": "Alerts + Full Catalog", "zh": "重点变更告警 + 全量快照", "ar": "تنبيهات ولقطة شاملة"}},
            {"val": "% Delta", "label": {"en": "Exact price swing math", "zh": "精准计算涨跌金额与比例", "ar": "حساب نسبة تغير السعر"}},
            {"val": "Webhook", "label": {"en": "Slack/Discord JSON ready", "zh": "直接兼容钉钉/Slack 推送", "ar": "جاهز لربط التنبيهات"}},
        ],
        "challenge": {
            "en": "Pricing teams struggle to notice sudden competitor discounts or supplier stockouts hidden across thousands of unchanged catalog rows.",
            "zh": "面对成千上万个 SKU 的日报表，哪个供应商突然断货、哪家竞品暗自降价 15%，人工比对极易错过黄金调价窗口。",
            "ar": "اكتشاف خصومات المنافسين أو نفاد المخزون وسط آلاف السلع يدوياً بطيء للغاية.",
        },
        "architecture": {
            "en": "Parses Day-1 baseline vs Day-2 snapshot by SKU key, computes numeric currency delta and stock transition states, outputs Alerts + Full Snapshot tabs alongside JSON webhook payloads.",
            "zh": "按 SKU 主键对比前后两天数据 → 计算价格绝对差值/涨跌幅与有货状态跃迁 → 分出 Alerts 重点异常表并输出 JSON 告警消息。",
            "ar": "مقارنة لقطتي السعر والمخزون حسب SKU وحساب الفروقات وتوليد تقارير وتنبيهات JSON.",
        },
        "result": {
            "en": "Cuts out 95% unchanged noise so merchandising buyers only review verified price swings and stockouts.",
            "zh": "屏蔽未变动商品噪音，只让选品与采销人员每天直击核心价格波动与断货告警。",
            "ar": "تصفية البيانات الثابتة والتركيز فقط على تغيرات الأسعار ونفاد المخزون.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Day 1 vs Day 2 Snapshots", "zh": "1. 前后两期商品快照对比", "ar": "1. لقطة اليوم الأول والثاني"},
                "detail": {"en": "Day 1: SKU HW-101 $249.00 In Stock | HW-207 $1,199.99 In Stock. Day 2 drops HW-101 to $219.00 and HW-207 stocks out.", "zh": "次日快照发现 HW-101 降价 30 美元，HW-207 库存清零变为 Out of Stock。", "ar": "انخفاض سعر SKU HW-101 ونفاد مخزون HW-207."},
                "sample": "Day 1 HW-101 $249.00 -> Day 2 $219.00 (-12.0%) | HW-207 In Stock -> Out of Stock",
            },
            {
                "stage": {"en": "2. State Transition Classifier", "zh": "2. 状态跃迁判定器", "ar": "2. مصنف التغيرات"},
                "detail": {"en": "Classifies every SKU cleanly into PRICE DROP, PRICE HIKE, STOCKOUT ALERT, RESTOCKED, or UNCHANGED.", "zh": "精准判定每条 SKU 属于降价、涨价、断货、补货或无变化。", "ar": "تصنيف دقيق لانخفاض السعر والارتفاع والنفاد."},
                "sample": "HW-101: PRICE DROP (-$30.00) | HW-207: STOCKOUT ALERT",
            },
            {
                "stage": {"en": "3. Dual-Tab Excel + Alert JSON", "zh": "3. 双页签 Excel 与告警 JSON", "ar": "3. ملف Excel من ورقتين وتنبيهات"},
                "detail": {"en": "Writes color-coded Alerts tab + Full Snapshot tab and emits alert_payload.json.", "zh": "产出彩色高亮告警 Excel（Alerts + Snapshot）与自动化推送 JSON。", "ar": "ملف .xlsx ملون مع حمولة alert_payload.json."},
                "sample": "price_monitor_report.xlsx -> Tab 1 Alerts (2 rows) | Tab 2 Full (5 rows)",
            },
        ],
        "params": [
            {"name": "min_pct_change", "default": "0.0", "desc": {"en": "Optional threshold filtering tiny cent fluctuations", "zh": "可选的最小波动百分比过滤门限", "ar": "نسبة التغير الدنيا للتنبيه"}},
            {"name": "sku_key", "default": "SKU", "desc": {"en": "Unique product identifier matching snapshots across runs", "zh": "跨周期比对的商品唯一 SKU 编码", "ar": "رمز المنتج الفريد SKU"}},
        ],
        "safeguards": [
            {"en": "Strips currency symbols & commas cleanly before arithmetic diffing so '$1,199.99' never breaks float parsing.", "zh": "差值计算前自动剥离货币符与千位逗号，保证精准浮点运算。", "ar": "تنظيف رموز العملات والفواصل قبل الحساب."},
            {"en": "Detects newly added or delisted SKUs missing from yesterday's baseline without KeyError.", "zh": "自动捕获昨日无记录的新上架或已下架商品，绝不报键值异常。", "ar": "كشف المنتجات المضافة حديثاً أو المحذوفة بأمان."},
        ],
        "schema": [
            {"field": "prev_price / curr_price", "fmt": "$#,##0.00", "note": {"en": "Numeric baseline & latest observed price", "zh": "基线价格与最新抓取价格", "ar": "السعر السابق والحالي"}},
            {"field": "alert_event", "fmt": "Color Pill", "note": {"en": "PRICE DROP / STOCKOUT ALERT / RESTOCKED", "zh": "彩色标记的价格与库存告警事件", "ar": "نوع التنبيه الملون"}},
        ],
        "cli_cmd": "python monitor.py --prev day1.html --curr day2.html --output-dir out\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Verifies price drop percentage calculation, stockout detection, and dual-tab .xlsx + webhook JSON output.", "zh": "验证降价百分比、缺货事件判定与双表 Excel + Webhook JSON 输出。", "ar": "اختبار حساب الخصم وكشف النفاد والتصدير."},
        ],
        "similar_use_cases": [
            {"en": "MAP (Minimum Advertised Price) violation tracking across authorized resellers", "zh": "品牌方全网经销商最低限价（MAP）破价破仓监测系统", "ar": "مراقبة التزام الموزعين بالحد الأدنى للأسعار"},
            {"en": "Wholesale distributor inventory feed monitoring feeding Shopify stock sync", "zh": "上游批发商每日库存变动监控并自动联动店铺上下架", "ar": "مزامنة مخزون الموردين مع المتاجر"},
            {"en": "SaaS / flight / real-estate listing price-change watchlist alerts", "zh": "公开房源/机票/服务套餐降价监控订阅告警工具", "ar": "تنبيهات تغير أسعار العقارات والخدمات"},
        ],
        "code": '''delta = round(curr_price - prev_price, 2)
pct = round((delta / prev_price) * 100, 1) if prev_price else 0.0
if prev_stock and not curr_stock:
    event = "STOCKOUT ALERT"
elif delta < 0:
    event = f"PRICE DROP ({pct}%)"''',
        "form_config": {
            "outputs": ["Dual-Tab Alert Excel (.xlsx)", "Webhook JSON + Diff CSV", "Scheduled Python Monitor Script"],
            "volume_label": {"en": "Public SKUs / Check Interval", "zh": "监控商品数量与频率", "ar": "عدد السلع ومعدل الفحص"},
            "volume_default": "Free 20-row public SKU snapshot + simulated diff preview",
            "specs_label": {"en": "Include Public Category URL(s) & Alert Rules in Email", "zh": "请随邮件附上公开商品目录网址与告警触发规则", "ar": "أرفق روابط المنتجات العامة وقواعد التنبيه"},
            "specs_default": "Public product category URLs + price/stock thresholds and preferred alert format (Excel / Slack / Webhook).",
        },
    },
    {
        "slug": "excel-csv-merge-cleaner",
        "repo_url": "https://github.com/mrhusiling/excel-csv-merge-cleaner",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "interactive_lab": "excel",
        "badge": {"en": "Interactive Excel Lab", "zh": "可交互清洗台", "ar": "مختبر Excel التفاعلي"},
        "stack": ["Python 3.12", "pandas", "openpyxl", "UTF-8 BOM"],
        "title": {
            "en": "Multi-CSV/Excel Merger, Encoding Fixer & Live Diff Workbench",
            "zh": "多表 CSV/Excel 合并去重、乱码修复与实时 Diff 实验室",
            "ar": "دمج وتنظيف ملفات CSV و Excel مع مختبر مقارنة تفاعلي",
        },
        "excerpt": {
            "en": "Merges split regional exports into one clean workbook, repairs UTF-8 encoding & mixed currency strings, normalizes ISO dates, builds an Audit Summary sheet, and embeds a live CSV diff lab.",
            "zh": "将数十份脏乱分部 CSV/XLSX 一键合为防乱码成品总表，统一日期与美元格式并附带 Audit Summary 稽核页签；下方支持上传本地 CSV 实时测试！",
            "ar": "دمج الملفات المتفرقة وإصلاح الترميز والعملات والتواريخ مع تجربة محلية مباشرة أدناه.",
        },
        "benchmarks": [
            {"val": "4 hrs → 12s", "label": {"en": "Multi-file merge speed", "zh": "多文件合并耗时骤降", "ar": "تسريع دمج الملفات"}},
            {"val": "ISO Dates", "label": {"en": "Mixed US/EU date fix", "zh": "欧美混杂日期自动归一", "ar": "توحيد التواريخ لـ ISO"}},
            {"val": "Audit Tab", "label": {"en": "Summary metrics sheet", "zh": "内置数据清洗审计汇总页", "ar": "ورقة ملخص التدقيق"}},
        ],
        "challenge": {
            "en": "Combining monthly exports from regional offices chokes desktop Excel: inconsistent names ('  jo** D** '), mixed US/EU dates, currency text ('USD 1,450'), blank spacer rows, and duplicate leads.",
            "zh": "合并各个区域或月份导出的几十份表格极易让 Excel 卡死，且存在首尾空格、大小写混杂、美式/欧式日期混合、空行坏行（--- / ERR）与重复客户记录。",
            "ar": "دمج ملفات الفروع يبطئ Excel ويترك فراغات وتواريخ غير متسقة وعملات مختلطة وتكرارات.",
        },
        "architecture": {
            "en": "Loads directory CSV/XLSX streams, drops empty/error sentinels, title-cases entities, parses mixed date formats into ISO YYYY-MM-DD, casts currencies to numeric floats, deduplicates on composite keys, and adds an Audit Summary worksheet.",
            "zh": "批量扫描目录下全部表格 → 剔除坏行空行 → 实体名称标准化 → 多格式日期解析与金额数值化 → 复合键去重 → 输出主表与审计总结双页签工作簿。",
            "ar": "قراءة الملفات، حذف الأسطر التالفة، توحيد الأسماء والتواريخ والأرقام، إزالة التكرار وتوليد ورقة التدقيق.",
        },
        "result": {
            "en": "Repeatable pipeline turning messy spreadsheets into pivot-ready Excel masters—try toggling live rules or uploading your own CSV below.",
            "zh": "可重复运行的一键合表管线；下方内置实时交互台，可直接开关清洗规则或上传你的本地 CSV 查看前后 Diff 与生成脚本。",
            "ar": "أتمتة كاملة مع مختبر تفاعلي أدناه لتجربة قواعد التنظيف ورفع ملف CSV محلي.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Broken Regional CSV Rows", "zh": "1. 杂乱分表与坏行输入", "ar": "1. صفوف CSV غير منظمة"},
                "detail": {"en": "Contains whitespace, mixed dates ('12/3/26' vs '03-24-2026'), 'USD 1,450.00', and 'ERR' rows.", "zh": "含前后空格、混杂日期格式、带货币前缀文本与空/错误行。", "ar": "يحتوي على مسافات وتواريخ مختلطة وأسطر تالفة."},
                "sample": "'  jo** D** ', jo**@ac**.co, 12/3/26, '$1,200 ' | 'N/A', '', 'ERR'",
            },
            {
                "stage": {"en": "2. Deterministic Cleaning Rules", "zh": "2. 规范化清洗与去重处理", "ar": "2. قواعد التنظيف المحددة"},
                "detail": {"en": "Drops 2 corrupt rows, title-cases names, normalizes dates -> 2026-03-12, and removes duplicate emails.", "zh": "剔除 2 条坏行，规范大小写与 ISO 日期，按邮箱+日期精准去重。", "ar": "حذف التالف، توحيد الأسماء والتواريخ وإزالة التكرار."},
                "sample": "Dropped=2 corrupt | Normalized='Jo** D**', '2026-03-12', 1200.00 | Dropped 1 dupe",
            },
            {
                "stage": {"en": "3. Audited Master Workbook", "zh": "3. 主表 + Audit Summary 交付件", "ar": "3. ملف Excel النهائي وورقة التدقيق"},
                "detail": {"en": "Outputs cleaned_master.xlsx (Cleaned Data + Audit Summary) alongside utf-8-sig CSV.", "zh": "产出带格式主表与审计汇总页签的 cleaned_master.xlsx 及防乱码 CSV。", "ar": "ملف cleaned_master.xlsx كامل مع CSV آمن."},
                "sample": "cleaned_master.xlsx -> 5 verified rows + Audit Summary (Raw: 8 | Dropped: 2 | Dupes: 1)",
            },
        ],
        "params": [
            {"name": "encoding", "default": "utf-8-sig", "desc": {"en": "Reads legacy UTF-8/CP1252 safely and exports BOM CSV", "zh": "自动兼容多编码读取并统一导出防乱码 BOM", "ar": "معالجة الترميز بأمان"}},
            {"name": "subset", "default": "['email', 'date']", "desc": {"en": "Composite deduplication columns", "zh": "合并去重联合判定键", "ar": "أعمدة منع التكرار"}},
        ],
        "safeguards": [
            {"en": "Explicitly isolates and counts dropped corrupt rows inside Audit Summary rather than silently losing data.", "zh": "所有被剔除的空行与异常行数量全部记录进 Audit Summary 页签供审计。", "ar": "تسجيل عدد الصفوف المحذوفة في ورقة التدقيق."},
            {"en": "Formats amount cells with Excel $#,##0.00 numeric types so formulas work immediately.", "zh": "数字货币字段写入真正浮点类型，直接支持透视表求和。", "ar": "تنسيق المبالغ كأرقام فعلية لـ Excel."},
        ],
        "schema": [
            {"field": "Sheet 1: Cleaned Data", "fmt": "Frozen Table", "note": {"en": "Title-cased, ISO-dated, deduplicated master rows", "zh": "去重标准化后的主数据总表", "ar": "البيانات الموحدة المنظفة"}},
            {"field": "Sheet 2: Audit Summary", "fmt": "Metrics Tab", "note": {"en": "Counts of raw rows, corrupt drops, and duplicates removed", "zh": "原始行数、坏行剔除与去重统计报告", "ar": "إحصائيات التنظيف"}},
        ],
        "cli_cmd": "python clean_spreadsheets.py --input-dir sample_data\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Verifies corrupt row removal, date/currency normalization, email deduplication, and 2-sheet .xlsx export.", "zh": "测试坏行清理、日期货币归一、去重及双页签 Excel 生成。", "ar": "اختبار التنظيف الكامل وإنتاج ورقتي Excel."},
        ],
        "similar_use_cases": [
            {"en": "Consolidating weekly multi-branch POS / sales CSV exports into executive dashboards", "zh": "多门店/多平台销售周报自动汇总与清洗脚本", "ar": "دمج مبيعات الفروع في لوحة قيادة"},
            {"en": "HubSpot / Salesforce CRM lead-list hygiene (phone, domain, title-case & dedup)", "zh": "HubSpot / Salesforce 客户线索池导入前批量清洗去重", "ar": "تنظيف قوائم العملاء قبل الاستيراد لـ CRM"},
            {"en": "Survey / HR / payroll multi-sheet workbook standardization & validation", "zh": "问卷/人事/薪资多表格汇总与异常值稽核导出", "ar": "توحيد جداول الاستبيانات والموارد البشرية"},
        ],
        "code": '''df = pd.concat(frames, ignore_index=True)
df = df[~df["customer"].astype(str).str.strip().isin(["", "N/A", "---", "ERR"])]
df["customer"] = df["customer"].astype(str).str.strip().str.title()
df["date_iso"] = df["date"].apply(normalize_date_to_iso)
df["amount_usd"] = df["amount"].apply(parse_numeric_currency)
df = df.drop_duplicates(subset=["email", "date_iso"], keep="first")''',
        "form_config": {
            "outputs": ["Formatted Master Excel (.xlsx)", "UTF-8-SIG Cleaned CSV + Audit Summary", "Cleaned Data + Reusable Pandas Script"],
            "volume_label": {"en": "Files Count & Estimated Rows", "zh": "表格文件数与总行数", "ar": "عدد الملفات والصفوف"},
            "volume_default": "Free 20-row cleaned preview from 1–2 messy files",
            "specs_label": {"en": "Attach 1–2 Sample Spreadsheets & Cleaning Rules in Email", "zh": "请随邮件附上 1–2 份脱敏表格样例并写明去重与清洗要求", "ar": "أرفق 1-2 ملف عينة مع قواعد التنظيف"},
            "specs_default": "Attach 1–2 sample CSV/XLSX files + required dedup keys, date format, currency rules, and output schema.",
        },
    },
    {
        "slug": "public-web-scraper-starter",
        "repo_url": "https://github.com/mrhusiling/public-web-scraper-starter",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "interactive_lab": "scraper",
        "badge": {"en": "Interactive Scraper IDE", "zh": "可交互采集台", "ar": "منصة استخراج حية"},
        "stack": ["Python 3.12", "Playwright", "BeautifulSoup", "openpyxl"],
        "title": {
            "en": "Public Web Directory Scraper & Domain-Deduplicated Excel Pipeline",
            "zh": "公开网页目录分页采集、域名去重与 Playwright 实操控制台",
            "ar": "مستخرج أدلة الويب العامة مع إزالة التكرار والتجربة التفاعلية",
        },
        "excerpt": {
            "en": "Politely scrapes paginated public listings with domain-level deduplication, detail-URL enrichment, styled Excel output, and includes the interactive Telemetry Scraper IDE below.",
            "zh": "针对公开目录站点礼貌翻页采集并按域名自动去重合并，支持详情页深采与成品 Excel 输出；下方内置 Telemetry 交互控制台可动态增删列实时跑一遍！",
            "ar": "استخراج الصفحات العامة مع إزالة النطاقات المكررة ووحدة تحكم تفاعلية متكاملة أدناه.",
        },
        "benchmarks": [
            {"val": "4,860 → 4,746", "label": {"en": "Auto-stripped duplicate domains", "zh": "自动识别并剥离重复分支", "ar": "حذف النطاقات المكررة"}},
            {"val": "Numeric USD", "label": {"en": "Sortable numeric quote parsing", "zh": "报价字段标准化为可排序数字", "ar": "تحويل الأسعار لأرقام"}},
            {"val": "Public Only", "label": {"en": "Polite non-gated scraping", "zh": "严格遵守公开合规采集", "ar": "صفحات عامة مصرح بها"}},
        ],
        "challenge": {
            "en": "Public contractor and B2B directories split hundreds of pages across pagination links while repeating regional branch listings sharing the same domain.",
            "zh": "B2B 名录网站动辄上百页且需点击详情页才能拿到邮箱和报价，同一家企业的多个分公司还反复占用行数，导致导出名录脏乱。",
            "ar": "أدلة الشركات تتوزع على مئات الصفحات وتكرر الفروع بنفس النطاق.",
        },
        "architecture": {
            "en": "Iterates paginated listing views with rate delays, parses HTML cards cleanly, normalizes website domains for deduplication, converts quote strings into typed USD floats, and exports .xlsx/.csv/.json.",
            "zh": "礼貌速率分页拉取列表 → 解析详情卡片字段 → 域名归一化去重 → 报价转数值货币格式 → 同步导出三大通用数据格式。",
            "ar": "تصفح مهذب للصفحات، استخلاص البطاقات، توحيد النطاقات لمنع التكرار وتصدير Excel.",
        },
        "result": {
            "en": "Delivers deduplicated, CRM-ready B2B datasets—configure columns, inspect simulated worker logs, and export Playwright code live below.",
            "zh": "直接产出去重干净、可一键导进 CRM 的 B2B 客户名单；下方交互控制台支持实时增删字段与复制 Playwright 脚本。",
            "ar": "بيانات نظيفة جاهزة لـ CRM مع إمكانية تخصيص الأعمدة وتجربة الكود أدناه.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Paginated Public Cards", "zh": "1. 分页 HTML 卡片与重复分支", "ar": "1. بطاقات الصفحات العامة"},
                "detail": {"en": "Directory pages contain multiple branch cards sharing ap**bu******.example.", "zh": "列表存在同一家企业两个分支共享相同官网域名 ap**bu******.example。", "ar": "تحتوي الصفحات على فروع مكررة بنفس الموقع."},
                "sample": "<article>Ap** Bu****** (Branch) | ap**bu******.example | $149</article> (DUP)",
            },
            {
                "stage": {"en": "2. Domain Dedup + Numeric Cast", "zh": "2. 域名去重与数值解析", "ar": "2. إزالة التكرار وتحويل الأرقام"},
                "detail": {"en": "Normalizes domain key, drops 1 duplicate branch, and parses '$149' into float 149.00.", "zh": "以域名为主键剔除重复分支，并将报价转成可筛选排序的浮点数。", "ar": "إزالة التكرار حسب النطاق وتحويل السعر إلى رقم."},
                "sample": "Dropped 1 duplicate (ap**bu******.example) | avg_quote=149.00",
            },
            {
                "stage": {"en": "3. CRM-Ready .xlsx & .json", "zh": "3. CRM 就绪 Excel 与 JSON", "ar": "3. ملفات Excel و JSON الجاهزة"},
                "detail": {"en": "Outputs styled openpyxl workbook, utf-8-sig CSV, and clean JSON feed.", "zh": "输出可排序 Excel 工作簿、防乱码 CSV 及 API 兼容 JSON。", "ar": "ملف .xlsx منسق مع CSV و JSON."},
                "sample": "4 unique verified listings -> scraped_directory.xlsx",
            },
        ],
        "params": [
            {"name": "delay_sec", "default": "1.0–2.5s", "desc": {"en": "Polite pacing between paginated requests", "zh": "礼貌请求限速间隔，避免给目标站造成压力", "ar": "تأخير مهذب بين الطلبات"}},
            {"name": "dedupe_key", "default": "domain", "desc": {"en": "Primary uniqueness normalizer stripping www/paths", "zh": "自动去除 www 与路径后的官网域名主键", "ar": "النطاق الموحد لمنع التكرار"}},
        ],
        "safeguards": [
            {"en": "Strictly targets public, non-gated directories—never bypasses login walls, paywalls, or CAPTCHAs.", "zh": "坚持仅面向免登录公开目录网页，绝不破解验证墙或反爬措施。", "ar": "يستهدف الصفحات العامة فقط دون تجاوز أي حماية."},
            {"en": "Exponential retry with backoff handles momentary network timeouts gracefully.", "zh": "内置网络超时重试机制，偶发抖动不丢失整批数据。", "ar": "إعادة محاولة ذكية عند انقطاع الاتصال المؤقت."},
        ],
        "schema": [
            {"field": "company / city / category", "fmt": "Text", "note": {"en": "Cleaned entity metadata & location", "zh": "清洗后的企业名、城市与分类", "ar": "الاسم والمدينة والفئة"}},
            {"field": "avg_quote_usd", "fmt": "$#,##0.00", "note": {"en": "Typed numeric quote supporting range filters", "zh": "强类型数值报价字段", "ar": "متوسط السعر الرقمي"}},
            {"field": "domain", "fmt": "Unique Key", "note": {"en": "Normalized canonical host domain", "zh": "用于去重的规范域名键", "ar": "النطاق الرئيسي الفريد"}},
        ],
        "cli_cmd": "python scraper.py --input sample_directory.html\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Verifies HTML listing card extraction, duplicate branch domain dropping, and .xlsx/.csv/.json export.", "zh": "验证目录卡片提取、重复域名剔除及三格式导出。", "ar": "اختبار استخلاص البطاقات وإزالة التكرار والتصدير."},
        ],
        "similar_use_cases": [
            {"en": "B2B Yellow Pages, trade association, and SaaS marketplace directory extraction", "zh": "行业协会名录、黄页与应用商店公开商家信息提取", "ar": "استخراج أدلة الشركات والجمعيات التجارية"},
            {"en": "Public university faculty, clinic, or real-estate agency roster compilation", "zh": "高校院系名录、律所/诊所与公开机构名录整理汇总", "ar": "تجميع قوائم المؤسسات والعيادات العامة"},
            {"en": "Remote job board & open procurement tender feed aggregation into Excel", "zh": "公开招聘榜与政府招投标公告汇总监控表格", "ar": "تجميع إعلانات الوظائف والمناقصات العامة"},
        ],
        "code": '''seen_domains = set()
for card in soup.select("article.listing-card"):
    domain = normalize_domain(card.select_one(".domain").get_text(strip=True))
    if domain and domain not in seen_domains:
        seen_domains.add(domain)
        rows.append(extract_listing_fields(card))''',
        "form_config": {
            "outputs": ["Formatted Excel (.xlsx)", "UTF-8-SIG CSV + JSON", "Dataset + Commented Playwright Python Script"],
            "volume_label": {"en": "Target Pages & Estimated Rows", "zh": "预计抓取页数与行数", "ar": "عدد الصفحات والصفوف المتوقعة"},
            "volume_default": "Free 20-row sample from your public directory URL",
            "specs_label": {"en": "Include Public Target URL & Desired Columns in Email", "zh": "请随邮件附上公开目标网址与需要的列名要求", "ar": "أرفق الرابط العام والأعمدة المطلوبة"},
            "specs_default": "Public non-gated directory URL + required fields (Company, City, Website, Category, Price) and dedup rules.",
        },
    },
    {
        "slug": "pdf-to-excel-extractor",
        "repo_url": "https://github.com/mrhusiling/pdf-to-excel-extractor",
        "category": "data_scraping",
        "form_mode": "free_sample",
        "interactive_lab": "pdf",
        "badge": {"en": "Interactive PDF Studio", "zh": "可交互 PDF 工作台", "ar": "استوديو PDF تفاعلي"},
        "stack": ["Python 3.12", "pdfplumber", "Regex Anchors", "openpyxl"],
        "title": {
            "en": "Multi-Page PDF Invoice & Statement Extractor to Reconciled Excel",
            "zh": "多页供应商发票与账单 PDF 提取到成品对账 Excel 工作台",
            "ar": "استخراج فواتير وكشوف PDF متعددة الصفحات إلى Excel منسق",
        },
        "excerpt": {
            "en": "Parses messy multi-page vendor PDFs via layout anchors, normalizes mixed dates to ISO, casts USD amounts, flags missing tax IDs, and embeds the live PDF Studio below.",
            "zh": "解析不同排版的多页供应商发票与海关清单，统一日期为 ISO 并转成数字金额，缺失税号自动标黄预警；下方可直接粘贴文本或上传 .txt 在线提取！",
            "ar": "تحليل فواتير PDF وتوحيد التواريخ والعملات وتمييز النواقص مع أداة تجربة حية بالصفحة.",
        },
        "benchmarks": [
            {"val": "18 hrs → 12s", "label": {"en": "Monthly invoice extraction", "zh": "月度发票录入工时对比", "ar": "تسريع إدخال الفواتير"}},
            {"val": "99.4%", "label": {"en": "Schema accuracy + flags", "zh": "字段准确率与异常标记", "ar": "دقة المخطط والتنبيهات"}},
            {"val": "Review Flag", "label": {"en": "Never silently drops rows", "zh": "绝不静默丢弃缺字段单", "ar": "لا تجاهل للبيانات الناقصة"}},
        ],
        "challenge": {
            "en": "Wholesale and finance teams re-type 100–500 supplier PDFs every month where mixed MM/DD vs DD-MM dates, multi-page tables, and missing Tax IDs slip past manual checks.",
            "zh": "财务与采购团队每月要手动整理几百份不同模板的供应商 PDF，混杂美式月/日与欧式日/月格式、跨页续行与缺失税号单据极难一眼察觉。",
            "ar": "تواجه الفرق المالية صعوبة في نسخ مئات الفواتير مع اختلاف التواريخ ونقص الأرقام الضريبية.",
        },
        "architecture": {
            "en": "Tokenizes PDF pages via pdfplumber anchors & regex chunking, normalizes 4+ date formats to ISO YYYY-MM-DD, parses final currency totals, isolates [MISSING] anomalies as Review Needed, and writes styled .xlsx + BOM CSV.",
            "zh": "按页与单据锚点分块 → 兼容四种日期格式转标准 ISO → 提取末位净额转数字货币 → 缺项打标 Review Needed → 输出三格式成品。",
            "ar": "تقسيم الصفحات بالمعالم، توحيد التواريخ والأرقام، وسم الحالات الناقصة وتصدير Excel.",
        },
        "result": {
            "en": "Produces reconciled accounting sheets ready for immediate pivot analysis—test your own raw invoice snippets directly inside the studio below.",
            "zh": "一键产出可供会计直接核算的对账工作簿；下方交互工作台支持粘贴任意原始账单文本实时试跑提取。",
            "ar": "تصدير ملفات جاهزة للمحاسبة مع إمكانية تجربة النصوص الخام أدناه.",
        },
        "pipeline_stages": [
            {
                "stage": {"en": "1. Multi-Page Unstructured PDF", "zh": "1. 格式混乱的多页原始 PDF 文本", "ar": "1. نصوص PDF غير المنظمة"},
                "detail": {"en": "Mixed formats: '12/04/2026', 'Dec 05, 2026', '2026/12/06' plus '[MISSING TAX-ID]' markers.", "zh": "同一批 PDF 混用斜杠/英文月份日期，并夹杂缺税号异常单据。", "ar": "تواريخ بصيغ متضاربة مع إشارات نقص الرقم الضريبي."},
                "sample": "[Page 3/5] INVOICE #2026-0843 | Ap** Pa******* Corp | 2026/12/06 | Total Due: $890.50 [MISSING TAX-ID]",
            },
            {
                "stage": {"en": "2. Anchor Match & Date/Audit Rules", "zh": "2. 锚点正则与日期/稽核判断", "ar": "2. استخراج الحقول وقواعد الفحص"},
                "detail": {"en": "Normalizes all date strings -> 2026-12-06, extracts last currency float, and flags missing tax ID.", "zh": "全部日期归一为 2026-12-06，提取总计浮点数值并将缺税号单据标为待复核。", "ar": "توحيد التاريخ إلى ISO ووسم الفاتورة للمراجعة."},
                "sample": "date='2026-12-06' | amount_usd=890.50 | audit_status='Review Needed'",
            },
            {
                "stage": {"en": "3. Color-Coded Excel & JSON", "zh": "3. 绿/黄状态高亮 Excel 与 JSON", "ar": "3. ملف Excel ملون و JSON"},
                "detail": {"en": "Exports frozen header Excel with Verified (green) and Review Needed (amber) highlights.", "zh": "产出首行冻结的工作簿，正常单绿色、异常缺项单琥珀黄高亮，绝不漏单。", "ar": "جدول منسق يميز الفواتير السليمة باللون الأخضر والمراجعة بالأصفر."},
                "sample": "extracted_invoices.xlsx -> Total Reconciled: $5,287.85 (4 Verified, 1 Review Needed)",
            },
        ],
        "params": [
            {"name": "normalize_date()", "default": "%Y-%m-%d", "desc": {"en": "Parses MM/DD/YYYY, MMM DD YYYY, DD-MM-YYYY, and YYYY/MM/DD", "zh": "自动兼容四种欧美亚主流日期写法的解析器", "ar": "توحيد 4 صيغ للتواريخ"}},
            {"name": "number_format", "default": "$#,##0.00", "desc": {"en": "Typed numeric currency formatting in openpyxl", "zh": "Excel 单元格原生数字货币格式", "ar": "تنسيق العملة الرقمية في Excel"}},
        ],
        "safeguards": [
            {"en": "Explicitly surfaces incomplete records as 'Review Needed' rather than discarding failing PDFs silently.", "zh": "缺少必填项的单据绝不丢弃，一律标记为 Review Needed 提示财务复核。", "ar": "توجيه الفواتير الناقصة للمراجعة بدلاً من إسقاطها."},
            {"en": "Takes money_matches[-1] so subtotal lines never overwrite final invoice totals.", "zh": "精确锁定总金额行末位数值，不被前置单价/小计误覆盖。", "ar": "التقاط المجموع النهائي وتجنب الخلط مع المجموع الفرعي."},
        ],
        "schema": [
            {"field": "ref_id / counterparty", "fmt": "Text", "note": {"en": "Invoice/BOL reference & vendor entity", "zh": "发票/运单参考号与供应商实体", "ar": "المرجع والمورد"}},
            {"field": "date", "fmt": "YYYY-MM-DD", "note": {"en": "Uniform ISO 8601 date column", "zh": "标准化 ISO 日期列", "ar": "تاريخ ISO موحد"}},
            {"field": "amount_usd / audit_status", "fmt": "$#,##0.00 / Status", "note": {"en": "Numeric amount + Verified / Review Needed flag", "zh": "数字金额 + 稽核状态高亮列", "ar": "المبلغ وحالة التدقيق"}},
        ],
        "cli_cmd": "python extract_pdfs.py --input raw_invoices.txt\npython -m unittest discover -s tests -v",
        "tests": [
            {"en": "Verifies multi-format date parsing, currency float casting, missing-field flag detection, and Excel/CSV/JSON outputs.", "zh": "验证多日期归一、货币解析、缺失字段告警与三格式导出。", "ar": "اختبار توحيد التواريخ وتنبيهات النقص والتصدير."},
        ],
        "similar_use_cases": [
            {"en": "Supplier PDF invoices, purchase orders & monthly bank statements to QuickBooks/Xero CSV", "zh": "供应商发票、采购单与银行月结单批量提取导入 QuickBooks / Xero", "ar": "تحويل الفواتير وكشوف الحساب إلى QuickBooks"},
            {"en": "Freight forwarder Bills of Lading (BOL), Air Waybills & customs packing lists", "zh": "国际货代提单、空运单与报关装箱单批量提取", "ar": "استخراج بوالص الشحن وقوائم الجمارك"},
            {"en": "Real-estate lease abstracts, utility bills, and lab test certificates to SQL/Excel", "zh": "租约摘要、水电账单与检测报告证书批量入表", "ar": "استخلاص عقود الإيجار وشهادات الفحص"},
        ],
        "code": '''chunks = [c.strip() for c in re.split(r"\\n(?=\\[Page|INVOICE|INV|TXN-|BOL-)|\\n{2,}", raw_text) if c.strip()]
for chunk in chunks:
    id_m = re.search(r"(?:#|TXN-|BOL-)[A-Za-z0-9*-]+", chunk)
    money_matches = re.findall(r"\\$\\s?([\\d,]+(?:\\.\\d{2})?)", chunk)
    flagged = bool(re.search(r"MISSING", chunk, re.IGNORECASE))''',
        "form_config": {
            "outputs": ["Formatted Excel (.xlsx)", "UTF-8-SIG CSV + JSON", "Full Data + Reusable pdfplumber Script"],
            "volume_label": {"en": "PDF Count & Pages per Batch", "zh": "PDF 份数 / 试提页数", "ar": "عدد الملفات والصفحات"},
            "volume_default": "Free 20-row sample preview from 1–2 representative PDFs",
            "specs_label": {"en": "Attach 1–2 Sample PDFs & Target Columns in Email", "zh": "请随邮件附上 1–2 份（可打码）PDF 样例及需要的字段列表", "ar": "أرفق 1-2 ملف PDF والأعمدة المطلوبة في البريد"},
            "specs_default": "Attach 1–2 representative supplier PDFs/statements + target columns (Ref ID, Vendor, ISO Date, Tax, Total).",
        },
    },
]
