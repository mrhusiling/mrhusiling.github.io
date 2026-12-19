[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Raymond Hu — Python Automation, AI Vision & Data Engineering

[![Live Site](https://img.shields.io/badge/Live_Portfolio-mrhusiling.github.io-059669?style=for-the-badge)](https://mrhusiling.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-mrhusiling-0B132B?style=for-the-badge&logo=github)](https://github.com/mrhusiling)
[![Contact](https://img.shields.io/badge/Email-mr.husiling%40gmail.com-0284C7?style=for-the-badge)](mailto:mr.husiling@gmail.com)

> **Interactive case study hub at [mrhusiling.github.io](https://mrhusiling.github.io)** — every project below links directly to its standalone detail page (architecture, screenshots/GIFs, live playgrounds, and request form) as well as its GitHub repository.

---

## Case Studies & Repository Index

| Case Study | Area | Live Page (`mrhusiling.github.io`) | Source Repo |
| :--- | :--- | :--- | :--- |
| **Resilient Cross-Platform CDP Browser Daemon & Lock Supervisor** | CDP Supervisor | [Case Study ↗](https://mrhusiling.github.io/posts/resilient-browser-daemon.html) | [`resilient-browser-daemon`](https://github.com/mrhusiling/resilient-browser-daemon) |
| **Modular 3-Stage FFmpeg + TTS Video Assembler & Multi-Track Mixer** | MP4 Pipeline | [Case Study ↗](https://mrhusiling.github.io/posts/ffmpeg-tts-video-assembler.html) | [`ffmpeg-tts-video-assembler`](https://github.com/mrhusiling/ffmpeg-tts-video-assembler) |
| **Public HTML Crawl, SHA-256 Change Detection & Backoff API Sync** | Crawl → API | [Case Study ↗](https://mrhusiling.github.io/posts/web-crawl-to-api-pipeline.html) | [`web-crawl-to-api-pipeline`](https://github.com/mrhusiling/web-crawl-to-api-pipeline) |
| **Chrome Manifest V3 Side-Panel DOM Scraper & AES-GCM Vault** | Chrome MV3 | [Case Study ↗](https://mrhusiling.github.io/posts/chrome-mv3-sidepanel-scraper.html) | [`chrome-mv3-sidepanel-scraper`](https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper) |
| **FastAPI Structured Document OCR Intake, Dedup & Audit Service** | FastAPI OCR | [Case Study ↗](https://mrhusiling.github.io/posts/document-ocr-intake-api.html) | [`document-ocr-intake-api`](https://github.com/mrhusiling/document-ocr-intake-api) |
| **AST Token-Isolated LaTeX, KaTeX & mhchem Normalizer** | Interactive STEM Lab | [Case Study ↗](https://mrhusiling.github.io/posts/latex-katex-stem-renderer.html) | [`latex-katex-stem-renderer`](https://github.com/mrhusiling/latex-katex-stem-renderer) |
| **FILL_CENTER Camera Viewfinder Inverse Crop & Vision LLM Extractor** | Camera & LLM | [Case Study ↗](https://mrhusiling.github.io/posts/viewfinder-crop-llm-extractor.html) | [`viewfinder-crop-llm-extractor`](https://github.com/mrhusiling/viewfinder-crop-llm-extractor) |
| **OpenCV Illumination-Division Diagram Whitener & box_2d Cropper** | Interactive OpenCV Lab | [Case Study ↗](https://mrhusiling.github.io/posts/document-diagram-whitener-lab.html) | [`document-diagram-whitener-lab`](https://github.com/mrhusiling/document-diagram-whitener-lab) |
| **Paginated REST API to SQLite Upsert & Excel Sync Pipeline** | API → Excel ETL | [Case Study ↗](https://mrhusiling.github.io/posts/api-to-sheets-etl-starter.html) | [`api-to-sheets-etl-starter`](https://github.com/mrhusiling/api-to-sheets-etl-starter) |
| **3-Tab Bank Statement & Invoice Reconciler (±3 Day Settlement Window)** | 3-Tab Reconciler | [Case Study ↗](https://mrhusiling.github.io/posts/bank-invoice-reconciler.html) | [`bank-invoice-reconciler`](https://github.com/mrhusiling/bank-invoice-reconciler) |
| **E-Commerce Competitor Price Drop & Stockout Snapshot Monitor** | Price & Stock | [Case Study ↗](https://mrhusiling.github.io/posts/ecommerce-price-stock-monitor.html) | [`ecommerce-price-stock-monitor`](https://github.com/mrhusiling/ecommerce-price-stock-monitor) |
| **Multi-CSV/Excel Merger, Encoding Fixer & Live Diff Workbench** | Interactive Excel Lab | [Case Study ↗](https://mrhusiling.github.io/posts/excel-csv-merge-cleaner.html) | [`excel-csv-merge-cleaner`](https://github.com/mrhusiling/excel-csv-merge-cleaner) |
| **Public Web Directory Scraper & Domain-Deduplicated Excel Pipeline** | Interactive Scraper IDE | [Case Study ↗](https://mrhusiling.github.io/posts/public-web-scraper-starter.html) | [`public-web-scraper-starter`](https://github.com/mrhusiling/public-web-scraper-starter) |
| **Multi-Page PDF Invoice & Statement Extractor to Reconciled Excel** | Interactive PDF Studio | [Case Study ↗](https://mrhusiling.github.io/posts/pdf-to-excel-extractor.html) | [`pdf-to-excel-extractor`](https://github.com/mrhusiling/pdf-to-excel-extractor) |

---

## Site Architecture & Regeneration

Pure static HTML, CSS, and vanilla JavaScript — runs identically over `https://` and local `file:///`:

```text
raymond-hu-portfolio/
├── index.html              # Responsive 2-column showcase index (generated)
├── posts/*.html            # Standalone two-column case study pages with lightbox zoom
├── blog.css / styles.css   # Logical CSS layout, RTL rules & interactive workbench themes
├── blog.js / app.js        # Trilingual i18n, email popover, lightbox, inquiry forms & live labs
├── catalog_batch_*.py      # Case study catalog definitions (EN / 中文 / العربية)
├── build_site.py           # Static site & README generator (`python build_site.py`)
└── assets/repos/<slug>/    # Per-project PNG previews, animated GIFs & MP4 samples
```

To add a new case study, append its entry to `catalog_batch_new.py` or `catalog_batch_data.py` and run:

```bash
python build_site.py
```

Direct inquiries: [mr.husiling@gmail.com](mailto:mr.husiling@gmail.com)
