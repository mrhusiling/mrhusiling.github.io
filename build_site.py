"""Static site generator for Raymond Hu's Trilingual Portfolio (2-column index + 14 deep case pages).

Run:
    python build_site.py
"""

from __future__ import annotations

import html
import json
from pathlib import Path

from posts_catalog import POSTS

ROOT = Path(__file__).resolve().parent
EMAIL = "mr.husiling@gmail.com"
WORKBENCHES = json.loads((ROOT / "partials" / "workbenches.json").read_text(encoding="utf-8"))


def _esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def _trilingual(t_dict: dict[str, str], tag: str = "span", cls: str = "") -> str:
    cls_attr = f' class="{cls}"' if cls else ""
    return (
        f'<{tag}{cls_attr} '
        f'data-t-en="{_esc(t_dict["en"])}" '
        f'data-t-zh="{_esc(t_dict["zh"])}" '
        f'data-t-ar="{_esc(t_dict["ar"])}">{_esc(t_dict["en"])}</{tag}>'
    )


def render_header(prefix: str = "") -> str:
    home_href = f"{prefix}index.html"
    return f"""  <header class="site-header" id="blog-header">
    <div class="blog-header-inner">
      <a class="site-logo" href="{home_href}" data-post-link aria-label="Raymond Hu home">
        <span class="logo-mark" aria-hidden="true">RH</span>
        <span class="logo-text">
          <span class="logo-name">Raymond Hu</span>
          <span class="logo-role">Python Automation &amp; Vision</span>
        </span>
      </a>

      <nav class="header-controls" aria-label="Primary">
        <a href="{home_href}" class="nav-home-link" data-post-link data-i18n="nav_home">Home</a>

        <div class="lang-switch" role="group" aria-label="Language switcher">
          <button type="button" class="lang-btn" data-lang-btn="en" aria-pressed="true">EN</button>
          <button type="button" class="lang-btn" data-lang-btn="zh" aria-pressed="false">中文</button>
          <button type="button" class="lang-btn" data-lang-btn="ar" aria-pressed="false">العربية</button>
        </div>

        <button type="button" class="email-trigger-btn" popovertarget="header-email-popover">
          <span aria-hidden="true">✉</span>
          <span>{EMAIL}</span>
        </button>

        <div id="header-email-popover" popover="auto">
          <div class="email-pop-stack">
            <span class="email-pop-title" data-i18n="pop_title">Direct Contact — Raymond Hu</span>
            <a class="email-pop-action email-pop-action--primary" href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={EMAIL}&amp;su=Automation%20Project%20Inquiry" target="_blank" rel="noopener noreferrer">
              <span data-i18n="pop_gmail">Open in Gmail Web</span><span>↗</span>
            </a>
            <a class="email-pop-action" href="mailto:{EMAIL}?subject=Automation%20Project%20Inquiry">
              <span data-i18n="pop_mailto">Open Default Mail App</span><span>↗</span>
            </a>
            <button type="button" class="email-pop-action" id="pop-copy-email">
              <span data-i18n="pop_copy">Copy Email Address</span><span>⧉</span>
            </button>
          </div>
        </div>
      </nav>
    </div>
  </header>"""


def render_footer() -> str:
    return f"""  <footer class="blog-footer">
    <div class="blog-footer-inner">
      <div><strong>Raymond Hu</strong> • Python Automation, AI Vision &amp; Data Engineering</div>
      <div>
        <a href="mailto:{EMAIL}">{EMAIL}</a> ·
        <a href="https://github.com/mrhusiling" target="_blank" rel="noopener noreferrer">github.com/mrhusiling ↗</a>
      </div>
    </div>
  </footer>"""


def render_index_html() -> str:
    cards_html = []
    for post in POSTS:
        slug = post["slug"]
        is_sample = post["form_mode"] == "free_sample"
        mode_badge = (
            '<span class="badge-pill badge-sample" data-t-en="Free Sample" data-t-zh="免费试样" data-t-ar="عينة مجانية">Free Sample</span>'
            if is_sample
            else '<span class="badge-pill badge-quote" data-t-en="Scope &amp; Quote" data-t-zh="需求评估报价" data-t-ar="تقييم وعرض سعر">Scope &amp; Quote</span>'
        )
        lab_badge = ""
        if post.get("interactive_lab") or post.get("has_video"):
            txt = "Video + Pipeline" if post.get("has_video") else "Interactive Lab"
            zh_txt = "含 MP4 演示" if post.get("has_video") else "内置交互体验"
            ar_txt = "يتضمن فيديو MP4" if post.get("has_video") else "مختبر تفاعلي"
            lab_badge = f'<span class="badge-pill badge-interactive" data-t-en="{txt}" data-t-zh="{zh_txt}" data-t-ar="{ar_txt}">{txt}</span>'

        cat_pill = _trilingual(post["badge"], tag="span", cls="badge-pill")
        cat_pill = cat_pill.replace('class="badge-pill"', 'class="badge-pill" style="background:#F1F5F9;color:#334155;"')
        stack_html = "".join(f'<span class="stack-tag">{_esc(s)}</span>' for s in post["stack"][:4])
        post_href = f"./posts/{slug}.html"

        cards_html.append(f"""        <article class="case-card-item" data-cat="{post["category"]}">
          <a class="card-thumb-link" href="{post_href}" data-post-link>
            <img src="assets/repos/{slug}/preview.png" alt="{_esc(post["title"]["en"])}" loading="lazy" width="1280" height="820">
          </a>
          <div class="card-body">
            <div class="card-badges">
              {cat_pill}
              {mode_badge}
              {lab_badge}
            </div>
            <h2><a href="{post_href}" data-post-link>{_trilingual(post["title"])}</a></h2>
            {_trilingual(post["excerpt"], tag="p", cls="card-excerpt")}
            <div class="card-stack">{stack_html}</div>
            <div class="card-footer">
              <a class="read-more-link" href="{post_href}" data-post-link data-i18n="read_more">Explore Case Study →</a>
              <a class="repo-mini-link" href="{post["repo_url"]}" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
            </div>
          </div>
        </article>""")

    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Raymond Hu | Python Automation, AI Vision &amp; Data Engineering</title>
  <meta name="description" content="Production Python automation case studies, real UI walkthroughs, and open-source starters by Raymond Hu.">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%230B132B'/%3E%3Cpath d='M16 46V18h14c6.5 0 10.5 3.4 10.5 8.8 0 4-2.2 6.8-5.8 8L42 46h-7.2l-6.2-10H22v10h-6zm6-15h7.2c3 0 4.8-1.4 4.8-3.9s-1.8-3.8-4.8-3.8H22V31z' fill='%2334D399'/%3E%3Ccircle cx='49' cy='43' r='5' fill='%2338BDF8'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="blog.css">
  <script defer src="blog.js"></script>
</head>
<body>
{render_header("")}

  <main>
    <section class="blog-hero">
      <div class="blog-hero-inner">
        <h1 class="hero-main-title" data-i18n="hero_title">PYTHON AUTOMATION, AI VISION &amp; DATA ENGINEERING</h1>
        <p class="hero-sub-lead" data-i18n="hero_sub">Production Automation Case Studies, Real UI Walkthroughs &amp; Open-Source Starters</p>
        <div class="blog-hero-meta">
          <span class="meta-chip" data-i18n="chip_ci">Tested Repositories • CI Passing</span>
          <a class="meta-chip" href="https://github.com/mrhusiling" target="_blank" rel="noopener noreferrer">github.com/mrhusiling ↗</a>
        </div>
      </div>
    </section>

    <section class="feed-section" aria-label="Case study catalog">
      <div class="feed-toolbar">
        <div class="filter-pills" role="group" aria-label="Filter case studies">
          <button type="button" class="cat-pill" data-cat-filter="all" aria-pressed="true" data-i18n="cat_all">All Cases</button>
          <button type="button" class="cat-pill" data-cat-filter="data_scraping" aria-pressed="false" data-i18n="cat_data">Data, PDF &amp; Scraping</button>
          <button type="button" class="cat-pill" data-cat-filter="vision_stem" aria-pressed="false" data-i18n="cat_vision">Vision, OCR &amp; STEM</button>
          <button type="button" class="cat-pill" data-cat-filter="infra_media" aria-pressed="false" data-i18n="cat_infra">API, Media &amp; Daemon</button>
        </div>
      </div>

      <div class="cards-grid" id="cards-grid">
{chr(10).join(cards_html)}
      </div>
    </section>
  </main>

{render_footer()}
</body>
</html>
"""


def render_embedded_lab(post: dict) -> str:
    lab = post.get("interactive_lab")
    if not lab:
        return ""
    if lab == "pdf":
        return f'<section class="post-section"><h2 class="post-section-title" data-i18n="sec_lab">Interactive Browser Playground</h2>{WORKBENCHES["demo-pdf"]}</section>'
    if lab == "scraper":
        return f'<section class="post-section"><h2 class="post-section-title" data-i18n="sec_lab">Interactive Browser Playground</h2>{WORKBENCHES["demo-scraper"]}</section>'
    if lab == "excel":
        return f'<section class="post-section"><h2 class="post-section-title" data-i18n="sec_lab">Interactive Browser Playground</h2>{WORKBENCHES["demo-excel"]}</section>'
    if lab == "whitener":
        return """<section class="post-section">
          <h2 class="post-section-title" data-i18n="sec_lab">Interactive Browser Playground</h2>
          <div class="mini-lab-panel">
            <div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center;">
              <label style="font-size:0.85rem;">Upload Diagram <input id="mini-whitener-file" type="file" accept="image/*" /></label>
              <label style="font-size:0.85rem;">White Point (<span id="mini-wp-val">205</span>) <input id="mini-wp" type="range" min="145" max="245" value="205" /></label>
              <label style="font-size:0.85rem;">Contrast (<span id="mini-ct-val">1.35</span>) <input id="mini-ct" type="range" min="1.0" max="2.4" step="0.05" value="1.35" /></label>
            </div>
            <div class="mini-lab-grid">
              <div><div style="font-size:0.78rem;color:#94A3B8;margin-bottom:6px;">BEFORE (SHADOWED SCAN)</div><canvas id="mini-whitener-before" width="520" height="320"></canvas></div>
              <div><div style="font-size:0.78rem;color:#6EE7B7;margin-bottom:6px;">AFTER (#FFFFFF PRINTABLE)</div><canvas id="mini-whitener-after" width="520" height="320"></canvas></div>
            </div>
          </div>
        </section>"""
    if lab == "katex":
        return """<section class="post-section">
          <h2 class="post-section-title" data-i18n="sec_lab">Interactive Browser Playground</h2>
          <div class="mini-lab-panel">
            <div class="mini-lab-grid">
              <div>
                <div style="font-size:0.78rem;color:#94A3B8;margin-bottom:6px;">RAW MESSY OCR / LATEX INPUT (EDIT LIVE)</div>
                <textarea id="mini-katex-raw">Roots of 𝑥^2 - 5𝑥 + 6 = 0 when $a < b$
\\ce{2H2 + O2 -> 2H2O} at 25° | △ABC with AB ⊥ CD</textarea>
              </div>
              <div style="display:flex;flex-direction:column;gap:10px;">
                <div><div style="font-size:0.78rem;color:#DDD6FE;margin-bottom:4px;">TOKEN-ISOLATED KATEX OUTPUT</div><pre id="mini-katex-safe" style="background:#020617;padding:10px;border-radius:8px;white-space:pre-wrap;font-size:0.82rem;margin:0;"></pre></div>
                <div><div style="font-size:0.78rem;color:#34D399;margin-bottom:4px;">EXCEL PLAIN UNICODE EXPORT</div><pre id="mini-katex-unicode" style="background:#020617;padding:10px;border-radius:8px;white-space:pre-wrap;font-size:0.82rem;margin:0;"></pre></div>
              </div>
            </div>
          </div>
        </section>"""
    return ""


def render_bottom_form(post: dict) -> tuple[str, str]:
    mode = post["form_mode"]
    is_sample = mode == "free_sample"
    sec_cls = "bottom-inquiry-section--sample" if is_sample else "bottom-inquiry-section--quote"
    title_key = "form_title_sample" if is_sample else "form_title_quote"
    sub_key = "form_sub_sample" if is_sample else "form_sub_quote"
    attach_key = "form_attach_sample" if is_sample else "form_attach_quote"
    jump_key = "side_jump_sample" if is_sample else "side_jump_quote"
    cfg = post["form_config"]
    options_html = "".join(f'<option value="{_esc(o)}">{_esc(o)}</option>' for o in cfg["outputs"])

    html_block = f"""    <section class="bottom-inquiry-section {sec_cls}" id="inquiry-box">
      <h2 data-i18n="{title_key}">{"Request a Free Sample Preview" if is_sample else "Project Scope Assessment & Quote"}</h2>
      <p style="color:var(--ink-secondary);margin-top:6px;" data-i18n="{sub_key}"></p>

      <div class="attachment-notice" data-i18n="{attach_key}"></div>

      <form id="inquiry-form" data-form-mode="{mode}" data-project-title="{_esc(post["title"]["en"])}">
        <div class="inquiry-grid">
          <label class="inquiry-field">
            <span data-i18n="lbl_output">Preferred Deliverable Format</span>
            <select id="inq-output">{options_html}</select>
          </label>
          <label class="inquiry-field">
            {_trilingual(cfg["volume_label"])}
            <input id="inq-volume" type="text" value="{_esc(cfg["volume_default"])}" />
          </label>
          <label class="inquiry-field">
            <span data-i18n="lbl_email">Your Reply Email (Optional)</span>
            <input id="inq-reply" type="email" placeholder="name@company.com" />
          </label>
        </div>

        <label class="inquiry-field" style="margin-bottom:14px;">
          {_trilingual(cfg["specs_label"])}
          <textarea id="inq-specs" rows="3">{_esc(cfg["specs_default"])}</textarea>
        </label>

        <label class="inquiry-field">
          <span data-i18n="lbl_preview">Ready-to-Send Email Body (To: {EMAIL})</span>
          <textarea id="inq-preview" rows="6" readonly style="background:#F8FAFC;font-family:var(--font-mono);font-size:0.84rem;"></textarea>
        </label>

        <div class="inquiry-actions">
          <a id="inq-gmail-btn" class="btn-gmail" href="#" target="_blank" rel="noopener noreferrer" data-i18n="btn_gmail">Send via Gmail Web ↗</a>
          <a id="inq-mailto-btn" class="btn-mailto" href="#" data-i18n="btn_mailto">Open Mail App (mailto:) ↗</a>
          <button id="inq-copy-btn" type="button" class="btn-copy-brief" data-i18n="btn_copy">Copy Brief &amp; Email</button>
        </div>
        <p id="inq-status" style="margin-top:8px;font-size:0.85rem;font-weight:700;color:var(--brand-emerald);" role="status" aria-live="polite"></p>
      </form>
    </section>"""
    return html_block, jump_key


def render_post_html(post: dict) -> str:
    slug = post["slug"]
    is_sample = post["form_mode"] == "free_sample"
    mode_badge = (
        '<span class="badge-pill badge-sample" data-t-en="Free Sample Eligible" data-t-zh="支持免费试样" data-t-ar="متاح لعينة مجانية">Free Sample Eligible</span>'
        if is_sample
        else '<span class="badge-pill badge-quote" data-t-en="Custom Scope &amp; Quote" data-t-zh="按需评估报价" data-t-ar="تقييم وعرض سعر">Custom Scope &amp; Quote</span>'
    )
    badge_cat = _trilingual(post["badge"], tag="span", cls="badge-pill").replace('class="badge-pill"', 'class="badge-pill" style="background:#F1F5F9;color:#334155;"')
    stack_html = "".join(f'<span class="stack-tag">{_esc(s)}</span>' for s in post["stack"])

    benchmarks_html = "".join(
        f'<div class="benchmark-tile"><div class="benchmark-val">{_esc(b["val"])}</div>{_trilingual(b["label"], tag="div", cls="benchmark-label")}</div>'
        for b in post["benchmarks"]
    )

    stages_html = "".join(
        f'<div class="stage-card">{_trilingual(st["stage"], tag="h3")}{_trilingual(st["detail"], tag="p")}<pre class="stage-sample">{_esc(st["sample"])}</pre></div>'
        for st in post["pipeline_stages"]
    )

    params_rows = "".join(
        f'<tr><td class="spec-code-cell">{_esc(pm["name"])}</td><td class="spec-code-cell">{_esc(pm["default"])}</td><td>{_trilingual(pm["desc"])}</td></tr>'
        for pm in post["params"]
    )

    schema_rows = "".join(
        f'<tr><td class="spec-code-cell">{_esc(sc["field"])}</td><td class="spec-code-cell">{_esc(sc["fmt"])}</td><td>{_trilingual(sc["note"])}</td></tr>'
        for sc in post["schema"]
    )

    safeguards_html = "".join(_trilingual(sg, tag="div", cls="info-tile") for sg in post["safeguards"])
    tests_html = "".join(_trilingual(ts, tag="div", cls="info-tile") for ts in post["tests"])
    usecases_html = "".join(_trilingual(uc, tag="div", cls="info-tile info-tile--usecase") for uc in post["similar_use_cases"])

    video_html = (
        f'<div class="video-embed-box"><video controls playsinline muted preload="metadata" poster="../assets/repos/{slug}/preview.png"><source src="../assets/repos/{slug}/demo_clip.mp4" type="video/mp4">Your browser does not support HTML5 video.</video></div>'
        if post.get("has_video")
        else ""
    )

    embedded_lab = render_embedded_lab(post)
    bottom_form_html, jump_key = render_bottom_form(post)
    needs_app_js = post.get("interactive_lab") in ("pdf", "scraper", "excel")
    app_script_tag = '<script defer src="../app.js"></script>\n  ' if needs_app_js else ""

    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{_esc(post["title"]["en"])} | Raymond Hu</title>
  <meta name="description" content="{_esc(post["excerpt"]["en"])}">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%230B132B'/%3E%3Cpath d='M16 46V18h14c6.5 0 10.5 3.4 10.5 8.8 0 4-2.2 6.8-5.8 8L42 46h-7.2l-6.2-10H22v10h-6zm6-15h7.2c3 0 4.8-1.4 4.8-3.9s-1.8-3.8-4.8-3.8H22V31z' fill='%2334D399'/%3E%3Ccircle cx='49' cy='43' r='5' fill='%2338BDF8'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="../blog.css">
  {app_script_tag}<script defer src="../blog.js"></script>
</head>
<body>
{render_header("../")}

  <main class="post-shell">
    <a class="post-breadcrumb" href="../index.html" data-post-link data-i18n="back_home">← Back to All Case Studies</a>

    <div class="post-layout">
      <div class="post-main">
        <article class="post-article">
          <div class="post-title-area">
            <div class="card-badges">{badge_cat} {mode_badge}</div>
            {_trilingual(post["title"], tag="h1")}
            {_trilingual(post["excerpt"], tag="p", cls="post-lead")}
            <div class="benchmarks-strip">{benchmarks_html}</div>
          </div>

          <section class="post-section">
            <h2 class="post-section-title" data-i18n="sec_problem">1. Original Challenge &amp; Interface Overview</h2>
            {_trilingual(post["challenge"], tag="p")}
            <figure class="zoom-figure">
              <button type="button" class="zoom-trigger" data-zoom-src="../assets/repos/{slug}/preview.png" data-zoom-alt="{_esc(post["title"]["en"])} — Interface Overview">
                <img src="../assets/repos/{slug}/preview.png" alt="{_esc(post["title"]["en"])} preview">
                <span class="zoom-hint-badge" data-i18n="zoom_hint">Click to Zoom</span>
              </button>
              <figcaption class="zoom-caption" data-i18n="cap_preview">Interface Overview — Click image to enlarge</figcaption>
            </figure>
          </section>

          <section class="post-section">
            <h2 class="post-section-title" data-i18n="sec_stages">2. End-to-End Transformation Walkthrough (Input → Processing → Deliverable)</h2>
            <div class="stages-grid">{stages_html}</div>
            <h3 style="font-size:1rem;margin-top:8px;" data-i18n="sec_arch">Technical Architecture &amp; Configuration Parameters</h3>
            {_trilingual(post["architecture"], tag="p")}
            <div class="spec-table-wrap">
              <table class="spec-table">
                <thead><tr><th data-i18n="th_param">Parameter</th><th data-i18n="th_default">Default</th><th data-i18n="th_purpose">Role in Pipeline</th></tr></thead>
                <tbody>{params_rows}</tbody>
              </table>
            </div>
          </section>

          <section class="post-section">
            <h2 class="post-section-title" data-i18n="sec_demo">3. Live Execution Walkthrough</h2>
            {_trilingual(post["result"], tag="p")}
            <figure class="zoom-figure">
              <button type="button" class="zoom-trigger" data-zoom-src="../assets/repos/{slug}/demo.gif" data-zoom-alt="{_esc(post["title"]["en"])} — Animated Execution Walkthrough">
                <img src="../assets/repos/{slug}/demo.gif" alt="{_esc(post["title"]["en"])} animated walkthrough" loading="lazy">
                <span class="zoom-hint-badge" data-i18n="zoom_hint">Click to Zoom</span>
              </button>
              <figcaption class="zoom-caption" data-i18n="cap_gif">Step-by-Step Pipeline Execution — Click animation to enlarge</figcaption>
            </figure>
            {video_html}
          </section>

          <section class="post-section">
            <h2 class="post-section-title" data-i18n="sec_contract">4. Deliverable Schema &amp; Production Safeguards</h2>
            <div class="spec-table-wrap">
              <table class="spec-table">
                <thead><tr><th data-i18n="th_field">Output Field / File</th><th data-i18n="th_fmt">Format / Type</th><th data-i18n="th_note">Specification</th></tr></thead>
                <tbody>{schema_rows}</tbody>
              </table>
            </div>
            <h3 style="font-size:1rem;margin-top:6px;" data-i18n="sub_safeguards">Production Edge Cases Handled</h3>
            <div class="bullet-grid">{safeguards_html}</div>
          </section>

          <section class="post-section">
            <h2 class="post-section-title" data-i18n="sec_code">5. Core Implementation &amp; Automated Verification</h2>
            <div class="post-code-wrap">
              <div class="code-head-bar">
                <span>{_esc(slug)} — Core Logic</span>
                <button type="button" class="code-copy-btn" id="code-copy-btn">Copy Code</button>
              </div>
              <pre><code id="core-code-block">{_esc(post["code"])}</code></pre>
            </div>
            <pre class="cli-box">{_esc(post["cli_cmd"])}</pre>
            <h3 style="font-size:1rem;" data-i18n="sub_tests">Automated Test Coverage</h3>
            <div class="bullet-grid">{tests_html}</div>
          </section>

          {embedded_lab}

          <section class="post-section">
            <h2 class="post-section-title" data-i18n="sec_usecases">6. Extensible Use Cases Built on This Architecture</h2>
            <div class="bullet-grid">{usecases_html}</div>
          </section>
        </article>

        {bottom_form_html}
      </div>

      <aside class="post-sidebar" aria-label="Repository details and GitHub link">
        <div class="sidebar-card sidebar-card--dark">
          <p style="font-size:0.78rem;letter-spacing:0.06em;text-transform:uppercase;color:#94A3B8;font-weight:800;" data-i18n="side_github">Source Repository &amp; CI</p>
          <h2 style="font-size:1.05rem;font-family:var(--font-mono);color:#FFFFFF;">{_esc(slug)}</h2>
          <p style="font-size:0.86rem;color:#34D399;font-weight:700;" data-i18n="side_ci">✓ GitHub Actions CI: Passing</p>
          <a class="sidebar-repo-btn" href="{post["repo_url"]}" target="_blank" rel="noopener noreferrer" data-i18n="side_view_gh">View Repository on GitHub ↗</a>
          <a class="sidebar-jump-btn" href="#inquiry-box" data-i18n="{jump_key}">{"Request Free Sample ↓" if is_sample else "Request Scope & Quote ↓"}</a>
        </div>

        <div class="sidebar-card">
          <h3 style="font-size:0.94rem;">Tech Stack</h3>
          <div class="card-stack">{stack_html}</div>
          <h3 style="font-size:0.94rem;margin-top:8px;" data-i18n="side_deliverables">What You Receive</h3>
          <ul class="deliverables-list">
            <li data-i18n="deliv_1">• Documented Python / JS source code</li>
            <li data-i18n="deliv_2">• Automated unit test suite &amp; CLI runner</li>
            <li data-i18n="deliv_3">• Formatted Excel (.xlsx), CSV or JSON outputs</li>
            <li data-i18n="deliv_4">• Setup instructions &amp; async support</li>
          </ul>
          <p style="font-size:0.85rem;color:var(--ink-secondary);margin-top:6px;">Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
      </aside>
    </div>
  </main>

  <dialog id="img-lightbox" aria-label="Image zoom lightbox">
    <div class="lightbox-head">
      <span id="lightbox-caption" style="font-size:0.9rem;font-weight:700;"></span>
      <button type="button" id="lightbox-close" class="lightbox-close">✕</button>
    </div>
    <img id="lightbox-img" class="lightbox-img" alt="" />
  </dialog>

{render_footer()}
</body>
</html>
"""


def _render_readme_table(lang: str) -> str:
    if lang == "zh":
        header = "| 案例专题 | 类别 | 在线详情页 (`mrhusiling.github.io`) | GitHub 源码仓库 |\n| :--- | :--- | :--- | :--- |"
        case_btn, repo_btn = "图文详情页 ↗", "GitHub 仓库 ↗"
    elif lang == "ar":
        header = "| المشروع | الفئة | صفحة الدراسة التفصيلية | مستودع GitHub |\n| :--- | :--- | :--- | :--- |"
        case_btn, repo_btn = "صفحة التفاصيل ↗", "مستودع GitHub ↗"
    else:
        header = "| Case Study | Area | Live Page (`mrhusiling.github.io`) | Source Repo |\n| :--- | :--- | :--- | :--- |"
        case_btn, repo_btn = "Case Study ↗", "GitHub Repo ↗"

    rows = []
    for post in POSTS:
        slug = post["slug"]
        title = post["title"][lang]
        badge = post["badge"][lang]
        live_url = f"https://mrhusiling.github.io/posts/{slug}.html"
        repo_url = post["repo_url"]
        rows.append(f"| **{title}** | {badge} | [{case_btn}]({live_url}) | [`{slug}`]({repo_url}) |")
    return header + "\n" + "\n".join(rows)


def render_readmes() -> None:
    en = f"""[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Raymond Hu — Python Automation, AI Vision & Data Engineering

[![Live Site](https://img.shields.io/badge/Live_Portfolio-mrhusiling.github.io-059669?style=for-the-badge)](https://mrhusiling.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-mrhusiling-0B132B?style=for-the-badge&logo=github)](https://github.com/mrhusiling)
[![Contact](https://img.shields.io/badge/Email-mr.husiling%40gmail.com-0284C7?style=for-the-badge)](mailto:mr.husiling@gmail.com)

> **Interactive case study hub at [mrhusiling.github.io](https://mrhusiling.github.io)** — every project below links directly to its standalone detail page (architecture, screenshots/GIFs, live playgrounds, and request form) as well as its GitHub repository.

---

## Case Studies & Repository Index

{_render_readme_table("en")}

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
"""

    zh = f"""[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Raymond Hu — Python 自动化、AI 视觉与数据工程作品集

[![Live Site](https://img.shields.io/badge/在线访问-mrhusiling.github.io-059669?style=for-the-badge)](https://mrhusiling.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-mrhusiling-0B132B?style=for-the-badge&logo=github)](https://github.com/mrhusiling)
[![Contact](https://img.shields.io/badge/联系邮箱-mr.husiling%40gmail.com-0284C7?style=for-the-badge)](mailto:mr.husiling@gmail.com)

> **[mrhusiling.github.io](https://mrhusiling.github.io) 工程案例与项目索引** —— 下方每个项目均同时提供对应的 **网站独立图文详情页** 与 **GitHub 源码仓库** 直达链接。

---

## 案例详情页与 GitHub 仓库索引

{_render_readme_table("zh")}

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
"""

    ar = f"""[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

<div dir="rtl">

# Raymond Hu — معرض أعمال أتمتة Python والرؤية الحاسوبية وهندسة البيانات

</div>

[![Live Site](https://img.shields.io/badge/Live_Portfolio-mrhusiling.github.io-059669?style=for-the-badge)](https://mrhusiling.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-mrhusiling-0B132B?style=for-the-badge&logo=github)](https://github.com/mrhusiling)
[![Contact](https://img.shields.io/badge/Email-mr.husiling%40gmail.com-0284C7?style=for-the-badge)](mailto:mr.husiling@gmail.com)

<div dir="rtl">

> **فهرس المشاريع ودراسات الحالة لموقع [mrhusiling.github.io](https://mrhusiling.github.io)** — يرتبط كل مشروع مباشرة بصفحته التفصيلية على الموقع وبمستودعه المصدري على GitHub.

---

## فهرس دراسات الحالة والمستودعات البرمجية

</div>

{_render_readme_table("ar")}

<div dir="rtl">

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
├── build_site.py           # مولد الموقع والملفات التوثيقية (`python build_site.py`)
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
"""

    (ROOT / "README.md").write_text(en, encoding="utf-8")
    (ROOT / "README.zh-CN.md").write_text(zh, encoding="utf-8")
    (ROOT / "README.ar.md").write_text(ar, encoding="utf-8")


def main() -> None:
    posts_dir = ROOT / "posts"
    posts_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "index.html").write_text(render_index_html(), encoding="utf-8")
    for post in POSTS:
        (posts_dir / f"{post['slug']}.html").write_text(render_post_html(post), encoding="utf-8")
    render_readmes()
    print(f"[BUILD OK] index.html + {len(POSTS)} pages + 3 linked READMEs generated.")


if __name__ == "__main__":
    main()
