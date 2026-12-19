"""Static site generator for Raymond Hu's Trilingual Blog Portfolio (index.html + 14 standalone posts).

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


def _trilingual_span(t_dict: dict[str, str], tag: str = "span", cls: str = "") -> str:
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
      <div><strong>Raymond Hu</strong> • Python Data Automation, Vision AI &amp; Web Engineering • NDA Masked (<code>**</code>)</div>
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
            txt = "Video + Pipeline" if post.get("has_video") else "Interactive Lab Inside"
            zh_txt = "含 MP4 成片演示" if post.get("has_video") else "内置交互体验"
            ar_txt = "يتضمن فيديو MP4" if post.get("has_video") else "مختبر تفاعلي"
            lab_badge = f'<span class="badge-pill badge-interactive" data-t-en="{txt}" data-t-zh="{zh_txt}" data-t-ar="{ar_txt}">{txt}</span>'

        cat_pill = f'<span class="badge-pill" style="background:#F1F5F9;color:#334155;" data-t-en="{_esc(post["badge_en"])}" data-t-zh="{_esc(post["badge_zh"])}" data-t-ar="{_esc(post["badge_ar"])}">{_esc(post["badge_en"])}</span>'
        stack_html = "".join(f'<span class="stack-tag">{_esc(s)}</span>' for s in post["stack"][:4])
        post_href = f"./posts/{slug}.html"

        cards_html.append(f"""        <article class="masonry-card" data-cat="{post["category"]}">
          <a class="card-thumb-link" href="{post_href}" data-post-link>
            <img src="assets/repos/{slug}/preview.png" alt="{_esc(post["title"]["en"])}" loading="lazy" width="1280" height="820">
          </a>
          <div class="card-body">
            <div class="card-badges">
              {cat_pill}
              {mode_badge}
              {lab_badge}
            </div>
            <h2><a href="{post_href}" data-post-link>{_trilingual_span(post["title"])}</a></h2>
            {_trilingual_span(post["excerpt"], tag="p", cls="card-excerpt")}
            <div class="card-stack">{stack_html}</div>
            <div class="card-footer">
              <a class="read-more-link" href="{post_href}" data-post-link data-i18n="read_more">Read Case Study →</a>
              <a class="repo-mini-link" href="{post["repo_url"]}" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
            </div>
          </div>
        </article>""")

    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Raymond Hu | Python Automation, Vision AI &amp; Data Engineering Blog</title>
  <meta name="description" content="Trilingual engineering case study blog by Raymond Hu: 14 open-source Python automation repositories, real NDA-masked UI walkthroughs, and interactive labs.">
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
        <p class="eyebrow" data-i18n="hero_eyebrow">PYTHON AUTOMATION, AI VISION &amp; DATA ENGINEERING BLOG</p>
        <h1 data-i18n="hero_title">Production Automation Case Studies, Real UI Walkthroughs &amp; Open-Source Starters</h1>
        <p data-i18n="hero_sub">14 tested repositories &amp; interactive labs — ordered newest first. All client identifiers are NDA-masked (**). Inspect any workflow or reach out directly at mr.husiling@gmail.com.</p>
        <div class="blog-hero-meta">
          <span class="meta-chip">14 Tested Repos • CI Passing</span>
          <span class="meta-chip">NDA Masked (**)</span>
          <a class="meta-chip" href="https://github.com/mrhusiling" target="_blank" rel="noopener noreferrer">github.com/mrhusiling ↗</a>
        </div>
      </div>
    </section>

    <section class="feed-section" aria-label="Case study feed">
      <div class="feed-toolbar">
        <div class="filter-pills" role="group" aria-label="Filter case studies">
          <button type="button" class="cat-pill" data-cat-filter="all" aria-pressed="true" data-i18n="cat_all">All Cases (14)</button>
          <button type="button" class="cat-pill" data-cat-filter="data_scraping" aria-pressed="false" data-i18n="cat_data">Data, PDF &amp; Scraping (8)</button>
          <button type="button" class="cat-pill" data-cat-filter="vision_stem" aria-pressed="false" data-i18n="cat_vision">Vision, OCR &amp; STEM (3)</button>
          <button type="button" class="cat-pill" data-cat-filter="infra_media" aria-pressed="false" data-i18n="cat_infra">API, Media &amp; Daemon (3)</button>
        </div>
      </div>

      <div class="masonry-grid" id="masonry-grid">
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
        return f'<section><h2 style="margin-bottom:14px;" data-i18n="sec_lab">Interactive Browser Lab</h2>{WORKBENCHES["demo-pdf"]}</section>'
    if lab == "scraper":
        return f'<section><h2 style="margin-bottom:14px;" data-i18n="sec_lab">Interactive Browser Lab</h2>{WORKBENCHES["demo-scraper"]}</section>'
    if lab == "excel":
        return f'<section><h2 style="margin-bottom:14px;" data-i18n="sec_lab">Interactive Browser Lab</h2>{WORKBENCHES["demo-excel"]}</section>'
    if lab == "whitener":
        return """<section class="mini-lab-panel">
          <h2 data-i18n="sec_lab">Interactive Browser Lab</h2>
          <div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center;">
            <label style="font-size:0.85rem;">Upload Diagram <input id="mini-whitener-file" type="file" accept="image/*" /></label>
            <label style="font-size:0.85rem;">White Point (<span id="mini-wp-val">205</span>) <input id="mini-wp" type="range" min="145" max="245" value="205" /></label>
            <label style="font-size:0.85rem;">Contrast (<span id="mini-ct-val">1.35</span>) <input id="mini-ct" type="range" min="1.0" max="2.4" step="0.05" value="1.35" /></label>
          </div>
          <div class="mini-lab-grid">
            <div><div style="font-size:0.78rem;color:#94A3B8;margin-bottom:6px;">BEFORE (SHADOWED SCAN)</div><canvas id="mini-whitener-before" width="520" height="320"></canvas></div>
            <div><div style="font-size:0.78rem;color:#6EE7B7;margin-bottom:6px;">AFTER (#FFFFFF PRINTABLE)</div><canvas id="mini-whitener-after" width="520" height="320"></canvas></div>
          </div>
        </section>"""
    if lab == "katex":
        return """<section class="mini-lab-panel">
          <h2 data-i18n="sec_lab">Interactive Browser Lab</h2>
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
        </section>"""
    return ""


def render_bottom_form(post: dict) -> str:
    mode = post["form_mode"]
    is_sample = mode == "free_sample"
    sec_cls = "bottom-inquiry-section--sample" if is_sample else "bottom-inquiry-section--quote"
    title_key = "form_title_sample" if is_sample else "form_title_quote"
    sub_key = "form_sub_sample" if is_sample else "form_sub_quote"
    attach_key = "form_attach_sample" if is_sample else "form_attach_quote"
    jump_key = "side_jump_sample" if is_sample else "side_jump_quote"
    cfg = post["form_config"]
    options_html = "".join(f'<option value="{_esc(o)}">{_esc(o)}</option>' for o in cfg["outputs"])

    return f"""    <section class="bottom-inquiry-section {sec_cls}" id="inquiry-box">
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
            {_trilingual_span(cfg["volume_label"])}
            <input id="inq-volume" type="text" value="{_esc(cfg["volume_default"])}" />
          </label>
          <label class="inquiry-field">
            <span data-i18n="lbl_email">Your Reply Email (Optional)</span>
            <input id="inq-reply" type="email" placeholder="name@company.com" />
          </label>
        </div>

        <label class="inquiry-field" style="margin-bottom:14px;">
          {_trilingual_span(cfg["specs_label"])}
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
    </section>""", jump_key


def render_post_html(post: dict) -> str:
    slug = post["slug"]
    is_sample = post["form_mode"] == "free_sample"
    mode_badge = (
        '<span class="badge-pill badge-sample" data-t-en="Free Sample Eligible" data-t-zh="支持免费试样" data-t-ar="متاح لعينة مجانية">Free Sample Eligible</span>'
        if is_sample
        else '<span class="badge-pill badge-quote" data-t-en="Custom Scope &amp; Quote" data-t-zh="按需评估报价" data-t-ar="تقييم وعرض سعر">Custom Scope &amp; Quote</span>'
    )
    video_tab = (
        '<button type="button" class="media-tab-btn" data-media-target="video" aria-pressed="false" data-i18n="tab_video">Rendered MP4 Sample</button>'
        if post.get("has_video")
        else ""
    )
    video_panel = (
        f'<div data-media-panel="video" hidden><video controls playsinline muted preload="metadata" poster="../assets/repos/{slug}/preview.png"><source src="../assets/repos/{slug}/demo_clip.mp4" type="video/mp4">Your browser does not support HTML5 video.</video></div>'
        if post.get("has_video")
        else ""
    )
    stack_html = "".join(f'<span class="stack-tag">{_esc(s)}</span>' for s in post["stack"])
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
    <a class="post-breadcrumb" href="../index.html" data-post-link data-i18n="back_home">← All Case Studies</a>

    <div class="post-layout">
      <div class="post-main">
        <article class="post-article">
          <div class="post-title-area">
            <div class="card-badges">
              <span class="badge-pill" style="background:#F1F5F9;color:#334155;" data-t-en="{_esc(post["badge_en"])}" data-t-zh="{_esc(post["badge_zh"])}" data-t-ar="{_esc(post["badge_ar"])}">{_esc(post["badge_en"])}</span>
              {mode_badge}
            </div>
            {_trilingual_span(post["title"], tag="h1")}
            {_trilingual_span(post["excerpt"], tag="p", cls="post-lead")}
          </div>

          <section>
            <h2 style="font-size:1.1rem;margin-bottom:10px;" data-i18n="sec_visual">Scenario-Authentic Visual Walkthrough (NDA Masked **)</h2>
            <div class="post-media-box">
              <div class="media-tabs" role="group" aria-label="Visual media mode">
                <button type="button" class="media-tab-btn" data-media-target="png" aria-pressed="true" data-i18n="tab_png">Interface Screenshot</button>
                <button type="button" class="media-tab-btn" data-media-target="gif" aria-pressed="false" data-i18n="tab_gif">Animated Walkthrough</button>
                {video_tab}
              </div>
              <div class="media-stage">
                <div data-media-panel="png">
                  <img src="../assets/repos/{slug}/preview.png" alt="{_esc(post["title"]["en"])} preview">
                </div>
                <div data-media-panel="gif" hidden>
                  <img src="../assets/repos/{slug}/demo.gif" alt="{_esc(post["title"]["en"])} animation" loading="lazy">
                </div>
                {video_panel}
              </div>
            </div>
          </section>

          <section>
            <h2 style="font-size:1.1rem;margin-bottom:10px;" data-i18n="sec_pso">Architecture Breakdown</h2>
            <div class="pso-grid">
              <div class="pso-card">
                <h3 data-i18n="lbl_challenge">Client Challenge</h3>
                {_trilingual_span(post["challenge"], tag="p")}
              </div>
              <div class="pso-card">
                <h3 data-i18n="lbl_arch">Engineering Architecture</h3>
                {_trilingual_span(post["architecture"], tag="p")}
              </div>
              <div class="pso-card">
                <h3 data-i18n="lbl_result">Verified Outcome</h3>
                {_trilingual_span(post["result"], tag="p")}
              </div>
            </div>
          </section>

          <section class="post-code-wrap">
            <h2 style="font-size:1.1rem;margin-bottom:10px;" data-i18n="sec_code">Core Implementation Highlight</h2>
            <pre><code>{_esc(post["code"])}</code></pre>
          </section>

          {embedded_lab}
        </article>

        {bottom_form_html}
      </div>

      <aside class="post-sidebar" aria-label="Repository details and GitHub link">
        <div class="sidebar-card sidebar-card--dark">
          <p style="font-size:0.78rem;letter-spacing:0.06em;text-transform:uppercase;color:#94A3B8;font-weight:800;" data-i18n="side_github">Source Repository &amp; CI</p>
          <h2 style="font-size:1.05rem;font-family:var(--font-mono);color:#FFFFFF;">{_esc(slug)}</h2>
          <p style="font-size:0.86rem;color:#34D399;font-weight:700;" data-i18n="side_ci">✓ GitHub Actions CI: Passing</p>
          <a class="sidebar-repo-btn" href="{post["repo_url"]}" target="_blank" rel="noopener noreferrer" data-i18n="side_view_gh">View Repository on GitHub ↗</a>
          <a class="sidebar-jump-btn" href="#inquiry-box" data-i18n="{jump_key}">{"Jump to Free Sample Brief ↓" if is_sample else "Jump to Scope & Quote ↓"}</a>
        </div>

        <div class="sidebar-card">
          <h3 style="font-size:0.9rem;">Tech Stack &amp; Standards</h3>
          <div class="card-stack">{stack_html}</div>
          <p style="font-size:0.85rem;color:var(--ink-secondary);margin-top:4px;">Direct Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
          <p style="font-size:0.82rem;color:var(--ink-muted);">NDA Masked (<code>**</code>) • Zero Hardcoded Credentials • English / 中文 / العربية Docs on GitHub</p>
        </div>
      </aside>
    </div>
  </main>

{render_footer()}
</body>
</html>
"""


def main() -> None:
    posts_dir = ROOT / "posts"
    posts_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "index.html").write_text(render_index_html(), encoding="utf-8")
    for post in POSTS:
        (posts_dir / f"{post['slug']}.html").write_text(render_post_html(post), encoding="utf-8")
    print(f"[BUILD OK] index.html + {len(POSTS)} standalone post pages generated.")


if __name__ == "__main__":
    main()
