[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Raymond Hu — Python 自动化、AI 视觉与数据工程作品集

[![Live Site](https://img.shields.io/badge/在线访问-mrhusiling.github.io-059669?style=for-the-badge)](https://mrhusiling.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-mrhusiling-0B132B?style=for-the-badge&logo=github)](https://github.com/mrhusiling)
[![Contact](https://img.shields.io/badge/联系邮箱-mr.husiling%40gmail.com-0284C7?style=for-the-badge)](mailto:mr.husiling@gmail.com)

> **[mrhusiling.github.io](https://mrhusiling.github.io) 工程作品集与案例站源码仓库** —— 采用规整两列首页、独立双栏深度案例页、内嵌浏览器实时交互实验室、原生 `<dialog>` 图片灯箱与 **英文 / 简体中文 / 阿拉伯语（RTL）** 全站切换。

---

## 核心工程能力与案例板块

- **文档提取、对账与表格清洗**
  - 多页 PDF 发票与账单结构化提取（`pdfplumber` + `openpyxl`），详情页内嵌 **PDF 提取工作台**
  - 多表 CSV/Excel 合并去重、UTF-8 BOM 与 ISO 日期归一，内置 **Excel Diff 实验室**
  - 银行流水与发票 3 页签对账引擎（支持 `±3 天` 银行清算时差容差）
  - 分页 REST API 到 SQLite 幂等入库与货币格式 Excel 同步
  - 电商竞品价格波动与缺货快照差异监控
- **公开网页采集与浏览器扩展**
  - 公开目录分页抓取与域名去重，内嵌 **Telemetry 采集控制台**
  - 基于 SHA-256 哈希增量判重与 `429/5xx` 指数退避重试的网页入库管线
  - Chrome Manifest V3 侧边栏 DOM 采集扩展（IndexedDB WebCrypto AES-GCM 密钥保险箱）
- **AI 视觉、OCR 与公式排版**
  - OpenCV 形态学光照除法图纸漂白、`box_2d` 裁剪与内嵌 **实时 Canvas 去阴影滑块**
  - 相机 `FILL_CENTER` 取景框逆矩阵裁剪与 Vision LLM 严格 JSON 提取
  - 数学字母豆腐块修复、AST Token 隔离 KaTeX/`mhchem` 归一化与 **在线公式调试区**
- **后端服务、音视频流水线与守护进程**
  - FastAPI 文档 OCR 入库服务（ISO 7064 Mod 11-2 校验、CIDR/Bearer 鉴权与四字段去重）
  - 模块化三阶段 FFmpeg + TTS 配音视频合成（`zoompan`、三轨 `amix`、`.srt` 与可播放 MP4 样片）
  - 跨平台高可靠 Chromium CDP 守护监督循环（`/json/version` 探活、互斥锁与 `.daemon.stop` 安全退出）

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
├── build_site.py           # 静态站点生成脚本（执行 `python build_site.py`）
└── assets/repos/<slug>/    # 各案例界面截图、动态 GIF 与 MP4 样片
```

新增项目案例时，只需在 `catalog_batch_new.py` 或 `catalog_batch_data.py` 追加配置条目并运行：

```bash
python build_site.py
```

联系邮箱：[mr.husiling@gmail.com](mailto:mr.husiling@gmail.com)
