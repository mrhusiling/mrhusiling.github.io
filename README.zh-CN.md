[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Raymond Hu — Python 自动化、AI 视觉与数据工程作品集

[![Live Site](https://img.shields.io/badge/在线访问-mrhusiling.github.io-059669?style=for-the-badge)](https://mrhusiling.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-mrhusiling-0B132B?style=for-the-badge&logo=github)](https://github.com/mrhusiling)
[![Contact](https://img.shields.io/badge/联系邮箱-mr.husiling%40gmail.com-0284C7?style=for-the-badge)](mailto:mr.husiling@gmail.com)

> **[mrhusiling.github.io](https://mrhusiling.github.io) 工程案例与项目索引** —— 下方每个项目均同时提供对应的 **网站独立图文详情页** 与 **GitHub 源码仓库** 直达链接。

---

## 案例详情页与 GitHub 仓库索引

| 案例专题 | 类别 | 在线详情页 (`mrhusiling.github.io`) | GitHub 源码仓库 |
| :--- | :--- | :--- | :--- |
| **高可靠跨平台 CDP 浏览器守护循环与并发锁管理器** | 守护进程 | [图文详情页 ↗](https://mrhusiling.github.io/posts/resilient-browser-daemon.html) | [`resilient-browser-daemon`](https://github.com/mrhusiling/resilient-browser-daemon) |
| **三阶段模块化 FFmpeg + TTS 配音视频自动合成与混音引擎** | 视频合成 | [图文详情页 ↗](https://mrhusiling.github.io/posts/ffmpeg-tts-video-assembler.html) | [`ffmpeg-tts-video-assembler`](https://github.com/mrhusiling/ffmpeg-tts-video-assembler) |
| **公开网页增量采集、SHA-256 哈希判重与指数退避入库管线** | 增量同步 | [图文详情页 ↗](https://mrhusiling.github.io/posts/web-crawl-to-api-pipeline.html) | [`web-crawl-to-api-pipeline`](https://github.com/mrhusiling/web-crawl-to-api-pipeline) |
| **Chrome MV3 侧边栏只读 DOM 采集插件与 AES-GCM 密钥保险箱** | 浏览器插件 | [图文详情页 ↗](https://mrhusiling.github.io/posts/chrome-mv3-sidepanel-scraper.html) | [`chrome-mv3-sidepanel-scraper`](https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper) |
| **FastAPI 文档结构化 OCR 接入、四字段去重与合规审计服务** | 后端 API | [图文详情页 ↗](https://mrhusiling.github.io/posts/document-ocr-intake-api.html) | [`document-ocr-intake-api`](https://github.com/mrhusiling/document-ocr-intake-api) |
| **LaTeX / KaTeX / mhchem 令牌隔离归一化与 Unicode 转写引擎** | 可交互公式实验室 | [图文详情页 ↗](https://mrhusiling.github.io/posts/latex-katex-stem-renderer.html) | [`latex-katex-stem-renderer`](https://github.com/mrhusiling/latex-katex-stem-renderer) |
| **取景框逆矩阵精准裁剪与 Vision LLM 结构化提取器** | 取景裁剪 + AI | [图文详情页 ↗](https://mrhusiling.github.io/posts/viewfinder-crop-llm-extractor.html) | [`viewfinder-crop-llm-extractor`](https://github.com/mrhusiling/viewfinder-crop-llm-extractor) |
| **OpenCV 文档与工程配图光照漂白及 box_2d 裁剪实验室** | 可交互 OpenCV 漂白 | [图文详情页 ↗](https://mrhusiling.github.io/posts/document-diagram-whitener-lab.html) | [`document-diagram-whitener-lab`](https://github.com/mrhusiling/document-diagram-whitener-lab) |
| **分页 REST JSON 接口拉取、SQLite 幂等入库与 Excel 同步器** | 接口入库 ETL | [图文详情页 ↗](https://mrhusiling.github.io/posts/api-to-sheets-etl-starter.html) | [`api-to-sheets-etl-starter`](https://github.com/mrhusiling/api-to-sheets-etl-starter) |
| **银行流水与账单自动对账引擎（3 页签输出 + ±3 天到账容差）** | 银行发票对账 | [图文详情页 ↗](https://mrhusiling.github.io/posts/bank-invoice-reconciler.html) | [`bank-invoice-reconciler`](https://github.com/mrhusiling/bank-invoice-reconciler) |
| **跨境电商价格波动、缺货下架监控与差异告警管线** | 价格库存监控 | [图文详情页 ↗](https://mrhusiling.github.io/posts/ecommerce-price-stock-monitor.html) | [`ecommerce-price-stock-monitor`](https://github.com/mrhusiling/ecommerce-price-stock-monitor) |
| **多表 CSV/Excel 合并去重、乱码修复与实时 Diff 实验室** | 可交互清洗台 | [图文详情页 ↗](https://mrhusiling.github.io/posts/excel-csv-merge-cleaner.html) | [`excel-csv-merge-cleaner`](https://github.com/mrhusiling/excel-csv-merge-cleaner) |
| **公开网页目录分页采集、域名去重与 Playwright 实操控制台** | 可交互采集台 | [图文详情页 ↗](https://mrhusiling.github.io/posts/public-web-scraper-starter.html) | [`public-web-scraper-starter`](https://github.com/mrhusiling/public-web-scraper-starter) |
| **多页供应商发票与账单 PDF 提取到成品对账 Excel 工作台** | 可交互 PDF 工作台 | [图文详情页 ↗](https://mrhusiling.github.io/posts/pdf-to-excel-extractor.html) | [`pdf-to-excel-extractor`](https://github.com/mrhusiling/pdf-to-excel-extractor) |

---

## 站点架构与本地更新方式

纯静态 HTML / CSS / 原生 JavaScript 实现，在 `https://` 与本地双击 `file:///` 下均可直接流畅运行：

```text
raymond-hu-portfolio/
├── index.html              # 规整两列案例目录首页（由构建脚本生成）
├── posts/*.html            # 独立双栏深度案例详情页（含灯箱放大与定制表单）
├── blog.css / styles.css   # 逻辑属性排版、RTL 适配及交互工作台样式
├── blog.js / app.js        # 三语切换、邮箱浮层、灯箱控制、表单与在线实验室逻辑
├── catalog_batch_*.py      # 三语案例数据配置（英 / 简中 / 阿语）
├── build_site.py           # 静态站点与三语 README 生成脚本（`python build_site.py`）
└── assets/repos/<slug>/    # 各案例界面截图、动态 GIF 与 MP4 样片
```

新增项目案例时，只需在 `catalog_batch_new.py` 或 `catalog_batch_data.py` 追加配置条目并运行：

```bash
python build_site.py
```

联系邮箱：[mr.husiling@gmail.com](mailto:mr.husiling@gmail.com)
