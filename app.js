(() => {
  'use strict';

// Conditional polyfills (only loaded when native support is missing)
if (!Object.hasOwn(HTMLElement.prototype, 'popover')) {
  import('https://unpkg.com/@oddbird/popover-polyfill@latest/dist/popover.min.js').catch(() => {});
}
if (!Object.hasOwn(HTMLElement.prototype, 'focusGroup')) {
  import('https://esm.sh/@microsoft/focusgroup-polyfill').then(({ polyfill }) => polyfill()).catch(() => {});
}

const collator = new Intl.Collator(undefined, { numeric: true, sensitivity: 'base' });
const prefersReducedMotion = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* --------------------------------------------------------------------------
   Shared Utilities
   -------------------------------------------------------------------------- */

function toCsv(headers, rows) {
  const esc = (val) => {
    const s = String(val ?? '');
    return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
  };
  return [headers.map(esc).join(','), ...rows.map((r) => r.map(esc).join(','))].join('\n');
}

function parseCsvText(text) {
  const rows = [];
  let row = [];
  let cur = '';
  let inQuotes = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (inQuotes) {
      if (ch === '"' && text[i + 1] === '"') {
        cur += '"';
        i++;
      } else if (ch === '"') {
        inQuotes = false;
      } else {
        cur += ch;
      }
    } else if (ch === '"') {
      inQuotes = true;
    } else if (ch === ',') {
      row.push(cur);
      cur = '';
    } else if (ch === '\n' || ch === '\r') {
      if (ch === '\r' && text[i + 1] === '\n') i++;
      row.push(cur);
      if (row.some((cell) => cell.trim() !== '')) rows.push(row);
      row = [];
      cur = '';
    } else {
      cur += ch;
    }
  }
  row.push(cur);
  if (row.some((cell) => cell.trim() !== '')) rows.push(row);
  return rows;
}

function downloadFile(filename, content, mime = 'text/csv;charset=utf-8') {
  const blob = new Blob([`\uFEFF${content}`], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

async function copyText(text, btn, defaultLabel) {
  try {
    await navigator.clipboard.writeText(text);
    btn.textContent = 'Copied!';
    setTimeout(() => { btn.textContent = defaultLabel; }, 1600);
  } catch {
    btn.textContent = 'Copy Failed';
    setTimeout(() => { btn.textContent = defaultLabel; }, 1600);
  }
}

function initTabs(tablistEl) {
  const tabs = [...tablistEl.querySelectorAll('[role="tab"], button')];
  const panelsRoot = tablistEl.closest('.pdf-output-pane, .ide-output-pane, .excel-views');
  const panels = tabs.map((tab) => panelsRoot.querySelector(`[role="tabpanel"][aria-labelledby="${tab.id}"]`));

  function selectTab(targetTab, { moveFocus = false } = {}) {
    tabs.forEach((tab, idx) => {
      const isSelected = tab === targetTab;
      tab.setAttribute('aria-selected', String(isSelected));
      tab.toggleAttribute('focusgroupstart', isSelected);
      const panel = panels[idx];
      if (panel) {
        if (isSelected) {
          panel.removeAttribute('hidden');
          panel.setAttribute('tabindex', '0');
        } else {
          panel.setAttribute('hidden', 'until-found');
          panel.removeAttribute('tabindex');
        }
      }
    });
    if (moveFocus) targetTab.focus();
  }

  tabs.forEach((tab, idx) => {
    tab.addEventListener('click', () => selectTab(tab));
    tab.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        e.preventDefault();
        const dir = e.key === 'ArrowRight' ? 1 : -1;
        const next = tabs[(idx + dir + tabs.length) % tabs.length];
        selectTab(next, { moveFocus: true });
      }
    });
  });

  panels.forEach((panel, idx) => {
    panel?.addEventListener('beforematch', () => selectTab(tabs[idx]));
  });
}

function initSortableTable(tableEl, statusEl) {
  const tbody = tableEl.tBodies[0];

  function reorder(rows) {
    const useMoveBefore = typeof tbody.moveBefore === 'function';
    for (const row of rows) {
      if (useMoveBefore) tbody.moveBefore(row, null);
      else tbody.appendChild(row);
    }
  }

  function sortBy(button) {
    const th = button.closest('th');
    if (!th || !tbody) return;
    const headerRow = tableEl.tHead?.rows[0];
    if (!headerRow) return;

    const direction = th.getAttribute('aria-sort') === 'ascending' ? 'descending' : 'ascending';
    for (const cell of headerRow.cells) cell.removeAttribute('aria-sort');
    th.setAttribute('aria-sort', direction);

    const colIdx = th.cellIndex;
    const type = th.dataset.type || 'string';
    const factor = direction === 'ascending' ? 1 : -1;
    const rows = [...tbody.rows];

    const decorated = rows.map((row) => {
      const cell = row.cells[colIdx];
      const raw = cell?.dataset.value ?? cell?.textContent.trim() ?? '';
      return { row, raw, num: Number(raw) };
    });

    decorated.sort((a, b) => {
      if (type === 'number' && !Number.isNaN(a.num) && !Number.isNaN(b.num)) {
        return factor * (a.num - b.num);
      }
      return factor * collator.compare(a.raw, b.raw);
    });

    const sortedRows = decorated.map((d) => d.row);
    if (typeof tableEl.startViewTransition === 'function' && !prefersReducedMotion()) {
      tableEl.startViewTransition(() => reorder(sortedRows));
    } else {
      reorder(sortedRows);
    }

    if (statusEl) {
      statusEl.textContent = `Sorted by ${button.textContent.trim()}, ${direction}, ${sortedRows.length} rows`;
    }
  }

  tableEl.addEventListener('command', (event) => {
    if (event.command === '--sort' && event.source) sortBy(event.source);
  });

  if (!('commandForElement' in HTMLButtonElement.prototype)) {
    tableEl.addEventListener('click', (event) => {
      const btn = event.target.closest('button[command="--sort"]');
      if (btn) sortBy(btn);
    });
  }
}

/* --------------------------------------------------------------------------
   Responsive Popover Navigation
   -------------------------------------------------------------------------- */

function initNavbar() {
  const header = document.getElementById('site-header');
  const inner = document.getElementById('header-inner');
  const menu = document.getElementById('site-menu');
  if (!header || !inner || !menu) return;
  const navLinks = [...menu.querySelectorAll('a[data-nav-link]')];
  let lastCollapsedWidth = 0;

  function updateLayout() {
    const wasOpen = menu.matches(':popover-open');
    const isCurrentlyWide = header.classList.contains('is-wide');
    if (!isCurrentlyWide && header.offsetWidth <= lastCollapsedWidth && lastCollapsedWidth > 0) return;

    header.classList.add('is-measuring');
    header.classList.add('is-wide');
    menu.removeAttribute('popover');

    const fits = inner.scrollWidth <= inner.clientWidth;
    if (!fits) {
      header.classList.remove('is-wide');
      menu.setAttribute('popover', 'auto');
      lastCollapsedWidth = header.offsetWidth;
      if (wasOpen) {
        try { menu.showPopover(); } catch { /* ignore */ }
      }
    } else {
      lastCollapsedWidth = 0;
    }

    requestAnimationFrame(() => header.classList.remove('is-measuring'));
  }

  const ro = new ResizeObserver(() => updateLayout());
  ro.observe(header);
  ro.observe(menu);
  updateLayout();

  navLinks.forEach((link) => {
    link.addEventListener('click', () => {
      if (!header.classList.contains('is-wide') && menu.matches(':popover-open')) {
        try { menu.hidePopover(); } catch { /* ignore */ }
      }
    });
  });

  const sections = navLinks.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const sectionObserver = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          navLinks.forEach((a) => {
            if (a.getAttribute('href') === `#${entry.target.id}`) a.setAttribute('aria-current', 'page');
            else a.removeAttribute('aria-current');
          });
        }
      }
    },
    { rootMargin: '-30% 0px -60% 0px' }
  );
  sections.forEach((sec) => sectionObserver.observe(sec));
}

/* --------------------------------------------------------------------------
   Case Studies Filtering & Jump Links
   -------------------------------------------------------------------------- */

function initCaseStudies({ onJumpPreset }) {
  const filterBtns = [...document.querySelectorAll('[data-case-filter]')];
  const cards = [...document.querySelectorAll('.case-card[data-case-cat]')];
  if (!filterBtns.length && !cards.length) return;

  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const cat = btn.dataset.caseFilter;
      filterBtns.forEach((b) => {
        const active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });
      cards.forEach((card) => {
        const show = cat === 'all' || card.dataset.caseCat === cat;
        card.hidden = !show;
      });
    });
  });

  document.querySelectorAll('[data-jump-preset]').forEach((link) => {
    link.addEventListener('click', () => {
      const [studio, preset] = link.dataset.jumpPreset.split(':');
      onJumpPreset(studio, preset);
    });
  });
}

/* --------------------------------------------------------------------------
   DEMO 1: PDF EXTRACTION STUDIO (Visual Document + Raw + Local Upload)
   -------------------------------------------------------------------------- */

const PDF_PRESETS = {
  invoices: {
    badge: '5 Pages • Mixed Layouts',
    raw: `[Page 1/5] INVOICE #2026-08** | Vendor: Ac** Su**** Co. | Date: 12/04/2026
Line: Industrial Widget-A x12 @ $45.00 ... Tax: $43.20 | Total Due: $583.20 [TAX-ID: US-94***]

[Page 2/5] INVOICE #2026-0842 | Vendor: No******* Lo******* LLC | Date: Dec 05, 2026
Freight Batch #NW-** | Subtotal $1,160.00 | Tax $88.40 | Total Due: $1,248.40 [TAX-ID: US-77***]

[Page 3/5] INVOICE #2026-0843 | Vendor: Ap** Pa******* Corp | Date: 2026/12/06
Corrugated Pallets (40 units) ... Net 30 | Total Due: $890.50 [MISSING TAX-ID]

[Page 4/5] INVOICE #2026-0844 | Vendor: Bl****** Te** Partners | Date: 07-12-2026
Annual API Seat License x4 | Total Due: $2,150.00 [TAX-ID: US-31***]

[Page 5/5] INVOICE #2026-0845 | Vendor: Ha**** Cu**** Print | Date: Dec 09, 2026
Label Rolls 50k ... Total Due: $415.75 [TAX-ID: US-55***]`
  },
  bank: {
    badge: '4 Pages • Q4 Statement',
    raw: `BANK STATEMENT Q4 — ACCOUNT ****48** (Page 1/4)
TXN-90** | St**** Payout Clearing | Date: 11/14/2026 | Amount: $3,420.00 [VERIFIED]
TXN-9012 | AW* Cloud Services Inc | Date: Nov 16, 2026 | Amount: $284.60 [VERIFIED]
TXN-9013 | Fe*** Freight Settlement | Date: 2026-11-18 | Amount: $612.35 [MISSING REF]
TXN-9014 | Sh***** Merchant Fee | Date: 11/21/2026 | Amount: $149.00 [VERIFIED]
TXN-9015 | Gu*** Payroll Batch #44 | Date: Nov 28, 2026 | Amount: $4,850.00 [VERIFIED]`
  },
  logistics: {
    badge: '3 Pages • Customs Manifest',
    raw: `AIR WAYBILL & CUSTOMS MANIFEST — PORT LAX
BOL-44** | Pa***** R** Imports | Date: 12/01/2026 | Declared: $6,400.00 [HS-8471]
BOL-4402 | No**** Ti**** Export | Date: Dec 02, 2026 | Declared: $3,190.50 [HS-4407]
BOL-4403 | Eu****** GmbH | Date: 2026-12-03 | Declared: $1,875.00 [MISSING HS]
BOL-4404 | Ap** So*** Components | Date: 12/04/2026 | Declared: $9,240.00 [HS-8541]`
  }
};

function parseIsoDate(rawDate) {
  const s = rawDate.trim();
  const months = { jan: '01', feb: '02', mar: '03', apr: '04', may: '05', jun: '06', jul: '07', aug: '08', sep: '09', oct: '10', nov: '11', dec: '12' };
  let m;
  if ((m = s.match(/^(\d{4})[/-](\d{1,2})[/-](\d{1,2})$/))) {
    return `${m[1]}-${m[2].padStart(2, '0')}-${m[3].padStart(2, '0')}`;
  }
  if ((m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/))) {
    return `${m[3]}-${m[1].padStart(2, '0')}-${m[2].padStart(2, '0')}`;
  }
  if ((m = s.match(/^(\d{2})-(\d{2})-(\d{4})$/))) {
    return `${m[3]}-${m[2]}-${m[1]}`;
  }
  if ((m = s.match(/^([A-Za-z]{3})\s+(\d{1,2}),?\s+(\d{4})$/))) {
    const mm = months[m[1].toLowerCase()] || '01';
    return `${m[3]}-${mm}-${m[2].padStart(2, '0')}`;
  }
  return s;
}

function extractSingleRecord(text, opts) {
  const idMatch = text.match(/(?:#|TXN-|BOL-)[A-Za-z0-9*-]+/);
  const dateMatch = text.match(/\b(?:\d{4}[/-]\d{1,2}[/-]\d{1,2}|\d{1,2}\/\d{1,2}\/\d{4}|\d{2}-\d{2}-\d{4}|[A-Za-z]{3}\s+\d{1,2},?\s+\d{4})\b/);
  const moneyMatches = [...text.matchAll(/\$\s?([\d,]+(?:\.\d{2})?)/g)];
  if (!idMatch && !moneyMatches.length) return null;

  const refId = idMatch ? idMatch[0] : `REC-${Math.floor(100 + Math.random() * 900)}`;
  const rawDate = dateMatch ? dateMatch[0] : '2026-12-01';
  const date = opts.normalizeIso ? parseIsoDate(rawDate) : rawDate;

  const lastMoney = moneyMatches.length ? moneyMatches[moneyMatches.length - 1][1] : '0.00';
  const numericAmount = Number(lastMoney.replace(/,/g, '')) || 0;
  const amountDisplay = opts.parseCurrency
    ? numericAmount.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
    : `$${lastMoney}`;

  let vendor = 'Unknown Counterparty';
  const vendorExplicit = text.match(/Vendor:\s*([^|\n]+)/i);
  const vendorPipe = text.match(/\|\s*([^|\n]+?)\s*(?:\||--)/);
  if (vendorExplicit) vendor = vendorExplicit[1].trim();
  else if (vendorPipe) vendor = vendorPipe[1].trim();

  const missingFlag = /MISSING/i.test(text);
  const status = opts.flagMissing && missingFlag ? 'Review Needed' : 'Verified';

  return { refId, vendor, date, amount: numericAmount, amountDisplay, status };
}

function parsePdfLines(rawText, opts) {
  const chunks = rawText
    .split(/\n(?=(?:\[Page|INVOICE|INV|TXN-|BOL-))|\n{2,}/)
    .map((c) => c.trim())
    .filter(Boolean);

  const records = [];
  for (const chunk of chunks) {
    if (/^BANK STATEMENT/i.test(chunk) || /^AIR WAYBILL/i.test(chunk)) {
      for (const l of chunk.split('\n').slice(1)) {
        const rec = extractSingleRecord(l, opts);
        if (rec) records.push(rec);
      }
      continue;
    }
    const rec = extractSingleRecord(chunk, opts);
    if (rec) records.push(rec);
  }
  return records;
}

function renderHighlightedPdf(container, rawText) {
  container.textContent = '';
  const tokenRegex = /((?:#|TXN-|BOL-)[A-Za-z0-9*-]+|\$\s?[\d,]+(?:\.\d{2})?|\b(?:\d{4}[/-]\d{1,2}[/-]\d{1,2}|\d{1,2}\/\d{1,2}\/\d{4}|\d{2}-\d{2}-\d{4}|[A-Za-z]{3}\s+\d{1,2},?\s+\d{4})\b|\[MISSING[^\]]+\])/g;
  let lastIdx = 0;
  for (const match of rawText.matchAll(tokenRegex)) {
    if (match.index > lastIdx) container.appendChild(document.createTextNode(rawText.slice(lastIdx, match.index)));
    const mark = document.createElement('mark');
    mark.textContent = match[0];
    container.appendChild(mark);
    lastIdx = match.index + match[0].length;
  }
  if (lastIdx < rawText.length) container.appendChild(document.createTextNode(rawText.slice(lastIdx)));
}

function renderVisualPdfCards(container, records) {
  container.textContent = '';
  records.forEach((r, idx) => {
    const card = document.createElement('div');
    card.className = 'doc-card';

    const top = document.createElement('div');
    top.className = 'doc-card-top';
    const pg = document.createElement('span');
    pg.textContent = `PAGE ${idx + 1} / ${records.length}`;
    const st = document.createElement('span');
    st.textContent = r.status === 'Verified' ? 'ANCHORS MATCHED' : 'FLAGGED FIELD';
    top.append(pg, st);

    const body = document.createElement('div');
    body.className = 'doc-card-body';

    const chips = [
      { label: 'ID', val: r.refId },
      { label: 'PARTY', val: r.vendor },
      { label: 'DATE', val: r.date },
      { label: 'TOTAL', val: `$${r.amount.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`, warn: r.status !== 'Verified' },
    ];
    for (const ch of chips) {
      const span = document.createElement('span');
      span.className = ch.warn ? 'bbox-chip bbox-chip--warn' : 'bbox-chip';
      span.textContent = `${ch.label}: ${ch.val}`;
      body.appendChild(span);
    }

    card.append(top, body);
    container.appendChild(card);
  });
}

function initPdfStudio() {
  const presetSelect = document.getElementById('pdf-preset-select');
  if (!presetSelect) return { selectPreset: () => {} };
  const ruleIso = document.getElementById('pdf-rule-iso');
  const ruleCurr = document.getElementById('pdf-rule-currency');
  const ruleFlag = document.getElementById('pdf-rule-flag');
  const runBtn = document.getElementById('pdf-run-btn');
  const resetBtn = document.getElementById('pdf-reset-btn');
  const fileInput = document.getElementById('pdf-file-input');
  const viewVisualBtn = document.getElementById('pdf-view-visual');
  const viewRawBtn = document.getElementById('pdf-view-raw');
  const visualSheet = document.getElementById('pdf-visual-sheet');
  const rawDisplay = document.getElementById('pdf-raw-display');
  const customWrap = document.getElementById('pdf-custom-wrap');
  const customInput = document.getElementById('pdf-custom-input');
  const pageBadge = document.getElementById('pdf-page-badge');
  const statusText = document.getElementById('pdf-status-text');
  const stepChips = [...document.querySelectorAll('[data-pdf-step]')];
  const tbody = document.getElementById('pdf-tbody');
  const jsonCode = document.getElementById('pdf-json-code');
  const csvCode = document.getElementById('pdf-csv-code');
  const copyBtn = document.getElementById('pdf-copy-btn');
  const downloadBtn = document.getElementById('pdf-download-btn');
  const pdfTable = document.getElementById('pdf-table');
  const pdfStatus = document.getElementById('pdf-table-status');
  const sumCount = document.getElementById('pdf-sum-count');
  const sumTotal = document.getElementById('pdf-sum-total');
  const sumFlagged = document.getElementById('pdf-sum-flagged');

  initSortableTable(pdfTable, pdfStatus);

  let sourceMode = 'visual'; // 'visual' | 'raw'

  function getActiveRawText() {
    if (presetSelect.value === 'custom') {
      return customInput.value.trim() || 'INV #2026-0901 | Ho***** Re**** -- 12/08/2026 | Total: $1,420.50\nINV #2026-0902 | At*** Fr***** -- 2026-12-09 | Total: $890.00';
    }
    return PDF_PRESETS[presetSelect.value].raw;
  }

  function syncLeftPaneVisibility(records) {
    const isCustom = presetSelect.value === 'custom';
    customWrap.hidden = !isCustom;
    visualSheet.hidden = isCustom || sourceMode !== 'visual';
    rawDisplay.hidden = isCustom || sourceMode !== 'raw';
    viewVisualBtn.classList.toggle('is-active', sourceMode === 'visual');
    viewVisualBtn.setAttribute('aria-pressed', String(sourceMode === 'visual'));
    viewRawBtn.classList.toggle('is-active', sourceMode === 'raw');
    viewRawBtn.setAttribute('aria-pressed', String(sourceMode === 'raw'));
    if (!isCustom) renderVisualPdfCards(visualSheet, records);
  }

  function renderOutput(records) {
    tbody.textContent = '';
    let totalSum = 0;
    let flaggedCount = 0;

    for (const r of records) {
      totalSum += r.amount;
      if (r.status !== 'Verified') flaggedCount += 1;

      const tr = document.createElement('tr');
      const cells = [
        { label: 'Ref ID', text: r.refId, cls: 'cell-mono' },
        { label: 'Counterparty', text: r.vendor },
        { label: 'Date', text: r.date, cls: 'cell-mono' },
        { label: 'Amount', text: ruleCurr.checked ? `$${r.amountDisplay}` : r.amountDisplay, cls: 'cell-mono', value: String(r.amount) },
        { label: 'Audit Status', text: r.status, pill: r.status === 'Verified' ? 'pill-ok' : 'pill-warn' },
      ];
      for (const c of cells) {
        const td = document.createElement('td');
        td.setAttribute('data-label', c.label);
        if (c.value !== undefined) td.dataset.value = c.value;
        if (c.cls) td.className = c.cls;
        if (c.pill) {
          const span = document.createElement('span');
          span.className = `pill-status ${c.pill}`;
          span.textContent = c.text;
          td.appendChild(span);
        } else {
          td.textContent = c.text;
        }
        tr.appendChild(td);
      }
      tbody.appendChild(tr);
    }

    sumCount.textContent = String(records.length);
    sumTotal.textContent = `$${totalSum.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
    sumFlagged.textContent = String(flaggedCount);

    const cleanJson = records.map(({ refId, vendor, date, amount, status }) => ({
      ref_id: refId, counterparty: vendor, date, amount_usd: amount, audit_status: status,
    }));
    jsonCode.textContent = JSON.stringify(cleanJson, null, 2);

    const headers = ['ref_id', 'counterparty', 'date', 'amount_usd', 'audit_status'];
    const csvRows = cleanJson.map((r) => [r.ref_id, r.counterparty, r.date, r.amount_usd.toFixed(2), r.audit_status]);
    csvCode.textContent = toCsv(headers, csvRows);
    syncLeftPaneVisibility(records);
  }

  function runExtraction({ animate = true } = {}) {
    const rawText = getActiveRawText();
    const isCustom = presetSelect.value === 'custom';
    if (!isCustom) {
      renderHighlightedPdf(rawDisplay, rawText);
      pageBadge.textContent = PDF_PRESETS[presetSelect.value].badge;
    } else {
      pageBadge.textContent = 'Custom Text / Local File';
    }

    const records = parsePdfLines(rawText, {
      normalizeIso: ruleIso.checked,
      parseCurrency: ruleCurr.checked,
      flagMissing: ruleFlag.checked,
    });

    if (!animate || prefersReducedMotion()) {
      stepChips.forEach((c) => { c.className = 'step-chip is-done'; });
      renderOutput(records);
      statusText.textContent = `Ready — ${records.length} records extracted`;
      return;
    }

    stepChips.forEach((c) => { c.className = 'step-chip'; });
    statusText.textContent = 'Tokenizing PDF layout…';
    stepChips[0].classList.add('is-active');

    setTimeout(() => {
      stepChips[0].className = 'step-chip is-done';
      stepChips[1].className = 'step-chip is-active';
      statusText.textContent = 'Matching regex & anchors…';
    }, 170);

    setTimeout(() => {
      stepChips[1].className = 'step-chip is-done';
      stepChips[2].className = 'step-chip is-active';
      statusText.textContent = 'Validating output schema…';
    }, 340);

    setTimeout(() => {
      stepChips[2].className = 'step-chip is-done';
      renderOutput(records);
      statusText.textContent = `Completed — ${records.length} clean records extracted`;
    }, 510);
  }

  viewVisualBtn.addEventListener('click', () => {
    sourceMode = 'visual';
    runExtraction({ animate: false });
  });
  viewRawBtn.addEventListener('click', () => {
    sourceMode = 'raw';
    runExtraction({ animate: false });
  });

  fileInput.addEventListener('change', (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      presetSelect.value = 'custom';
      customInput.value = String(reader.result || '').slice(0, 12000);
      runExtraction({ animate: true });
    };
    reader.readAsText(file);
  });

  presetSelect.addEventListener('change', () => {
    if (presetSelect.value === 'custom' && !customInput.value.trim()) {
      customInput.value = 'INV #2026-0901 | Ho***** Re**** -- 12/08/2026 | Total: $1,420.50\nINV #2026-0902 | At*** Fr***** -- Nov 19, 2026 | Total: $890.00 [MISSING TAX-ID]\nINV #2026-0903 | Me****** Su**** -- 2026-12-10 | Total: $2,310.75';
    }
    runExtraction({ animate: true });
  });

  [ruleIso, ruleCurr, ruleFlag].forEach((el) => el.addEventListener('change', () => runExtraction({ animate: false })));
  runBtn.addEventListener('click', () => runExtraction({ animate: true }));
  resetBtn.addEventListener('click', () => {
    presetSelect.value = 'invoices';
    sourceMode = 'visual';
    ruleIso.checked = true;
    ruleCurr.checked = true;
    ruleFlag.checked = true;
    runExtraction({ animate: false });
  });

  copyBtn.addEventListener('click', () => {
    const activeCsv = document.getElementById('pdf-tab-csv').getAttribute('aria-selected') === 'true';
    copyText(activeCsv ? csvCode.textContent : jsonCode.textContent, copyBtn, 'Copy');
  });

  downloadBtn.addEventListener('click', () => {
    downloadFile('raymond_hu_pdf_extracted.csv', csvCode.textContent);
  });

  runExtraction({ animate: false });

  return {
    selectPreset: (preset) => {
      if (PDF_PRESETS[preset]) {
        presetSelect.value = preset;
        runExtraction({ animate: true });
      }
    }
  };
}

/* --------------------------------------------------------------------------
   DEMO 2: WEB SCRAPING TELEMETRY IDE (Schema Picker + DOM Cards)
   -------------------------------------------------------------------------- */

const SCRAPER_PRESETS = {
  contractors: {
    url: 'https://directory.example.com/contractors?page=',
    headers: [
      { key: 'company', label: 'Company', type: 'string' },
      { key: 'city', label: 'City', type: 'string' },
      { key: 'category', label: 'Category', type: 'string' },
      { key: 'rate', label: 'Avg Quote', type: 'number' },
      { key: 'domain', label: 'Domain', type: 'string' },
    ],
    rows: [
      { company: 'Ap** Bu******', city: 'Austin, TX', category: 'General Contractor', rate: 149, domain: 'ap**bu******.example' },
      { company: 'Ha**** St****', city: 'Seattle, WA', category: 'Commercial Design', rate: 220, domain: 'ha****st****.example' },
      { company: 'Me*** Lo*******', city: 'Chicago, IL', category: 'Freight', rate: 185, domain: 'me***lo*******.example' },
      { company: 'Su**** Su****', city: 'Denver, CO', category: 'Wholesale', rate: 310, domain: 'su****su****.example' },
      { company: 'Ap** Bu****** (Branch)', city: 'Austin, TX', category: 'General Contractor', rate: 149, domain: 'ap**bu******.example' },
      { company: 'Re***** El********', city: 'Portland, OR', category: 'Electrical', rate: 165, domain: 're*****el**.example' },
      { company: 'Be**** HV**', city: 'Phoenix, AZ', category: 'HVAC', rate: 195, domain: 'be****hv**.example' },
      { company: 'Ir****** Ro*****', city: 'Dallas, TX', category: 'Roofing', rate: 240, domain: 'ir******ro**.example' },
      { company: 'Ha**** St**** West', city: 'Seattle, WA', category: 'Commercial Design', rate: 220, domain: 'ha****st****.example' },
      { company: 'Cr******* Pl******', city: 'Atlanta, GA', category: 'Plumbing', rate: 140, domain: 'cr*******pl***.example' },
      { company: 'No******* Co******', city: 'Minneapolis, MN', category: 'Masonry', rate: 275, domain: 'no*******co**.example' },
      { company: 'Va****** So***', city: 'San Diego, CA', category: 'Solar Install', rate: 390, domain: 'va******so***.example' },
      { company: 'At*** St*** Works', city: 'Pittsburgh, PA', category: 'Fabrication', rate: 420, domain: 'at***st***.example' },
      { company: 'Cl******** Ci***', city: 'Tampa, FL', category: 'Excavation', rate: 315, domain: 'cl********ci***.example' },
      { company: 'Ca***** Mi******', city: 'Boise, ID', category: 'Carpentry', rate: 175, domain: 'ca*****mi**.example' },
      { company: 'Gr***** La*********', city: 'Raleigh, NC', category: 'Landscaping', rate: 130, domain: 'gr*****la***.example' },
      { company: 'Su**** Su**** Co', city: 'Denver, CO', category: 'Wholesale', rate: 310, domain: 'su****su****.example' },
      { company: 'Ke****** Pa****', city: 'Columbus, OH', category: 'Asphalt', rate: 260, domain: 'ke******pa**.example' },
      { company: 'Pi****** Gl***', city: 'Salt Lake City, UT', category: 'Glazing', rate: 210, domain: 'pi******gl***.example' },
      { company: 'Ba***** Ma****', city: 'Miami, FL', category: 'Dock Builders', rate: 480, domain: 'ba*****ma***.example' },
    ],
    script: `from playwright.sync_api import sync_playwright
import pandas as pd

def scrape_directory(max_pages: int = 4):
    records, seen_domains = [], set()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        for pg in range(1, max_pages + 1):
            page.goto(f"https://directory.example.com/contractors?page={pg}", wait_until="networkidle")
            for card in page.locator(".listing-card").all():
                domain = card.locator(".website").inner_text().strip().lower()
                if domain in seen_domains:
                    continue
                seen_domains.add(domain)
                records.append({
                    "company": card.locator("h2").inner_text().strip(),
                    "city": card.locator(".city").inner_text().strip(),
                    "category": card.locator(".cat").inner_text().strip(),
                    "rate": float(card.locator(".rate").inner_text().replace("$", "")),
                    "domain": domain,
                })
        browser.close()
    pd.DataFrame(records).to_excel("contractors_clean.xlsx", index=False)`
  },
  ecommerce: {
    url: 'https://catalog.example.com/hardware?p=',
    headers: [
      { key: 'sku', label: 'SKU', type: 'string' },
      { key: 'product', label: 'Product', type: 'string' },
      { key: 'brand', label: 'Brand', type: 'string' },
      { key: 'price', label: 'Price (USD)', type: 'number' },
      { key: 'stock', label: 'Stock', type: 'string' },
    ],
    rows: [
      { sku: 'HW-101', product: 'USB-C NVMe Dock Pro', brand: 'Ca*****', price: 249, stock: 'In Stock', domain: 'HW-101' },
      { sku: 'HW-102', product: 'Mechanical Keycap Set', brand: 'Ke******', price: 49, stock: 'In Stock', domain: 'HW-102' },
      { sku: 'HW-103', product: '4K OLED Reference Monitor', brand: 'Pr****', price: 1199, stock: 'Low Stock', domain: 'HW-103' },
      { sku: 'HW-101', product: 'USB-C NVMe Dock Pro (Promo)', brand: 'Ca*****', price: 249, stock: 'In Stock', domain: 'HW-101' },
      { sku: 'HW-104', product: 'Thunderbolt 4 Cable 2m', brand: 'An***', price: 39, stock: 'In Stock', domain: 'HW-104' },
      { sku: 'HW-105', product: 'Ergonomic Split Keyboard', brand: 'Ki*****', price: 369, stock: 'In Stock', domain: 'HW-105' },
      { sku: 'HW-106', product: '10GbE Managed Switch', brand: 'Ub******', price: 299, stock: 'Backorder', domain: 'HW-106' },
      { sku: 'HW-107', product: 'Dual-Arm Monitor Mount', brand: 'Er******', price: 279, stock: 'In Stock', domain: 'HW-107' },
      { sku: 'HW-108', product: 'Studio Condenser Mic', brand: 'Sh***', price: 249, stock: 'In Stock', domain: 'HW-108' },
      { sku: 'HW-109', product: '240W GaN Desktop Charger', brand: 'UG****', price: 139, stock: 'In Stock', domain: 'HW-109' },
      { sku: 'HW-106', product: '10GbE Managed Switch (Bulk)', brand: 'Ub******', price: 299, stock: 'Backorder', domain: 'HW-106' },
      { sku: 'HW-110', product: 'Vertical Precision Mouse', brand: 'Lo******', price: 99, stock: 'In Stock', domain: 'HW-110' },
      { sku: 'HW-111', product: 'Mini-PC Ryzen Workstation', brand: 'Mi*******', price: 649, stock: 'In Stock', domain: 'HW-111' },
      { sku: 'HW-112', product: 'UPS Battery Backup 1500VA', brand: 'AP*', price: 215, stock: 'Low Stock', domain: 'HW-112' },
      { sku: 'HW-113', product: 'Acoustic Desk Divider', brand: 'Bu***', price: 180, stock: 'In Stock', domain: 'HW-113' },
      { sku: 'HW-114', product: 'Calibrated Colorimeter', brand: 'Ca*******', price: 269, stock: 'In Stock', domain: 'HW-114' },
      { sku: 'HW-115', product: 'Desk Mat Wool Felt', brand: 'Gr*******', price: 79, stock: 'In Stock', domain: 'HW-115' },
      { sku: 'HW-116', product: 'Wi-Fi 7 Tri-Band AP', brand: 'TP-****', price: 199, stock: 'In Stock', domain: 'HW-116' },
      { sku: 'HW-117', product: 'NAS 4-Bay Enclosure', brand: 'Sy******', price: 499, stock: 'In Stock', domain: 'HW-117' },
      { sku: 'HW-118', product: 'Laser Distance Meter', brand: 'Bo***', price: 89, stock: 'In Stock', domain: 'HW-118' },
    ],
    script: `import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_catalog(pages: int = 4):
    items, seen_skus = [], set()
    session = requests.Session()
    for p in range(1, pages + 1):
        resp = session.get(f"https://catalog.example.com/hardware?p={p}", timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        for el in soup.select(".product-row"):
            sku = el.select_one(".sku").get_text(strip=True)
            if sku in seen_skus:
                continue
            seen_skus.add(sku)
            items.append({
                "sku": sku,
                "product": el.select_one(".title").get_text(strip=True),
                "brand": el.select_one(".brand").get_text(strip=True),
                "price_usd": float(el.select_one(".price").get_text(strip=True).strip("$")),
                "stock": el.select_one(".stock").get_text(strip=True),
            })
    pd.DataFrame(items).to_csv("catalog_clean.csv", index=False)`
  },
  jobs: {
    url: 'https://jobs.example.com/remote-data?page=',
    headers: [
      { key: 'role', label: 'Role Title', type: 'string' },
      { key: 'company', label: 'Company', type: 'string' },
      { key: 'region', label: 'Region', type: 'string' },
      { key: 'salary', label: 'Max Salary ($k)', type: 'number' },
      { key: 'posted', label: 'Posted', type: 'string' },
    ],
    rows: [
      { role: 'Senior Python Data Engineer', company: 'No*******', region: 'US / Remote', salary: 165, posted: '2026-12-17', domain: 'no*******-py' },
      { role: 'ETL Pipeline Developer', company: 'Va******', region: 'Global Remote', salary: 140, posted: '2026-12-16', domain: 'va******-etl' },
      { role: 'Automation Specialist (n8n)', company: 'Sc*******', region: 'EU / Remote', salary: 115, posted: '2026-12-16', domain: 'sc*******-n8n' },
      { role: 'Senior Python Data Engineer', company: 'No*******', region: 'US / Remote', salary: 165, posted: '2026-12-17', domain: 'no*******-py' },
      { role: 'Scraping & Crawling Engineer', company: 'Pr********', region: 'US / Canada', salary: 150, posted: '2026-12-15', domain: 'pr********-scrape' },
      { role: 'Analytics Engineer (dbt)', company: 'Fi*******', region: 'US Remote', salary: 155, posted: '2026-12-14', domain: 'fi*******-dbt' },
      { role: 'Data QA & Pandas Lead', company: 'Cl**********', region: 'APAC / EU', salary: 125, posted: '2026-12-14', domain: 'cl**********-qa' },
      { role: 'Backend API & Scraper Dev', company: 'Ma*********', region: 'Global Remote', salary: 138, posted: '2026-12-13', domain: 'ma*********-api' },
      { role: 'Document AI Engineer', company: 'Do******', region: 'US / Remote', salary: 175, posted: '2026-12-12', domain: 'do******-ai' },
      { role: 'ETL Pipeline Developer', company: 'Va******', region: 'Global Remote', salary: 140, posted: '2026-12-16', domain: 'va******-etl' },
      { role: 'BI & Excel Automation Lead', company: 'Re***********', region: 'UK / EU', salary: 110, posted: '2026-12-11', domain: 're***********-bi' },
      { role: 'Python Playwright Developer', company: 'Ca*********', region: 'US Remote', salary: 132, posted: '2026-12-10', domain: 'ca*********-pw' },
      { role: 'Data Integration Engineer', company: 'Sh******', region: 'Global Remote', salary: 145, posted: '2026-12-10', domain: 'sh******-int' },
      { role: 'Lead Spreadsheet Automator', company: 'Op*******', region: 'US / Remote', salary: 120, posted: '2026-12-09', domain: 'op*******-xls' },
      { role: 'Financial Data Scraper', company: 'Al*******', region: 'US Remote', salary: 168, posted: '2026-12-08', domain: 'al*******-fin' },
      { role: 'Python Data Extraction Dev', company: 'Me*********', region: 'Canada / US', salary: 135, posted: '2026-12-07', domain: 'me*********-py' },
      { role: 'Crawl Infrastructure Dev', company: 'In*******', region: 'EU Remote', salary: 152, posted: '2026-12-06', domain: 'in*******-crawl' },
      { role: 'Workflow Automation Eng', company: 'Re*****', region: 'Global Remote', salary: 128, posted: '2026-12-05', domain: 're*****-auto' },
      { role: 'Data Operations Engineer', company: 'Ca*******', region: 'US Remote', salary: 142, posted: '2026-12-04', domain: 'ca*******-ops' },
      { role: 'Senior Pandas Developer', company: 'Le********', region: 'UK / Remote', salary: 148, posted: '2026-12-03', domain: 'le********-pd' },
    ],
    script: `import asyncio
from playwright.async_api import async_playwright

async def crawl_jobs(pages: int = 4):
    results, seen = [], set()
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        for idx in range(1, pages + 1):
            await page.goto(f"https://jobs.example.com/remote-data?page={idx}")
            for job in await page.locator("article.job-posting").all():
                key = await job.get_attribute("data-job-id")
                if key in seen:
                    continue
                seen.add(key)
                results.append({
                    "role": await job.locator("h3").inner_text(),
                    "company": await job.locator(".company").inner_text(),
                    "region": await job.locator(".region").inner_text(),
                })
        await browser.close()
    return results`
  }
};

function initScraperConsole() {
  const presetSel = document.getElementById('scraper-preset-select');
  if (!presetSel) return { selectPreset: () => {} };
  const depthSel = document.getElementById('scraper-depth-select');
  const optDetail = document.getElementById('scraper-opt-detail');
  const optDedupe = document.getElementById('scraper-opt-dedupe');
  const schemaBar = document.getElementById('scraper-schema-bar');
  const runBtn = document.getElementById('scraper-run-btn');
  const instantBtn = document.getElementById('scraper-instant-btn');
  const modeLogBtn = document.getElementById('scraper-mode-log');
  const modeDomBtn = document.getElementById('scraper-mode-dom');
  const domPreview = document.getElementById('scraper-dom-preview');
  const urlText = document.getElementById('scraper-url-text');
  const rowCountEl = document.getElementById('scraper-row-count');
  const dupeCountEl = document.getElementById('scraper-dupe-count');
  const liveStateEl = document.getElementById('scraper-live-state');
  const logCode = document.getElementById('scraper-log-code');
  const terminalPre = document.getElementById('scraper-terminal');
  const thead = document.getElementById('scraper-thead');
  const tbody = document.getElementById('scraper-tbody');
  const jsonCode = document.getElementById('scraper-json-code');
  const pyCode = document.getElementById('scraper-python-code');
  const copyBtn = document.getElementById('scraper-copy-btn');
  const downloadBtn = document.getElementById('scraper-download-btn');
  const scraperTable = document.getElementById('scraper-table');
  const scraperStatus = document.getElementById('scraper-table-status');

  initSortableTable(scraperTable, scraperStatus);

  let runTimer = null;
  let leftMode = 'log'; // 'log' | 'dom'
  let activeKeys = new Set();
  let currentExport = { headers: [], rows: [] };

  function syncSchemaBar() {
    const preset = SCRAPER_PRESETS[presetSel.value];
    activeKeys = new Set(preset.headers.map((h) => h.key));
    schemaBar.textContent = '';

    const lbl = document.createElement('span');
    lbl.className = 'schema-label';
    lbl.textContent = 'Target Fields:';
    schemaBar.appendChild(lbl);

    for (const h of preset.headers) {
      const label = document.createElement('label');
      label.className = 'schema-chip';
      const cb = document.createElement('input');
      cb.type = 'checkbox';
      cb.checked = true;
      cb.dataset.schemaKey = h.key;
      cb.addEventListener('change', () => {
        if (!cb.checked && activeKeys.size === 1) {
          cb.checked = true; // Keep at least 1 field
          return;
        }
        if (cb.checked) activeKeys.add(h.key);
        else activeKeys.delete(h.key);
        runScrape({ instant: true });
      });
      const span = document.createElement('span');
      span.textContent = h.label;
      label.append(cb, span);
      schemaBar.appendChild(label);
    }
  }

  function getSelectedHeaders() {
    const preset = SCRAPER_PRESETS[presetSel.value];
    return preset.headers.filter((h) => activeKeys.has(h.key));
  }

  function buildTableHeader(headers) {
    thead.textContent = '';
    const tr = document.createElement('tr');
    for (const h of headers) {
      const th = document.createElement('th');
      th.scope = 'col';
      th.dataset.type = h.type;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.setAttribute('commandfor', 'scraper-table');
      btn.setAttribute('command', '--sort');
      btn.setAttribute('aria-description', 'Sortable');
      btn.textContent = h.label;
      const icon = document.createElement('span');
      icon.className = 'sort-icon';
      icon.setAttribute('aria-hidden', 'true');
      btn.appendChild(icon);
      th.appendChild(btn);
      tr.appendChild(th);
    }
    thead.appendChild(tr);
  }

  function appendLog(line, cls = '') {
    const span = document.createElement('span');
    if (cls) span.className = cls;
    span.textContent = `${line}\n`;
    logCode.appendChild(span);
    terminalPre.scrollTop = terminalPre.scrollHeight;
  }

  function renderDomCards(rows, headers, scrapedCount) {
    domPreview.textContent = '';
    rows.slice(0, 6).forEach((rowObj, idx) => {
      const card = document.createElement('div');
      card.className = idx < scrapedCount ? 'dom-card is-scraped' : 'dom-card';
      const head = document.createElement('div');
      head.className = 'dom-sel';
      head.textContent = `<article class="listing-card" data-index="${idx + 1}">`;
      card.appendChild(head);

      for (const h of headers) {
        const line = document.createElement('div');
        line.textContent = `  <span class="${h.key}">${rowObj[h.key]}</span>`;
        card.appendChild(line);
      }
      domPreview.appendChild(card);
    });
  }

  function appendRow(rowObj, headers) {
    const tr = document.createElement('tr');
    for (const h of headers) {
      const td = document.createElement('td');
      td.setAttribute('data-label', h.label);
      const val = rowObj[h.key];
      if (h.type === 'number') {
        td.dataset.value = String(val);
        td.className = 'cell-mono';
        td.textContent = h.key === 'salary' ? `$${val}k` : `$${val}`;
      } else {
        td.textContent = String(val);
      }
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  }

  function syncLeftMode() {
    terminalPre.hidden = leftMode !== 'log';
    domPreview.hidden = leftMode !== 'dom';
    modeLogBtn.classList.toggle('is-active', leftMode === 'log');
    modeLogBtn.setAttribute('aria-pressed', String(leftMode === 'log'));
    modeDomBtn.classList.toggle('is-active', leftMode === 'dom');
    modeDomBtn.setAttribute('aria-pressed', String(leftMode === 'dom'));
  }

  function runScrape({ instant = false } = {}) {
    if (runTimer) {
      clearInterval(runTimer);
      runTimer = null;
    }

    const preset = SCRAPER_PRESETS[presetSel.value];
    const selectedHeaders = getSelectedHeaders();
    const limit = Number(depthSel.value);
    const dedupe = optDedupe.checked;
    const followDetail = optDetail.checked;

    buildTableHeader(selectedHeaders);
    tbody.textContent = '';
    logCode.textContent = '';
    pyCode.textContent = preset.script;

    const rawSlice = preset.rows.slice(0, limit);
    const seen = new Set();
    const accepted = [];
    let dupes = 0;

    for (const item of rawSlice) {
      if (dedupe && seen.has(item.domain)) {
        dupes += 1;
        continue;
      }
      seen.add(item.domain);
      accepted.push(item);
    }

    const exportHeaders = selectedHeaders.map((h) => h.key);
    const exportRows = accepted.map((r) => exportHeaders.map((k) => r[k]));
    currentExport = { headers: exportHeaders, rows: exportRows };
    const projectedJson = accepted.map((r) => {
      const obj = {};
      for (const k of exportHeaders) obj[k] = r[k];
      return obj;
    });
    jsonCode.textContent = JSON.stringify(projectedJson, null, 2);

    if (instant || prefersReducedMotion()) {
      urlText.textContent = `${preset.url}1..${Math.ceil(limit / 5)}`;
      accepted.forEach((r) => appendRow(r, selectedHeaders));
      renderDomCards(accepted, selectedHeaders, accepted.length);
      rowCountEl.textContent = String(accepted.length);
      dupeCountEl.textContent = String(dupes);
      liveStateEl.textContent = 'DONE';
      appendLog(`[INIT] Target: ${preset.url}1`, 'log-info');
      appendLog(`[CRAWL] Fetched ${Math.ceil(limit / 5)} pages (${rawSlice.length} raw cards, ${selectedHeaders.length} fields)`, 'log-info');
      if (followDetail) appendLog('[DETAIL] Enriched detail links & normalized fields', 'log-info');
      if (dedupe && dupes > 0) appendLog(`[DEDUPE] Dropped ${dupes} duplicate entries`, 'log-warn');
      appendLog(`[DONE] Ready: ${accepted.length} verified rows exported`, 'log-ok');
      return;
    }

    let idx = 0;
    let shownCount = 0;
    let pageNum = 1;
    rowCountEl.textContent = '0';
    dupeCountEl.textContent = '0';
    liveStateEl.textContent = 'RUNNING…';
    renderDomCards(accepted, selectedHeaders, 0);
    appendLog(`[INIT] Launching headless Playwright worker…`, 'log-info');
    appendLog(`[GET] ${preset.url}1 (HTTP 200 OK)`, 'log-info');
    urlText.textContent = `${preset.url}1`;

    runTimer = setInterval(() => {
      if (idx >= accepted.length) {
        clearInterval(runTimer);
        runTimer = null;
        dupeCountEl.textContent = String(dupes);
        if (dedupe && dupes > 0) appendLog(`[DEDUPE] Removed ${dupes} duplicate domain/SKU rows`, 'log-warn');
        appendLog(`[DONE] Export ready: ${accepted.length} clean rows.`, 'log-ok');
        liveStateEl.textContent = 'DONE';
        return;
      }

      if (idx > 0 && idx % 4 === 0) {
        pageNum += 1;
        urlText.textContent = `${preset.url}${pageNum}`;
        appendLog(`[GET] ${preset.url}${pageNum} (HTTP 200 OK)`, 'log-info');
      }

      const row = accepted[idx];
      appendRow(row, selectedHeaders);
      shownCount += 1;
      renderDomCards(accepted, selectedHeaders, shownCount);
      rowCountEl.textContent = String(shownCount);
      const firstVal = row[selectedHeaders[0].key];
      appendLog(followDetail ? `[DETAIL] Parsed & enriched: ${firstVal}` : `[PARSE] Extracted row: ${firstVal}`);
      idx += 1;
    }, 110);
  }

  modeLogBtn.addEventListener('click', () => { leftMode = 'log'; syncLeftMode(); });
  modeDomBtn.addEventListener('click', () => { leftMode = 'dom'; syncLeftMode(); });

  presetSel.addEventListener('change', () => { syncSchemaBar(); runScrape({ instant: true }); });
  [depthSel, optDetail, optDedupe].forEach((el) => el.addEventListener('change', () => runScrape({ instant: true })));
  runBtn.addEventListener('click', () => runScrape({ instant: false }));
  instantBtn.addEventListener('click', () => runScrape({ instant: true }));

  copyBtn.addEventListener('click', () => {
    const isPy = document.getElementById('scraper-tab-python').getAttribute('aria-selected') === 'true';
    copyText(isPy ? pyCode.textContent : jsonCode.textContent, copyBtn, 'Copy');
  });

  downloadBtn.addEventListener('click', () => {
    downloadFile(`raymond_hu_${presetSel.value}_sample.csv`, toCsv(currentExport.headers, currentExport.rows));
  });

  syncLeftMode();
  syncSchemaBar();
  runScrape({ instant: true });

  return {
    selectPreset: (preset) => {
      if (SCRAPER_PRESETS[preset]) {
        presetSel.value = preset;
        syncSchemaBar();
        runScrape({ instant: true });
      }
    }
  };
}

/* --------------------------------------------------------------------------
   DEMO 3: EXCEL CLEANING & DIFF LAB (Local CSV Upload + Generated Pandas)
   -------------------------------------------------------------------------- */

const EXCEL_DATASETS = {
  sales: {
    headers: ['Customer', 'Date', 'Amount', 'Source File', 'Status'],
    rows: [
      { id: 1, name: '  jo** D** ', email: 'jo**@ac**.co', date: '12/3/26', amount: '$1,200 ', source: 'jan_sales.csv' },
      { id: 2, name: 'Jo** D**', email: 'jo**@ac**.co', date: '2026-03-12', amount: '1200.00', source: 'feb_sales.xlsx' },
      { id: 3, name: '  sa** sm***', email: 'sa**@no*******.io', date: 'Mar 18, 2026', amount: 'USD 850', source: 'mar_sales.csv' },
      { id: 4, name: '', email: '', date: '---', amount: '', source: 'mar_sales.csv' },
      { id: 5, name: 'AL**  ch** ', email: 'al**@bl******.dev', date: '2026/03/21', amount: '$2,400.50', source: 'mar_sales.csv' },
      { id: 6, name: 'ma*** GA****', email: 'ma***@ha****.org', date: '03-24-2026', amount: 'USD 1,450.00', source: 'mar_sales.csv' },
      { id: 7, name: 'Ma*** Ga**** ', email: 'ma***@ha****.org', date: '2026-03-24', amount: '1450', source: 'feb_sales.xlsx' },
      { id: 8, name: 'da*** k**', email: 'da***@su****.co', date: 'Mar 29, 2026', amount: '$975', source: 'mar_sales.csv' },
      { id: 9, name: '  el*** RO*****', email: 'el***@ap******.com', date: '4/2/26', amount: 'USD 3,120.25', source: 'apr_draft.csv' },
      { id: 10, name: 'N/A', email: '', date: '', amount: 'ERR', source: 'apr_draft.csv' },
      { id: 11, name: 'lu***  me*** ', email: 'lu***@cr***.io', date: '2026-04-05', amount: '$640.00', source: 'apr_draft.csv' },
      { id: 12, name: 'pr*** PA***', email: 'pr***@be****.ai', date: 'Apr 07, 2026', amount: 'USD 1,890', source: 'apr_draft.csv' },
    ],
  },
  crm: {
    headers: ['Lead Name', 'Signup Date', 'Deal Value', 'Origin Export', 'Status'],
    rows: [
      { id: 1, name: '  ol**** BE*****', email: 'ol****@fi*.co', date: '1/14/26', amount: 'USD 4,500', source: 'batch_a.csv' },
      { id: 2, name: 'ol**** be***** ', email: 'ol****@fi*.co', date: '2026-01-14', amount: '$4,500.00', source: 'form_b.csv' },
      { id: 3, name: 'et***  wr****', email: 'et***@cr***.io', date: 'Feb 03, 2026', amount: '2200', source: 'batch_a.csv' },
      { id: 4, name: '', email: '', date: '', amount: '', source: 'manual_merge.xlsx' },
      { id: 5, name: 'CH*** t**', email: 'ch***@ki*****.sg', date: '2026/02/19', amount: '$7,800 ', source: 'apac_leads.csv' },
      { id: 6, name: 'no**  mi**** ', email: 'no**@fr*****.us', date: '02-22-2026', amount: 'USD 3,250.50', source: 'manual_merge.xlsx' },
      { id: 7, name: 'ha****  L**', email: 'ha****@st****.kr', date: 'Mar 01, 2026', amount: '$1,950', source: 'apac_leads.csv' },
      { id: 8, name: 'Ha**** L**', email: 'ha****@st****.kr', date: '2026-03-01', amount: '1950.00', source: 'batch_a.csv' },
      { id: 9, name: 'ma****  va*** ', email: 'ma****@va******.co', date: '3/9/26', amount: 'USD 5,400', source: 'batch_a.csv' },
      { id: 10, name: '---', email: '', date: 'invalid', amount: '0', source: 'manual_merge.xlsx' },
    ],
  },
};

function toTitleCase(str) {
  return str
    .trim()
    .replace(/\s+/g, ' ')
    .toLowerCase()
    .split(' ')
    .map((w) => (w ? w[0].toUpperCase() + w.slice(1) : ''))
    .join(' ');
}

function normalizeExcelDate(raw) {
  const s = raw.trim();
  const months = { jan: '01', feb: '02', mar: '03', apr: '04', may: '05', jun: '06', jul: '07', aug: '08', sep: '09', oct: '10', nov: '11', dec: '12' };
  let m;
  if (/^\d{4}-\d{2}-\d{2}$/.test(s)) return { value: s, changed: false };
  if ((m = s.match(/^(\d{4})\/(\d{1,2})\/(\d{1,2})$/))) {
    return { value: `${m[1]}-${m[2].padStart(2, '0')}-${m[3].padStart(2, '0')}`, changed: true };
  }
  if ((m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{2,4})$/))) {
    const yr = m[3].length === 2 ? `20${m[3]}` : m[3];
    const first = Number(m[1]);
    const second = Number(m[2]);
    const month = first > 12 ? second : (first === 12 && second === 3 ? 3 : first);
    const day = first > 12 ? first : (first === 12 && second === 3 ? 12 : second);
    return { value: `${yr}-${String(month).padStart(2, '0')}-${String(day).padStart(2, '0')}`, changed: true };
  }
  if ((m = s.match(/^(\d{2})-(\d{2})-(\d{4})$/))) {
    return { value: `${m[3]}-${m[1]}-${m[2]}`, changed: true };
  }
  if ((m = s.match(/^([A-Za-z]{3})\s+(\d{1,2}),?\s+(\d{4})$/))) {
    return { value: `${m[3]}-${months[m[1].toLowerCase()] || '01'}-${m[2].padStart(2, '0')}`, changed: true };
  }
  return { value: s, changed: false };
}

function normalizeCurrency(raw) {
  const cleaned = raw.replace(/[^0-9.]/g, '');
  const num = Number(cleaned);
  if (!cleaned || Number.isNaN(num)) return { num: 0, display: raw, changed: false };
  const formatted = `$${num.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
  return { num, display: formatted, changed: formatted !== raw.trim() };
}

function buildPandasScript(rules) {
  const lines = [
    'import pandas as pd',
    'from pathlib import Path',
    '',
    'files = list(Path("input_csvs").glob("*.csv"))',
    'df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)',
  ];
  if (rules.dropEmpty) lines.push('df = df.dropna(subset=["name"]).query("name not in [\'N/A\', \'---\']")');
  if (rules.trimCase) lines.push('df["name"] = df["name"].astype(str).str.strip().str.replace(r"\\s+", " ", regex=True).str.title()');
  if (rules.isoDate) lines.push('df["date"] = pd.to_datetime(df["date"], format="mixed", errors="coerce").dt.strftime("%Y-%m-%d")');
  if (rules.currency) lines.push('df["amount"] = df["amount"].astype(str).str.replace(r"[^0-9.]", "", regex=True).astype(float)');
  if (rules.dedupe) lines.push('df = df.drop_duplicates(subset=["email", "date"], keep="first")');
  lines.push('', 'df.to_excel("cleaned_master.xlsx", index=False)');
  lines.push('df.to_csv("cleaned_master.csv", index=False, encoding="utf-8-sig")');
  return lines.join('\n');
}

function initExcelLab() {
  const datasetSel = document.getElementById('excel-dataset-select');
  if (!datasetSel) return { selectPreset: () => {} };
  const csvUpload = document.getElementById('excel-csv-upload');
  const ruleChecks = [...document.querySelectorAll('[data-excel-rule]')];
  const selectAllBtn = document.getElementById('excel-select-all-btn');
  const clearBtn = document.getElementById('excel-clear-rules-btn');
  const downloadBtn = document.getElementById('excel-download-btn');
  const copyPyBtn = document.getElementById('excel-copy-py-btn');
  const fxText = document.getElementById('excel-fx-text');
  const pyCode = document.getElementById('excel-python-code');

  const metricIn = document.getElementById('metric-in');
  const metricDupes = document.getElementById('metric-dupes');
  const metricDates = document.getElementById('metric-dates');
  const metricCurr = document.getElementById('metric-currency');
  const metricOut = document.getElementById('metric-out');

  const diffGrid = document.getElementById('excel-diff-grid');
  const cleanTable = document.getElementById('excel-clean-table');
  const cleanThead = document.getElementById('excel-clean-thead');
  const cleanTbody = document.getElementById('excel-clean-tbody');
  const rawThead = document.getElementById('excel-raw-thead');
  const rawTbody = document.getElementById('excel-raw-tbody');
  const excelStatus = document.getElementById('excel-table-status');

  initSortableTable(cleanTable, excelStatus);

  let latestCleanExport = { headers: [], rows: [] };

  function getRules() {
    const rules = {};
    for (const cb of ruleChecks) rules[cb.dataset.excelRule] = cb.checked;
    return rules;
  }

  function renderHeader(theadEl, headers, sortable) {
    theadEl.textContent = '';
    const tr = document.createElement('tr');
    headers.forEach((label, idx) => {
      const th = document.createElement('th');
      th.scope = 'col';
      th.dataset.type = idx === 2 ? 'number' : 'string';
      if (sortable && idx < 4) {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.setAttribute('commandfor', 'excel-clean-table');
        btn.setAttribute('command', '--sort');
        btn.setAttribute('aria-description', 'Sortable');
        btn.textContent = label;
        const icon = document.createElement('span');
        icon.className = 'sort-icon';
        icon.setAttribute('aria-hidden', 'true');
        btn.appendChild(icon);
        th.appendChild(btn);
      } else {
        th.textContent = label;
      }
      tr.appendChild(th);
    });
    theadEl.appendChild(tr);
  }

  function runPipeline() {
    const dataset = EXCEL_DATASETS[datasetSel.value];
    const rules = getRules();

    const pipes = [];
    if (rules.dropEmpty) pipes.push('.dropna(subset=["name"])');
    if (rules.trimCase) pipes.push('.pipe(trim_title_case)');
    if (rules.isoDate) pipes.push('.pipe(to_iso_date)');
    if (rules.currency) pipes.push('.pipe(parse_usd)');
    if (rules.dedupe) pipes.push('.drop_duplicates(subset=["email", "date"])');
    fxText.textContent = pipes.length ? `df${pipes.join('')}` : 'df.copy()  # No cleaning rules active';
    pyCode.textContent = buildPandasScript(rules);

    renderHeader(cleanThead, dataset.headers, true);
    renderHeader(rawThead, dataset.headers, false);

    rawTbody.textContent = '';
    cleanTbody.textContent = '';
    diffGrid.textContent = '';

    const seenKeys = new Set();
    let dupesRemoved = 0;
    let datesFixed = 0;
    let currFixed = 0;
    const cleanRows = [];

    for (const row of dataset.rows) {
      const rawTr = document.createElement('tr');
      const rawCells = [row.name || '(blank)', row.date || '(blank)', row.amount || '(blank)', row.source, 'Raw'];
      rawCells.forEach((val, idx) => {
        const td = document.createElement('td');
        td.setAttribute('data-label', dataset.headers[idx]);
        td.textContent = val;
        rawTr.appendChild(td);
      });
      rawTbody.appendChild(rawTr);

      const isCorrupt = !row.name.trim() || row.name.trim() === 'N/A' || row.name.trim() === '---' || row.amount === 'ERR';
      const beforeSummary = `"${row.name}" | "${row.date}" | "${row.amount}"`;

      if (rules.dropEmpty && isCorrupt) {
        const diff = document.createElement('div');
        diff.className = 'diff-row';
        const b = document.createElement('div');
        b.className = 'diff-before';
        b.textContent = beforeSummary;
        const arr = document.createElement('div');
        arr.className = 'diff-arrow';
        arr.textContent = '→';
        const a = document.createElement('div');
        a.className = 'diff-after diff-after--dropped';
        a.textContent = 'DROPPED (Empty / Corrupt Row)';
        diff.append(b, arr, a);
        diffGrid.appendChild(diff);
        continue;
      }

      const nameOut = rules.trimCase ? toTitleCase(row.name) : row.name;
      const dateRes = rules.isoDate ? normalizeExcelDate(row.date) : { value: row.date, changed: false };
      if (dateRes.changed) datesFixed += 1;

      const currRes = rules.currency ? normalizeCurrency(row.amount) : { num: 0, display: row.amount, changed: false };
      if (currRes.changed) currFixed += 1;

      const dedupeKey = `${(row.email || nameOut).toLowerCase()}|${dateRes.value}`;
      if (rules.dedupe && (row.email || nameOut) && seenKeys.has(dedupeKey)) {
        dupesRemoved += 1;
        const diff = document.createElement('div');
        diff.className = 'diff-row';
        const b = document.createElement('div');
        b.className = 'diff-before';
        b.textContent = `${beforeSummary} (${row.source})`;
        const arr = document.createElement('div');
        arr.className = 'diff-arrow';
        arr.textContent = '→';
        const a = document.createElement('div');
        a.className = 'diff-after diff-after--dropped';
        a.textContent = 'REMOVED (Duplicate Key)';
        diff.append(b, arr, a);
        diffGrid.appendChild(diff);
        continue;
      }
      if (row.email || nameOut) seenKeys.add(dedupeKey);

      const statusLabel = rules.trimCase && rules.isoDate && rules.currency ? 'Clean' : 'Partial';
      cleanRows.push({
        name: nameOut || '(blank)',
        date: dateRes.value || '(blank)',
        amountDisplay: currRes.display || '(blank)',
        amountNum: currRes.num,
        source: row.source,
        status: statusLabel,
      });

      const diff = document.createElement('div');
      diff.className = 'diff-row';
      const b = document.createElement('div');
      b.className = 'diff-before';
      b.textContent = beforeSummary;
      const arr = document.createElement('div');
      arr.className = 'diff-arrow';
      arr.textContent = '→';
      const a = document.createElement('div');
      a.className = 'diff-after';
      a.textContent = `${nameOut || '(blank)'} | ${dateRes.value || '(blank)'} | ${currRes.display || '(blank)'}`;
      diff.append(b, arr, a);
      diffGrid.appendChild(diff);
    }

    for (const r of cleanRows) {
      const tr = document.createElement('tr');
      const cells = [
        { label: dataset.headers[0], text: r.name },
        { label: dataset.headers[1], text: r.date, cls: 'cell-mono' },
        { label: dataset.headers[2], text: r.amountDisplay, cls: 'cell-mono', value: String(r.amountNum) },
        { label: dataset.headers[3], text: r.source },
        { label: dataset.headers[4], text: r.status, pill: r.status === 'Clean' ? 'pill-ok' : 'pill-warn' },
      ];
      for (const c of cells) {
        const td = document.createElement('td');
        td.setAttribute('data-label', c.label);
        if (c.value !== undefined) td.dataset.value = c.value;
        if (c.cls) td.className = c.cls;
        if (c.pill) {
          const span = document.createElement('span');
          span.className = `pill-status ${c.pill}`;
          span.textContent = c.text;
          td.appendChild(span);
        } else {
          td.textContent = c.text;
        }
        tr.appendChild(td);
      }
      cleanTbody.appendChild(tr);
    }

    metricIn.textContent = String(dataset.rows.length);
    metricDupes.textContent = String(dupesRemoved);
    metricDates.textContent = String(datesFixed);
    metricCurr.textContent = String(currFixed);
    metricOut.textContent = String(cleanRows.length);

    latestCleanExport = {
      headers: dataset.headers,
      rows: cleanRows.map((r) => [r.name, r.date, r.amountDisplay, r.source, r.status]),
    };
  }

  csvUpload.addEventListener('change', (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const parsed = parseCsvText(String(reader.result || ''));
      if (parsed.length < 2) return;
      const hdr = parsed[0];
      const rows = parsed.slice(1, 51).map((cols, idx) => ({
        id: idx + 1,
        name: cols[0] ?? '',
        date: cols[1] ?? '',
        amount: cols[2] ?? '',
        email: (cols[3] || cols[0] || '').toLowerCase(),
        source: file.name,
      }));
      EXCEL_DATASETS.uploaded = {
        headers: [hdr[0] || 'Column 1', hdr[1] || 'Column 2', hdr[2] || 'Column 3', 'Source File', 'Status'],
        rows,
      };
      let opt = datasetSel.querySelector('option[value="uploaded"]');
      if (!opt) {
        opt = document.createElement('option');
        opt.value = 'uploaded';
        datasetSel.appendChild(opt);
      }
      opt.textContent = `Uploaded: ${file.name} (${rows.length} rows)`;
      datasetSel.value = 'uploaded';
      runPipeline();
    };
    reader.readAsText(file);
  });

  datasetSel.addEventListener('change', runPipeline);
  ruleChecks.forEach((cb) => cb.addEventListener('change', runPipeline));
  selectAllBtn.addEventListener('click', () => { ruleChecks.forEach((cb) => { cb.checked = true; }); runPipeline(); });
  clearBtn.addEventListener('click', () => { ruleChecks.forEach((cb) => { cb.checked = false; }); runPipeline(); });
  copyPyBtn.addEventListener('click', () => copyText(pyCode.textContent, copyPyBtn, 'Copy Python'));
  downloadBtn.addEventListener('click', () => {
    downloadFile(`raymond_hu_${datasetSel.value}_cleaned.csv`, toCsv(latestCleanExport.headers, latestCleanExport.rows));
  });

  runPipeline();

  return {
    selectPreset: (preset) => {
      if (EXCEL_DATASETS[preset]) {
        datasetSel.value = preset;
        runPipeline();
      }
    }
  };
}

/* --------------------------------------------------------------------------
   ROI & Scope Estimator + Brief Dialog
   -------------------------------------------------------------------------- */

function initEstimatorAndDialog() {
  const itemsInput = document.getElementById('roi-items');
  if (!itemsInput) return;
  const minsInput = document.getElementById('roi-mins');
  const itemsOut = document.getElementById('roi-items-val');
  const minsOut = document.getElementById('roi-mins-val');
  const hoursMonthEl = document.getElementById('roi-hours-month');
  const hoursYearEl = document.getElementById('roi-hours-year');
  const runtimeEl = document.getElementById('roi-runtime');
  const tierEl = document.getElementById('roi-tier');
  const applyBtn = document.getElementById('roi-apply-btn');

  const dialog = document.getElementById('sample-dialog');
  const openBtns = [...document.querySelectorAll('[data-open-sample-modal]')];
  const closeBtn = document.getElementById('brief-close-btn');
  const copyBtn = document.getElementById('brief-copy-btn');
  const serviceEl = document.getElementById('brief-service');
  const formatEl = document.getElementById('brief-format');
  const volumeEl = document.getElementById('brief-volume');
  const colsEl = document.getElementById('brief-columns');
  const outputEl = document.getElementById('brief-output');
  const statusEl = document.getElementById('brief-status');

  function getDeliveryMode() {
    return document.querySelector('input[name="deliveryMode"]:checked')?.value || 'One-Time Clean Data';
  }

  function updateRoi() {
    const items = Number(itemsInput.value);
    const mins = Number(minsInput.value);
    const mode = getDeliveryMode();
    const hoursMonth = (items * mins) / 60;
    const hoursYear = Math.round(hoursMonth * 12);
    const sec = Math.max(4, Math.round(items * 0.07));

    itemsOut.textContent = `${items} items`;
    minsOut.textContent = `${mins} min`;
    hoursMonthEl.textContent = hoursMonth.toFixed(1);
    hoursYearEl.textContent = `${hoursYear.toLocaleString('en-US')} hrs/yr`;
    runtimeEl.textContent = `~${sec} sec`;
    tierEl.textContent = mode.includes('Automated')
      ? 'Automation Pro'
      : mode.includes('Script') || items > 300
        ? 'Standard Script'
        : 'Starter Delivery';
  }

  function updateBrief() {
    outputEl.value = [
      'Hi Raymond,',
      `I need help with: ${serviceEl.value}`,
      `- Estimated Volume: ${volumeEl.value.trim() || 'TBD'}`,
      `- Target Output Format: ${formatEl.value}`,
      `- Required Columns / Notes: ${colsEl.value.trim() || 'TBD'}`,
      'Could you confirm if you can share a free 20-row sample preview first? Thanks!',
    ].join('\n');
  }

  [itemsInput, minsInput].forEach((el) => el.addEventListener('input', updateRoi));
  document.querySelectorAll('input[name="deliveryMode"]').forEach((r) => r.addEventListener('change', updateRoi));

  applyBtn.addEventListener('click', () => {
    const mode = getDeliveryMode();
    volumeEl.value = `${itemsInput.value} items/month (~${hoursMonthEl.textContent} hrs manual work)`;
    if (mode.includes('Script') || mode.includes('Automated')) {
      formatEl.value = 'JSON + Reusable Python Script';
    } else {
      formatEl.value = 'Formatted Excel (.xlsx)';
    }
    updateBrief();
    statusEl.textContent = '';
    dialog.showModal();
  });

  openBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      if (btn.dataset.prefillService) serviceEl.value = btn.dataset.prefillService;
      updateBrief();
      statusEl.textContent = '';
      dialog.showModal();
    });
  });

  closeBtn.addEventListener('click', () => dialog.close());

  [serviceEl, formatEl, volumeEl, colsEl].forEach((el) => {
    el.addEventListener('input', updateBrief);
    el.addEventListener('change', updateBrief);
  });

  copyBtn.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(outputEl.value);
      statusEl.textContent = 'Brief copied! Paste it into Fiverr, Upwork, or email.';
    } catch {
      outputEl.select();
      statusEl.textContent = 'Select the text above and press Ctrl+C / Cmd+C to copy.';
    }
  });

  updateRoi();
}

/* --------------------------------------------------------------------------
   Boot
   -------------------------------------------------------------------------- */

function boot() {
  initNavbar();
  document.querySelectorAll('[focusgroup^="tablist"]').forEach(initTabs);
  const pdfApi = initPdfStudio();
  const scraperApi = initScraperConsole();
  const excelApi = initExcelLab();

  initCaseStudies({
    onJumpPreset: (studio, preset) => {
      if (studio === 'pdf') pdfApi.selectPreset(preset);
      else if (studio === 'scraper') scraperApi.selectPreset(preset);
      else if (studio === 'excel') excelApi.selectPreset(preset);
    }
  });

  initEstimatorAndDialog();
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', boot);
} else {
  boot();
}
})();
