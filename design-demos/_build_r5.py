#!/usr/bin/env python3
# Assembles r5-editorial.html from real prototype CSS + sidebar + icons.
import pathlib

base = pathlib.Path(__file__).resolve().parent
style = pathlib.Path("/tmp/p_style.html").read_text()
icon = pathlib.Path("/tmp/p_icon.js").read_text()
sidebar = pathlib.Path("/tmp/p_sidebar.html").read_text()

# ---- helpers ---------------------------------------------------------------
def ic(key, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<span{c} data-ic="{key}"></span>'

# 2-letter initials tile
def tile(initials, color):
    return (f'<span class="r5-tile" style="background:{color}">{initials}</span>')

# Game palette — calm, all within token family (orange/teal/blue/green/etc are
# only used as small initial tiles; main accent stays orange). Honest initials.
GAMES = [
    ("NT", "Nghich Thuy Han", "Game Studio Dreamers", "#F05A22"),
    ("L2", "Lineage 2 Mobile", "NC Soft & VNGG", "#1677ff"),
    ("JX", "JX1 Castle Siege", "Game Studio 1", "#52c41a"),
    ("DL", "Dau La Mini", "Fast Game Studio", "#faad14"),
    ("KT", "Kiem The Origin", "Game Studio 1", "#D8410F"),
    ("VL", "Vo Lam Truyen Ky", "VNGGames", "#8c8c8c"),
]

# ---- 1. SLIM HEADER --------------------------------------------------------
chips = ["Why did NTH revenue drop?", "Compare DAU across games", "Build a retention dashboard"]
chip_html = "".join(f'<button class="r5-chip">{c}</button>' for c in chips)

header = f"""
<header class="r5-head">
  <div class="r5-eyebrow">Tuesday, 30 June 2026 · Good afternoon</div>
  <h1 class="r5-h1">Welcome back, vyvhy</h1>
  <p class="r5-lede">Your portfolio at a glance — five games tracked, one pipeline needs attention.</p>
  <div class="r5-searchrow">
    <div class="r5-search">{ic('search','r5-search-ic')}<input placeholder="Search dashboards, metrics, games, datasets…"></div>
    <button class="r5-ask">{ic('sparkle')}<span>Ask AI</span></button>
  </div>
  <div class="r5-chips">{chip_html}</div>
</header>
"""

# ---- 2a. AI DAILY SUMMARY (list-led, hairline dividers, severity dots) ------
SUMMARY = [
    ("error", "JX1 · pipeline delay", "payment_log 2h late vs 06:00 cron — DAG jx1_payment retrying; revenue may be partial."),
    ("warning", "Gunny Origin · retention drop", "D7 −5pt WoW (17%); early churn from 6/28 UA burst."),
    ("warning", "NTH · revenue −16.8%", "Concentrated in SEA pack; ARPPU −22.6%."),
    ("ok", "Lineage 2 Mobile · healthy", "DAU +4%, revenue +5.2%, crash-free 99.0%."),
    ("info", "Logs", "7 tracked · 3 passed · 2 missing (1 resolved) · 1 awaiting."),
]
sum_rows = "".join(
    f"""<li class="r5-sum r5-sum-{sev}">
      <span class="r5-dot"></span>
      <div class="r5-sum-tx"><b>{title}</b><span>{body}</span></div>
    </li>""" for sev, title, body in SUMMARY
)
ai_summary = f"""
<section class="r5-block">
  <div class="r5-sec-h">
    <h2>AI daily summary</h2>
    <span class="r5-sec-meta">{ic('calendar')} 30 Jun · 07:00</span>
  </div>
  <ul class="r5-sum-list">{sum_rows}</ul>
</section>
"""

# ---- 2b. KEY METRICS (game switcher + KPIs) --------------------------------
KPIS = [
    ("DAU", "803,230", "up", "13.1%"),
    ("Revenue", "5.75B", "down", "16.8%"),
    ("NRU", "187,125", "down", "26.7%"),
    ("D7 Retention", "31.4%", "up", "2.1%"),
    ("ARPPU", "387.64K", "down", "22.6%"),
    ("Crash-free", "99.6%", "up", "0.1pt"),
]
def arrow(d):
    return "▲" if d == "up" else "▼"
kpi_html = "".join(
    f"""<div class="r5-kpi">
      <div class="r5-kpi-l">{label}</div>
      <div class="r5-kpi-v">{val}</div>
      <div class="r5-kpi-c r5-{d}">{arrow(d)} {chg}</div>
    </div>""" for label, val, d, chg in KPIS
)
gsel = "".join(
    f'<option{" selected" if i==0 else ""}>{name}</option>' for i,(_,name,_,_) in enumerate(GAMES)
)
key_metrics = f"""
<section class="r5-block">
  <div class="r5-sec-h">
    <h2>Key metrics</h2>
    <div class="r5-gameswitch">
      {tile('NT', '#F05A22')}
      <select class="r5-gamesel">{gsel}</select>
      <span class="r5-sec-meta">Yesterday vs prior day</span>
    </div>
  </div>
  <div class="r5-kpis">{kpi_html}</div>
</section>
"""

# ---- 2c. RECENT VIEWS ------------------------------------------------------
RECENT = [
    ("My Game Overview", "Dashboard", "just now", "dashboard"),
    ("Cube Playground", "App", "51m", "code"),
    ("Nghich Thuy Han", "Game", "36m", "game"),
    ("D7 Retention", "Metric", "3h", "barchart"),
]
recent_html = "".join(
    f"""<li class="r5-recent">
      <span class="r5-recent-ic">{ic(icon_key)}</span>
      <span class="r5-recent-nm">{nm}</span>
      <span class="r5-recent-ty">{ty}</span>
      <span class="r5-recent-tm">{tm}</span>
    </li>""" for nm, ty, tm, icon_key in RECENT
)
recent = f"""
<section class="r5-block">
  <div class="r5-sec-h"><h2>Recent views</h2><a class="r5-link">View all</a></div>
  <ul class="r5-recent-list">{recent_html}</ul>
</section>
"""

MAIN_COL = header + ai_summary + key_metrics + recent

# ---- STICKY RAIL -----------------------------------------------------------
FAV = [
    ("KP", "KPI Overview — NTH", "Nghich Thuy Han", "#F05A22"),
    ("RV", "Revenue Deep-dive", "Lineage 2 Mobile", "#1677ff"),
    ("RC", "Retention Cohort", "JX1 Castle Siege", "#52c41a"),
    ("OP", "Operation", "GS1 workspace", "#8c8c8c"),
]
fav_html = "".join(
    f"""<li class="r5-fav">
      {tile(ini, col)}
      <div class="r5-fav-tx"><b>{nm}</b><small>{sub}</small></div>
      <span class="r5-fav-star">{ic('star')}</span>
    </li>""" for ini, nm, sub, col in FAV
)

QUICK = [
    ("plus", "New dashboard"),
    ("n_gd2", "Open Game Dashboard 2.0"),
    ("n_import", "Import config"),
    ("sparkle", "Ask AI a question"),
]
quick_html = "".join(
    f'<button class="r5-quick">{ic(qk)}<span>{lbl}</span></button>' for qk, lbl in QUICK
)

jump_html = "".join(
    f'<option{" selected" if i==0 else ""}>{name}</option>' for i,(_,name,_,_) in enumerate(GAMES)
)

rail = f"""
<aside class="r5-rail">
  <section class="r5-railcard">
    <div class="r5-rail-h"><h3>Favourite dashboards</h3><a class="r5-link">Edit</a></div>
    <ul class="r5-fav-list">{fav_html}</ul>
  </section>
  <section class="r5-railcard">
    <div class="r5-rail-h"><h3>Quick actions</h3></div>
    <div class="r5-quick-list">{quick_html}</div>
  </section>
  <section class="r5-railcard">
    <div class="r5-rail-h"><h3>Jump to a game</h3></div>
    <div class="r5-jump">
      {ic('game','r5-jump-ic')}
      <select class="r5-jumpsel">{jump_html}</select>
    </div>
    <p class="r5-jump-hint">12 games available · 52 in catalog</p>
  </section>
</aside>
"""

# ---- 3. FULL-WIDTH BELOW ---------------------------------------------------
# Explore by data type
EXPLORE = [
    ("dashboard", "Dashboards", "Curated & published views", "124"),
    ("barchart", "Metrics", "Reusable measure library", "86"),
    ("grid", "Datasets / Tables", "Cubes & semantic tables", "340"),
    ("game", "Games", "Tracked of total catalog", "12/52"),
    ("manage", "Data Wiki", "Definitions & docs", "30"),
]
explore_html = "".join(
    f"""<a class="r5-xtile">
      <span class="r5-xic">{ic(k)}</span>
      <span class="r5-xtx"><b>{nm}</b><small>{sub}</small></span>
      <span class="r5-xn">{n}</span>
    </a>""" for k, nm, sub, n in EXPLORE
)
explore = f"""
<section class="r5-wide">
  <div class="r5-sec-h"><h2>Explore by data type</h2><span class="r5-sec-meta">Browse the full data foundation</span></div>
  <div class="r5-xgrid">{explore_html}</div>
</section>
"""

# Your games (6 + Show all 12)
games_html = "".join(
    f"""<a class="r5-game">
      {tile(ini, col)}
      <div class="r5-game-tx"><b>{nm}</b><small>{studio}</small></div>
    </a>""" for ini, nm, studio, col in GAMES
)
games = f"""
<section class="r5-wide">
  <div class="r5-sec-h"><h2>Your games</h2><a class="r5-link">Show all 12</a></div>
  <div class="r5-game-grid">{games_html}</div>
</section>
"""

# Data apps
APPS = [
    ("code", "Cube Playground", "Explore semantic cubes"),
    ("barchart", "pLTV Explorer", "Predicted lifetime value"),
    ("n_monitor", "S2S Tracker", "Server-to-server events"),
    ("manage", "SDK Inspector", "SDK integration health"),
    ("grid", "Semantic Layer", "Governed metric definitions"),
    ("sparkle", "MCP Tools", "AI agent connectors"),
]
apps_html = "".join(
    f"""<a class="r5-app">
      <span class="r5-app-ic">{ic(k)}</span>
      <div class="r5-app-tx"><b>{nm}</b><small>{sub}</small></div>
    </a>""" for k, nm, sub in APPS
)
apps = f"""
<section class="r5-wide">
  <div class="r5-sec-h"><h2>Data apps</h2><span class="r5-sec-meta">Live & vibe-coded tools</span></div>
  <div class="r5-app-grid">{apps_html}</div>
</section>
"""

WIDE = explore + games + apps

# ---- EXTRA STYLE (layout / craft only — tokens only) -----------------------
extra = """
<style>
/* ===== R5 Editorial — layout & craft only (design-system tokens only) ===== */
.home2.nexus{background:#fff}
.r5{--col:860px;--rail:300px;--gap:40px;--hair:#f0f0f0}
.r5 *{text-wrap:pretty}
.r5{max-width:calc(var(--col) + var(--rail) + var(--gap));margin:0 auto}

/* two-column: main + sticky rail */
.r5-top{display:grid;grid-template-columns:minmax(0,var(--col)) var(--rail);gap:var(--gap);align-items:start}
.r5-main{min-width:0}
.r5-rail{position:sticky;top:24px;display:flex;flex-direction:column;gap:20px}
@media(max-width:1080px){
  .r5-top{grid-template-columns:1fr}
  .r5-rail{position:static;flex-direction:row;flex-wrap:wrap}
  .r5-rail>*{flex:1;min-width:240px}
}

/* ---- slim header ---- */
.r5-head{padding:14px 0 30px;border-bottom:1px solid var(--hair);margin-bottom:34px}
.r5-eyebrow{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:rgba(0,0,0,.45)}
.r5-h1{margin:10px 0 6px;font-size:34px;font-weight:700;letter-spacing:-.02em;color:rgba(0,0,0,.88);line-height:1.1}
.r5-lede{margin:0 0 22px;font-size:16px;line-height:1.6;color:rgba(0,0,0,.65);max-width:560px}
.r5-searchrow{display:flex;gap:10px;align-items:stretch}
.r5-search{flex:1;display:flex;align-items:center;gap:10px;height:46px;padding:0 16px;border:1px solid var(--border);border-radius:8px;background:#fff}
.r5-search:focus-within{border-color:var(--primary)}
.r5-search-ic{width:17px;height:17px;color:rgba(0,0,0,.45);flex-shrink:0;display:inline-flex}
.r5-search input{flex:1;border:0;outline:0;font:inherit;font-size:15px;color:rgba(0,0,0,.88);background:none}
.r5-search input::placeholder{color:rgba(0,0,0,.45)}
.r5-ask{display:inline-flex;align-items:center;gap:8px;height:46px;padding:0 20px;border:0;border-radius:8px;background:var(--primary);color:#fff;font:inherit;font-size:14px;font-weight:600;cursor:pointer}
.r5-ask:hover{background:var(--primaryHover)}
.r5-ask span{display:inline-flex}.r5-ask [data-ic]{width:16px;height:16px;display:inline-flex}
.r5-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.r5-chip{padding:7px 14px;border:1px solid var(--border);border-radius:999px;background:#fff;font:inherit;font-size:13px;color:rgba(0,0,0,.65);cursor:pointer}
.r5-chip:hover{border-color:var(--primary);color:var(--primary)}

/* ---- section rhythm ---- */
.r5-block{margin-bottom:40px}
.r5-sec-h{display:flex;align-items:baseline;gap:14px;margin-bottom:18px}
.r5-sec-h h2{margin:0;font-size:13px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:rgba(0,0,0,.45)}
.r5-sec-meta{font-size:13px;color:rgba(0,0,0,.45);display:inline-flex;align-items:center;gap:6px}
.r5-sec-meta [data-ic]{width:13px;height:13px;display:inline-flex}
.r5-sec-h .r5-link{margin-left:auto}
.r5-link{font-size:13px;font-weight:600;color:var(--primary);cursor:pointer;text-decoration:none}
.r5-link:hover{text-decoration:underline}

/* ---- AI summary: list-led, hairline dividers, severity dots ---- */
.r5-sum-list{list-style:none;margin:0;padding:0}
.r5-sum{display:flex;gap:14px;padding:16px 2px;border-top:1px solid var(--hair)}
.r5-sum:first-child{border-top:0;padding-top:0}
.r5-dot{width:8px;height:8px;border-radius:50%;flex-shrink:0;margin-top:6px;background:rgba(0,0,0,.25)}
.r5-sum-error .r5-dot{background:var(--red)}
.r5-sum-warning .r5-dot{background:var(--warning,#faad14)}
.r5-sum-ok .r5-dot{background:var(--green)}
.r5-sum-info .r5-dot{background:#1677ff}
.r5-sum-tx{min-width:0}
.r5-sum-tx b{display:block;font-size:14px;font-weight:600;color:rgba(0,0,0,.88);margin-bottom:3px}
.r5-sum-tx span{font-size:13.5px;line-height:1.6;color:rgba(0,0,0,.65)}

/* ---- Key metrics ---- */
.r5-gameswitch{display:inline-flex;align-items:center;gap:10px}
.r5-tile{width:26px;height:26px;border-radius:6px;display:inline-flex;align-items:center;justify-content:center;
  color:#fff;font-size:11px;font-weight:700;letter-spacing:.02em;flex-shrink:0}
.r5-gamesel,.r5-jumpsel{border:0;background:none;font:inherit;font-size:14px;font-weight:600;color:rgba(0,0,0,.88);cursor:pointer;padding:2px 0}
.r5-kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid var(--hair);border-radius:8px;overflow:hidden}
@media(max-width:560px){.r5-kpis{grid-template-columns:repeat(2,1fr)}}
.r5-kpi{padding:18px 20px;border-right:1px solid var(--hair);border-bottom:1px solid var(--hair)}
.r5-kpi:nth-child(3n){border-right:0}
.r5-kpi:nth-last-child(-n+3){border-bottom:0}
.r5-kpi-l{font-size:12px;font-weight:600;color:rgba(0,0,0,.45);margin-bottom:8px}
.r5-kpi-v{font-size:26px;font-weight:700;letter-spacing:-.01em;color:rgba(0,0,0,.88);line-height:1.1;font-variant-numeric:tabular-nums}
.r5-kpi-c{margin-top:6px;font-size:13px;font-weight:600;font-variant-numeric:tabular-nums}
.r5-up{color:var(--green)}.r5-down{color:var(--red)}

/* ---- Recent views ---- */
.r5-recent-list{list-style:none;margin:0;padding:0}
.r5-recent{display:flex;align-items:center;gap:14px;padding:13px 2px;border-top:1px solid var(--hair);cursor:pointer}
.r5-recent:first-child{border-top:0}
.r5-recent:hover .r5-recent-nm{color:var(--primary)}
.r5-recent-ic{width:30px;height:30px;border-radius:6px;border:1px solid var(--hair);display:inline-flex;align-items:center;justify-content:center;color:rgba(0,0,0,.65);flex-shrink:0}
.r5-recent-ic [data-ic]{width:15px;height:15px;display:inline-flex}
.r5-recent-nm{flex:1;font-size:14px;font-weight:600;color:rgba(0,0,0,.88)}
.r5-recent-ty{font-size:12px;font-weight:600;color:rgba(0,0,0,.45)}
.r5-recent-tm{font-size:12px;color:rgba(0,0,0,.45);min-width:56px;text-align:right;font-variant-numeric:tabular-nums}

/* ---- Sticky rail cards ---- */
.r5-railcard{border:1px solid var(--border);border-radius:8px;padding:18px 18px 20px;background:#fff}
.r5-rail-h{display:flex;align-items:baseline;margin-bottom:14px}
.r5-rail-h h3{margin:0;font-size:13px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:rgba(0,0,0,.45)}
.r5-rail-h .r5-link{margin-left:auto}
.r5-fav-list{list-style:none;margin:0;padding:0}
.r5-fav{display:flex;align-items:center;gap:12px;padding:11px 0;border-top:1px solid var(--hair);cursor:pointer}
.r5-fav:first-child{border-top:0}
.r5-fav .r5-tile{width:34px;height:34px;border-radius:8px;font-size:12px}
.r5-fav-tx{min-width:0;flex:1}
.r5-fav-tx b{display:block;font-size:13.5px;font-weight:600;color:rgba(0,0,0,.88);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.r5-fav-tx small{font-size:12px;color:rgba(0,0,0,.45)}
.r5-fav-star{width:14px;height:14px;color:var(--warning,#faad14);flex-shrink:0;display:inline-flex}
.r5-fav:hover b{color:var(--primary)}
.r5-quick-list{display:flex;flex-direction:column;gap:4px}
.r5-quick{display:flex;align-items:center;gap:11px;width:100%;padding:10px 10px;border:0;border-radius:8px;background:none;font:inherit;font-size:13.5px;font-weight:500;color:rgba(0,0,0,.65);cursor:pointer;text-align:left}
.r5-quick:hover{background:#f5f5f5;color:var(--primary)}
.r5-quick [data-ic]{width:16px;height:16px;display:inline-flex;color:var(--primary);flex-shrink:0}
.r5-jump{display:flex;align-items:center;gap:10px;height:42px;padding:0 14px;border:1px solid var(--border);border-radius:8px}
.r5-jump-ic{width:17px;height:17px;color:rgba(0,0,0,.45);display:inline-flex;flex-shrink:0}
.r5-jumpsel{flex:1}
.r5-jump-hint{margin:10px 2px 0;font-size:12px;color:rgba(0,0,0,.45)}

/* ---- full-width below ---- */
.r5-wide{margin-top:44px;padding-top:40px;border-top:1px solid var(--hair)}
.r5-wide:first-child{border-top:0}
.r5-xgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px}
.r5-xtile{display:flex;align-items:center;gap:14px;padding:16px;border:1px solid var(--border);border-radius:8px;background:#fff;cursor:pointer;text-decoration:none;transition:.15s}
.r5-xtile:hover{border-color:var(--primary)}
.r5-xic{width:40px;height:40px;border-radius:8px;background:#FDEAE3;color:var(--primary);display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}
.r5-xic [data-ic]{width:20px;height:20px;display:inline-flex}
.r5-xtx{flex:1;min-width:0}
.r5-xtx b{display:block;font-size:14px;font-weight:600;color:rgba(0,0,0,.88)}
.r5-xtx small{font-size:12.5px;color:rgba(0,0,0,.45)}
.r5-xn{font-size:13px;font-weight:700;color:rgba(0,0,0,.45);font-variant-numeric:tabular-nums;flex-shrink:0}

.r5-game-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.r5-game{display:flex;align-items:center;gap:14px;padding:14px 16px;border:1px solid var(--border);border-radius:8px;background:#fff;cursor:pointer;text-decoration:none;transition:.15s}
.r5-game:hover{border-color:var(--primary)}
.r5-game .r5-tile{width:42px;height:42px;border-radius:8px;font-size:15px}
.r5-game-tx{min-width:0}
.r5-game-tx b{display:block;font-size:14px;font-weight:600;color:rgba(0,0,0,.88);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.r5-game-tx small{font-size:12.5px;color:rgba(0,0,0,.45)}

.r5-app-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px}
.r5-app{display:flex;align-items:center;gap:14px;padding:15px 16px;border:1px solid var(--border);border-radius:8px;background:#fff;cursor:pointer;text-decoration:none;transition:.15s}
.r5-app:hover{border-color:var(--primary)}
.r5-app-ic{width:40px;height:40px;border-radius:8px;border:1px solid var(--hair);color:rgba(0,0,0,.65);display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}
.r5-app-ic [data-ic]{width:19px;height:19px;display:inline-flex}
.r5-app-tx{min-width:0}
.r5-app-tx b{display:block;font-size:14px;font-weight:600;color:rgba(0,0,0,.88)}
.r5-app-tx small{font-size:12.5px;color:rgba(0,0,0,.45)}
</style>
"""

HOME = f"""<div class="r5">
  <div class="r5-top">
    <div class="r5-main">{MAIN_COL}</div>
    {rail}
  </div>
  {WIDE}
</div>"""

js = """
function paintIcons(root){(root||document).querySelectorAll('[data-ic]').forEach(function(e){
  var k=e.getAttribute('data-ic'); if(ICON[k]) e.innerHTML=ICON[k];
});}
"""

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Analytics Home — Editorial (R5)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{style}
{extra}
</head>
<body>
<div class="app">
{sidebar}
<div class="main">
<div id="root" style="flex:1;display:flex;flex-direction:column;min-height:0">
<div class="home2 nexus" style="padding:18px 24px 60px">
{HOME}
</div>
</div>
</div>
</div>
<script>
{icon}
{js}
function toggleSidebar(){{document.querySelector('.sidebar').classList.toggle('collapsed');}}
function navSecToggle(s){{var el=document.querySelector('.nav-sec[data-sec="'+s+'"]');if(el)el.classList.toggle('col');}}
function accountToggle(){{}}
paintIcons();
</script>
</body>
</html>
"""

out = base / "r5-editorial.html"
out.write_text(html)
print("wrote", out)
