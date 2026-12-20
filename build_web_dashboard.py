"""Builds dashboard.html: the interactive dashboard as one standalone file (double-click to open).
It combines the page in web-dashboard/index.html with the clean data from data/*.csv and a small
data layer. Needs internet once to load d3 from cdnjs.  Run after clean_reference.py:
    python3 build_web_dashboard.py"""
import base64, io, json, pathlib, zipfile

ROOT = pathlib.Path(__file__).parent
page = (ROOT / "web-dashboard" / "index.html").read_text(encoding="utf-8")
datasets = {"nat": "national_monthly.csv", "regions": "regions_latest.csv", "gdp": "gdp_quarterly.csv",
            "hunger": "hunger_sws.csv", "events": "rice_policy_events.csv", "fx": "fx_monthly.csv", "fx_daily": "fx_daily.csv", "bsp": "bsp_outlook.csv", "updated": "last_updated.csv"}
csv = {k: (ROOT / "data" / f).read_text(encoding="utf-8") for k, f in datasets.items()}
assert all(len(v.splitlines()) > 1 for k, v in csv.items() if k != "fx_daily"), "a data file is empty - run clean_reference.py"

TOKENS = """
:root { color-scheme: light dark;
  --font-sans: "Segoe UI", system-ui, -apple-system, sans-serif;
  --ui-font-size-caption: 12px; --ui-font-size-body: 15px; --ui-font-size-heading: 18px; --ui-font-size-title: 30px; --ui-font-weight-medium: 550;
  --ui-gap-xs: 4px; --ui-gap-sm: 8px; --ui-gap-md: 14px; --ui-gap-lg: 22px; --ui-gap-xl: 36px;
  --ui-pad-xs: 4px; --ui-pad-sm: 8px; --ui-pad-lg: 18px; --ui-radius: 10px; --ui-dur-slow: .3s;
  --color-fg: #14171f; --color-fg-muted: #555c6b; --color-bg: #eef1f6; --color-panel: #fafbfd; --color-border-line: #d5dae4;
  --color-ok: #2f7d32; --color-warn: #a15c07; --color-bad: #b3261e;
  --ui-chart-grid: #e4e8f0; --ui-chart-axis: #b9c0ce; --ui-chart-reference: #737c8e; --ui-chart-muted: #a6aebd; --ui-chart-status-critical: #c0392b;
  --ui-surface-popover: #ffffff; --ui-border: #d5dae4; --ui-shadow-popover: 0 1px 2px rgba(20,23,31,.08), 0 4px 12px rgba(20,23,31,.1), 0 16px 32px rgba(20,23,31,.1); --ui-text-secondary: #555c6b; }
@media (prefers-color-scheme: dark) { :root {
  --color-fg: #f1f3f8; --color-fg-muted: #a9b1c0; --color-bg: #14171f; --color-panel: #1f232d; --color-border-line: #3d4452;
  --color-ok: #7fb58a; --color-bad: #d98f89; --ui-chart-grid: #2f3542; --ui-chart-axis: #4c5566; --ui-chart-reference: #8a93a5;
  --ui-chart-muted: #6a7386; --ui-chart-status-critical: #e5695e; --ui-surface-popover: #262b36; --ui-border: #3d4452; --ui-text-secondary: #a9b1c0; } }
body { margin: 0; background: var(--color-bg); color: var(--color-fg); }
#dash-root { padding: 24px 16px; }
.dash-skeleton { color: transparent !important; background: var(--ui-chart-grid); border-radius: 6px; }
"""

# Data layer: serves the embedded CSV rows to the page and runs its calculated tables.
DATA_LAYER = """
const RAW = %s;
const calcs = {}, listeners = [], cache = {};
window.dash = {
  colors: matchMedia('(prefers-color-scheme: dark)').matches
    ? ['#e58da5', '#8aa0d8', '#7fb58a', '#9aa6b8', '#c9ab78', '#7bb4c6', '#a9b1c0', '#a9b27a']
    : ['#cb1861', '#2563EB', '#15803D', '#475569', '#A16207', '#0E7490', '#6B7280', '#4D7C0F'],
  calc(id, o) { calcs[id] = o; },
  loader() {},
  data(id) {
    if (cache[id]) return cache[id];
    if (RAW[id] != null) return (cache[id] = { status: 'ok', data: d3.csvParse(RAW[id]), refreshing: false, meta: [] });
    const c = calcs[id];
    if (!c) return { status: 'missing', data: [], meta: [] };
    try { return (cache[id] = { status: 'ok', data: c.fn(...c.inputs.map(i => this.data(i).data)), refreshing: false, meta: [] }); }
    catch (e) { console.error(id, e); return { status: 'error', data: [], message: String(e), meta: [] }; }
  },
  onData(fn) { listeners.push(fn); },
  setLink(name) { history.replaceState(null, '', '#' + name); },
  params() { return {}; }, setParams() {}, resetParams() {}, refresh() {}
};
let t;
const run = () => listeners.forEach(fn => fn());
addEventListener('load', run);
addEventListener('resize', () => { clearTimeout(t); t = setTimeout(run, 150); });
"""

# ---- Downloads: the Power BI project (zip) and the raw Excel, embedded so the buttons work offline ----
ZIP_NAME = "FoodAffordabilityPH_PowerBI.zip"
bundle = ["powerbi", "raw/ph_food_economy_raw.xlsx", "theme.json", "logo.svg", "measures.dax", "power_query.m", "README.md"]
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
    for item in bundle:
        src = ROOT / item
        assert src.exists(), f"missing {item} - run build_pbip.py / extract_data.py first"
        for f in sorted([src] if src.is_file() else (p for p in src.rglob("*") if p.is_file())):
            info = zipfile.ZipInfo(f"food-affordability-powerbi/{f.relative_to(ROOT).as_posix()}", (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, f.read_bytes())
zip_bytes = buf.getvalue()
assert zipfile.ZipFile(io.BytesIO(zip_bytes)).testzip() is None
assert any(n.endswith(".pbip") for n in zipfile.ZipFile(io.BytesIO(zip_bytes)).namelist())
(ROOT / "downloads").mkdir(exist_ok=True)
(ROOT / "downloads" / ZIP_NAME).write_bytes(zip_bytes)
xlsx_bytes = (ROOT / "raw" / "ph_food_economy_raw.xlsx").read_bytes()
files = {"pbip": (ZIP_NAME, "application/zip", zip_bytes),
         "xlsx": ("ph_food_economy_raw.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", xlsx_bytes)}

DOWNLOAD_BAR = """
<div class="dl-bar" role="group" aria-label="Downloads">
  <button class="dl-btn dl-primary" data-file="pbip">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11m0 0-4-4m4 4 4-4M5 19h14"/></svg>
    Download Power BI project (.pbip) <span class="dl-size">%s</span></button>
  <button class="dl-btn" data-file="xlsx">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11m0 0-4-4m4 4 4-4M5 19h14"/></svg>
    Download raw data (Excel) <span class="dl-size">%s</span></button>
  <span class="dl-note">Unzip, then open <b>powerbi/FoodAffordabilityPH.pbip</b> in Power BI Desktop (Windows). Steps are in README.md.</span>
</div>"""
kb = lambda b: f"{max(1, round(len(b) / 1024))} KB"
DOWNLOAD_CSS = """
.dl-bar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; margin: 0 0 var(--ui-gap-md); font-family: var(--font-sans); }
.dl-btn { display: inline-flex; align-items: center; gap: 6px; font: inherit; font-size: 14px; color: var(--color-fg); background: var(--color-panel);
  border: 1px solid transparent; border-radius: 8px; padding: 8px 20px; cursor: pointer; }
@media (hover: hover) and (pointer: fine) { .dl-btn:hover { border-color: var(--color-fg-muted); } }
.dl-btn:focus-visible { outline: 2px solid #cb1861; outline-offset: 2px; }
.dl-primary { background: #cb1861; border-color: #cb1861; color: #fff0f5; }
@media (hover: hover) and (pointer: fine) { .dl-primary:hover { background: #a3124d; border-color: #a3124d; } }
@media (prefers-color-scheme: dark) { .dl-primary { background: #a34467; border-color: #a34467; } }
.dl-btn svg { width: 16px; height: 16px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.dl-size { opacity: .75; font-size: 12px; }
.dl-note { font-size: 12px; color: var(--color-fg-muted); }
"""
DOWNLOAD_JS = """
const FILES = %s;
document.addEventListener('click', e => {
  const b = e.target.closest('.dl-btn');
  if (!b) return;
  const [name, type, data] = FILES[b.dataset.file];
  const bytes = Uint8Array.from(atob(data), c => c.charCodeAt(0));
  const url = URL.createObjectURL(new Blob([bytes], { type }));
  const a = Object.assign(document.createElement('a'), { href: url, download: name });
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
""" % json.dumps({k: [n, t, base64.b64encode(b).decode()] for k, (n, t, b) in files.items()})

anchor = "same pages, measures and slicers as the Power BI report</p>"
assert page.count(anchor) == 1, "download bar anchor not found in web-dashboard/index.html"
page = page.replace(anchor, anchor + DOWNLOAD_BAR % (kb(zip_bytes), kb(xlsx_bytes)))

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Food Affordability PH 2026</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script>
<style>{TOKENS}{DOWNLOAD_CSS}</style>
<script>{DATA_LAYER % json.dumps(csv)}</script>
</head><body><div id="dash-root">
{page}
</div>
<script>{DOWNLOAD_JS}</script>
</body></html>
"""
(ROOT / "dashboard.html").write_text(html, encoding="utf-8")
print(f"wrote dashboard.html ({len(html) // 1024} KB) with", ", ".join(f"{k}: {len(v.splitlines()) - 1} rows" for k, v in csv.items()))
