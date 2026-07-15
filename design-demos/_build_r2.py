#!/usr/bin/env python3
# Assembles design-demos/r2-mainrail.html from real prototype pieces.
import io, os

BASE = "/Users/lap15847/code/analytics-prototype"
style   = io.open("/tmp/p_style.html","r",encoding="utf-8").read()
icon    = io.open("/tmp/p_icon.js","r",encoding="utf-8").read()
sidebar = io.open("/tmp/p_sidebar.html","r",encoding="utf-8").read()

# ---------- DATA (verbatim) ----------
GAMES = [
  ("Nghich Thuy Han","Game Studio Dreamers"),
  ("Lineage 2 Mobile","NC Soft & VNGG"),
  ("JX1 Castle Siege","Game Studio 1"),
  ("Dau La Mini","Fast Game Studio"),
  ("Kiem The Origin","Game Studio 1"),
  ("Vo Lam Truyen Ky","VNGGames"),
]
GAMES_TOTAL = 12

# KPIs (Nghich Thuy Han) — label, val, dir(up/down), chg, prev-suffix
KPIS = [
  ("DAU","803,230","up","13.1%","PoP"),
  ("Revenue","5.75B","down","16.8%","PoP"),
  ("NRU","187,125","down","26.7%","PoP"),
  ("D7 Retention","31.4%","up","2.1%",""),
  ("ARPPU","387.64K","down","22.6%","PoP"),
  ("Crash-free","99.6%","up","0.1pt",""),
]

# AI summary: sev -> color
SEV = {"err":"#ff4d4f","warn":"#faad14","ok":"#52c41a","info":"#1677ff"}
AI = [
  ("err","JX1 · pipeline delay","payment_log 2h late vs 06:00 cron — DAG jx1_payment retrying; revenue may be partial."),
  ("warn","Gunny Origin · retention drop","D7 -5pt WoW (17%); early churn from 6/28 UA burst."),
  ("warn","NTH · revenue -16.8%","Concentrated in SEA pack; ARPPU -22.6%."),
  ("ok","Lineage 2 Mobile · healthy","DAU +4%, revenue +5.2%, crash-free 99.0%."),
  ("info","Logs","7 tracked · 3 passed · 2 missing (1 resolved) · 1 awaiting."),
]

RECENT = [
  ("Dashboard","My Game Overview","just now"),
  ("App","Cube Playground","51m"),
  ("Game","Nghich Thuy Han","36m"),
  ("Metric","D7 Retention","3h"),
]

FAVS = [
  ("KPI Overview — NTH","Nghich Thuy Han"),
  ("Revenue Deep-dive","Lineage 2 Mobile"),
  ("Retention Cohort","JX1 Castle Siege"),
  ("Operation","GS1 workspace"),
]

EXPLORE = [
  ("dashboards","#FDEAE3","#F05A22","dashboard","Dashboards","Visual reports","124"),
  ("metrics","#ecfdf5","#52c41a","grid","Metrics","Standard definitions","86"),
  ("datasets","#f5f3ff","#7c3aed","code","Datasets / Tables","Raw data sources","340"),
  ("games","#fff7ed","#ea580c","game","Games","By game title","12/52"),
  ("wiki","#FDEAE3","#4f46e5","users","Data Wiki","Docs &amp; guidelines","30"),
]

APPS = [
  ("Cube Playground","Drag-and-drop query builder","Popular","hot"),
  ("pLTV Explorer","Predicted lifetime value","",""),
  ("S2S Tracker","Server-to-server events","",""),
  ("SDK Inspector","SDK versions & login logs","",""),
  ("Semantic Layer","Standard metric definitions","New","new"),
  ("MCP Tools","500+ data connectors","",""),
]

# ---------- BUILD HTML FRAGMENTS ----------
def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

# (1) greeting + slim search row
greeting = (
  '<div class="hubhero" style="margin-bottom:18px">'
  '<div class="hub-greet"><svg class="hub-greet-ic" viewBox="0 0 20 20" fill="currentColor">'
  '<path d="M10 1.2l1.9 4.9 4.9 1.9-4.9 1.9L10 14.8 8.1 9.9 3.2 8l4.9-1.9z"/></svg> Good morning, Vy</div>'
  '<div class="hub-ask" style="margin-top:10px;display:flex;gap:10px;align-items:center">'
    '<div class="hub-askinput" style="flex:1">'
      '<input id="askInput" autocomplete="off" placeholder="Search dashboards, metrics, datasets, games — or ask a question…">'
      '<span class="hub-askic" data-ic="search"></span>'
    '</div>'
    '<button class="nbtn pri" style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap"><span data-ic="sparkle" style="width:15px;height:15px;display:inline-flex"></span> Ask AI</button>'
  '</div>'
  '<div class="hub-chips" style="margin-top:10px">'
    '<span class="hub-suggest-lbl">Suggested:</span>'
    '<span class="hub-chip"><span data-ic="sparkle"></span> DAU last 7 days</span>'
    '<span class="hub-chip">Top games by revenue</span>'
    '<span class="hub-chip">D7 retention this month</span>'
    '<span class="hub-chip">This month vs last month</span>'
  '</div>'
  '</div>'
)

# LEFT: AI daily summary (rail-card, full width) with severity dots
ai_rows = ""
for sev,title,body in AI:
  c = SEV[sev]
  ai_rows += (
    '<div class="nrow"><div class="nbody">'
    '<b><span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:'+c+';margin-right:7px;vertical-align:1px"></span>'+esc(title)+'</b>'
    '<p>'+esc(body)+'</p></div></div>'
  )
ai_card = (
  '<div class="rail-card" style="box-shadow:0 1px 2px rgba(0,48,109,.06)">'
  '<div class="rail-h"><h3><span class="rail-ic" data-ic="sparkle" style="background:#f5f3ff;color:#7c3aed"></span> AI daily summary</h3>'
  '<span class="rail-meta" style="margin-left:auto">Jun 30 · 5 items</span></div>'
  '<div class="rail-list">'+ai_rows+'</div>'
  '</div>'
)

# LEFT: Key metrics card with game pills + kpi-grid
pills = '<span class="pill" style="background:#FDEAE3;color:#F05A22;font-weight:600">Nghich Thuy Han</span>'
for n,s in GAMES[1:5]:
  pills += '<span class="pill">'+esc(n)+'</span>'
kpi_cells = ""
for label,val,d,chg,pv in KPIS:
  arrow = "▲" if d=="up" else "▼"
  pvspan = (' <span class="pv">'+pv+'</span>') if pv else ''
  kpi_cells += (
    '<div class="kpi"><div class="label">'+esc(label)+' <span class="i">i</span></div>'
    '<div class="val">'+val+'</div>'
    '<div class="chg '+d+'">'+arrow+' '+chg+pvspan+'</div></div>'
  )
metrics_card = (
  '<div class="ws-card">'
  '<div class="ws-head"><span class="bar" style="width:4px;height:20px;border-radius:2px;background:#F05A22;display:inline-block"></span>'
  '<h2>Key metrics</h2><span class="grow" style="flex:1"></span></div>'
  '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px">'+pills+'</div>'
  '<div class="kpi-grid">'+kpi_cells+'</div>'
  '</div>'
)

left = '<div class="ntop-main">'+ai_card+metrics_card+'</div>'

# RIGHT RAIL
recent_rows = ""
for kind,title,t in RECENT:
  recent_rows += (
    '<div class="nrow"><div class="nbody"><small>'+esc(kind)+' · '+t+'</small><b>'+esc(title)+'</b></div></div>'
  )
recent_card = (
  '<div class="rail-card"><div class="rail-h"><h3>'
  '<span class="rail-ic" data-ic="realtime" style="background:#FDEAE3;color:#F05A22"></span> Recent views</h3></div>'
  '<div class="rail-list">'+recent_rows+'</div></div>'
)
fav_rows = ""
for title,sub in FAVS:
  fav_rows += '<div class="nrow"><div class="nbody"><small>Dashboard</small><b>'+esc(title)+'</b><p>'+esc(sub)+'</p></div></div>'
fav_card = (
  '<div class="rail-card"><div class="rail-h"><h3>'
  '<span class="rail-ic" data-ic="star" style="background:#fff7ed;color:#f59e0b"></span> Favourite dashboards</h3></div>'
  '<div class="rail-list">'+fav_rows+'</div></div>'
)
quick_card = (
  '<div class="rail-card"><div class="rail-h"><h3>'
  '<span class="rail-ic" data-ic="plus" style="background:#f5f3ff;color:#7c3aed"></span> Quick actions</h3></div>'
  '<div class="rail-acts">'
  '<button class="rail-act"><span class="ric" data-ic="plus"></span> Create dashboard</button>'
  '<button class="rail-act"><span class="ric" data-ic="sparkle"></span> Ask AI</button>'
  '<button class="rail-act"><span class="ric" data-ic="grid"></span> Browse metrics</button>'
  '</div></div>'
)
rail = '<div class="ntop-rail">'+recent_card+fav_card+quick_card+'</div>'

ntop = '<div class="ntop">'+left+rail+'</div>'

# BELOW: Your games (6 + show all 12)
game_cells = ""
imgnum = [1,2,3,4,5,6]
for i,(n,s) in enumerate(GAMES):
  img = "assets/g%d.png" % imgnum[i]
  game_cells += (
    '<div class="fav"><span class="thumb img"><img src="'+img+'" alt="'+esc(n)+'" onerror="this.style.visibility=\'hidden\'"></span>'
    '<div class="info"><b>'+esc(n)+'</b><small>'+esc(s)+'</small></div></div>'
  )
dn = '<svg viewBox="0 0 20 20" fill="none"><path d="M6 8l4 4 4-4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
game_cells += '<div class="morecell">'+dn+'<span>Show all '+str(GAMES_TOTAL)+'</span></div>'
games_sec = (
  '<div class="sec">'
  '<div class="sec-h"><span class="bar" style="background:#F05A22"></span><h2>Your games</h2>'
  '<span class="sub">· games you can access</span><span class="grow"></span></div>'
  '<div class="fav-grid">'+game_cells+'</div></div>'
)

# Explore by data type
xtiles = ""
for key,bg,fg,ic,name,sub,n in EXPLORE:
  xtiles += (
    '<div class="xtile"><span class="xic" style="background:'+bg+';color:'+fg+'" data-ic="'+ic+'"></span>'
    '<div class="xtx"><b>'+name+'</b><small>'+sub+'</small></div><span class="xn">'+n+'</span></div>'
  )
explore_sec = (
  '<div class="sec"><div class="sec-h"><span class="bar"></span><h2>Explore by data type</h2>'
  '<span class="sub">· browse all data assets</span><span class="grow"></span></div>'
  '<div class="x-grid">'+xtiles+'</div></div>'
)

# Data apps
appcards = ""
for name,tagline,tag,tagcls in APPS:
  tagspan = ('<span class="app-tag '+tagcls+'">'+tag+'</span>') if tag else ''
  appcards += (
    '<a class="appcard" href="#" onclick="return false">'
    '<span class="aic"><span data-ic="grid" style="width:22px;height:22px;display:inline-flex;color:#7c3aed"></span></span>'
    '<span class="atx"><b><span class="anm">'+esc(name)+'</span>'+tagspan+'</b><small>'+esc(tagline)+'</small></span></a>'
  )
apps_sec = (
  '<div class="sec"><div class="sec-h"><span class="bar" style="background:#7c3aed"></span><h2>Data apps</h2>'
  '<span class="sub">· playgrounds &amp; exploration tools</span><span class="grow"></span></div>'
  '<div class="apps-grid">'+appcards+'</div></div>'
)

HOME = greeting + ntop + games_sec + explore_sec + apps_sec

# ---------- ASSEMBLE ----------
out = (
'<!doctype html><head><meta charset=utf-8>'
'<meta name=viewport content="width=device-width,initial-scale=1">'
'<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'
+ style +
'</head><body><div class="app">'
+ sidebar +
'<div class="main"><div id="root" style="flex:1;display:flex;flex-direction:column;min-height:0">'
'<div class="home2 nexus" style="position:relative;padding:18px 24px 60px">'
+ HOME +
'</div></div></div></div>'
'<script>'
+ icon +
'function paintIcons(){document.querySelectorAll(\'[data-ic]\').forEach(function(e){if(ICON[e.dataset.ic])e.innerHTML=ICON[e.dataset.ic]});}'
'paintIcons();'
'</script></body></html>'
)

os.makedirs(os.path.join(BASE,"design-demos"), exist_ok=True)
io.open(os.path.join(BASE,"design-demos","r2-mainrail.html"),"w",encoding="utf-8").write(out)
print("wrote", os.path.join(BASE,"design-demos","r2-mainrail.html"), len(out), "bytes")
