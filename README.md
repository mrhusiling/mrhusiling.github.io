# Raymond Hu — Overseas Freelance Data Automation Portfolio

Static, zero-build portfolio website for **Raymond Hu** featuring three distinct interactive demo workbenches:

1. **PDF-to-Excel Extraction Workbench** (`#demo-pdf`) — Editorial Paper & Emerald audit style with live regex/layout parsing, custom raw text input, sortable output table, JSON/CSV tabs, and `.csv` download.
2. **Public Web Scraping Console** (`#demo-scraper`) — Dark Telemetry IDE style with simulated Playwright/BS4 pagination logs, domain deduplication, sortable grid, and Python code viewer.
3. **Excel / CSV Cleaning & Diff Lab** (`#demo-excel`) — Warm Ledger Diff style with live toggleable Pandas rules (trim/title-case, ISO date standardization, USD currency normalization, deduplication, corrupt-row drop), audit KPIs, and `.csv` export.

## Directory Structure

```text
raymond-hu-portfolio/
├── index.html      # Semantic HTML + native <dialog> brief builder
├── styles.css      # Modern CSS (container-query tables, popover navbar, 3 console themes)
├── app.js          # Vanilla ES module powering all 3 interactive pipelines
├── _headers        # Cloudflare Pages HTTP security headers
├── .gitignore
└── README.md
```

## Deploy to GitHub & GitHub Pages

```bash
cd raymond-hu-portfolio
git init
git add .
git commit -m "feat: Raymond Hu interactive data automation portfolio"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

Then in GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch (`main` / `/ (root)`)**.

## Deploy to Cloudflare Pages

- **Option A (Git Integration):** Connect your GitHub repo in Cloudflare Dashboard (`Workers & Pages → Create → Pages → Connect to Git`), leave **Build command** empty, and set **Build output directory** to `/` (or `.`).
- **Option B (Direct CLI Deploy):**

```bash
npx wrangler pages deploy . --project-name raymond-hu-portfolio
```
