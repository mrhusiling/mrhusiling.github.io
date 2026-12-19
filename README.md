[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Raymond Hu — Python Automation, AI Vision & Data Engineering

[![Live Site](https://img.shields.io/badge/Live_Portfolio-mrhusiling.github.io-059669?style=for-the-badge)](https://mrhusiling.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-mrhusiling-0B132B?style=for-the-badge&logo=github)](https://github.com/mrhusiling)
[![Contact](https://img.shields.io/badge/Email-mr.husiling%40gmail.com-0284C7?style=for-the-badge)](mailto:mr.husiling@gmail.com)

> **Interactive engineering portfolio and case study hub for [mrhusiling.github.io](https://mrhusiling.github.io)** — featuring a two-column showcase grid, standalone two-column project walkthroughs, embedded browser playgrounds, and trilingual **English / 简体中文 / العربية (RTL)** switching.

---

## Featured Engineering Areas & Case Pages

- **Data Extraction, Reconciliation & Cleaning**
  - Multi-page PDF invoice & statement extraction (`pdfplumber`, `openpyxl`) with embedded **PDF Extraction Studio**
  - Multi-file CSV/Excel merger, UTF-8 BOM fixer, ISO date normalizer & live **Excel Diff Lab**
  - 3-tab bank statement & invoice reconciler (`±3 day` settlement window)
  - Paginated REST API to SQLite upsert & styled Excel ETL
  - E-commerce competitor price drop & stockout snapshot monitor
- **Public Web & Browser Extension Automation**
  - Public directory scraper with domain deduplication & embedded **Telemetry Scraper IDE**
  - Incremental HTML crawler with SHA-256 SQLite diffing & `429`/`5xx` exponential backoff sync
  - Chrome Manifest V3 Side-Panel DOM scraper with IndexedDB WebCrypto AES-GCM vault
- **AI Vision, OCR & STEM Formatting**
  - OpenCV illumination-division diagram whitener (`#FFFFFF` print output), Vision `box_2d` parser & live **Canvas Whitener Lab**
  - `FILL_CENTER` camera viewfinder inverse-matrix crop & Vision LLM JSON extractor
  - Unicode math-alphanumeric tofu fixer, AST token-isolated LaTeX/`mhchem` normalizer & live **KaTeX Playground**
- **Backend APIs, Media Pipelines & Unattended Daemons**
  - FastAPI document OCR intake service with ISO 7064 Mod 11-2 validation, CIDR/Bearer auth & 4-field dedup
  - Modular 3-stage FFmpeg + TTS video assembler (`zoompan`, 3-layer `amix`, `.srt`, `+faststart` MP4 sample)
  - Resilient cross-platform Chromium CDP daemon with `/json/version` health probe & `.daemon.stop` sentinel

---

## Site Architecture & Local Regeneration

Pure static HTML, CSS, and vanilla JavaScript — works identically over `https://` and local `file:///` with zero build bundlers:

```text
raymond-hu-portfolio/
├── index.html              # Responsive 2-column showcase index (generated)
├── posts/*.html            # Standalone two-column case study pages with lightbox zoom
├── blog.css / styles.css   # Logical CSS layout, RTL rules & interactive workbench themes
├── blog.js / app.js        # Trilingual i18n, email popover, lightbox, inquiry forms & live labs
├── catalog_batch_*.py      # Case study catalog definitions (EN / 中文 / العربية)
├── build_site.py           # Static site generator (`python build_site.py`)
└── assets/repos/<slug>/    # Per-project PNG previews, animated GIFs & MP4 samples
```

To add a new case study, append an entry to `catalog_batch_new.py` or `catalog_batch_data.py` and regenerate:

```bash
python build_site.py
```

Direct inquiries: [mr.husiling@gmail.com](mailto:mr.husiling@gmail.com)
