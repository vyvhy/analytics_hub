#!/usr/bin/env python3
# Assembles design-demos/r4-bento.html from real prototype pieces.
# R4 direction: modern asymmetric "bento grid" hero (Apple/Vercel style)
# on top of the real prototype design system tokens — no invented colors.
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

# game logo: 2-letter initials on a muted tint (no invented colors — token tints only)
GTINTS = [
  ("#FDEAE3","#F05A22"),  # primaryBg / primary
  ("#f0f0f0","rgba(0,0,0,.65)"),
  ("#FDEAE3","#D8410F"),
  ("#f0f0f0","rgba(0,0,0,.65)"),
  ("#FDEAE3","#F05A22"),
  ("#f0f0f0","rgba(0,0,0,.65)"),
]
def initials(name):
  parts = [p for p in name.replace("-"," ").split(" ") if p]
  if len(parts) >= 2:
    return (parts[0][0] + parts[1][0]).upper()
  return name[:2].upper()

# KPIs (Nghich Thuy Han) — label, val, dir(up/down), chg, prev-suffix
KPIS = [
  ("DAU","803,230","up","13.1%","PoP"),
  ("Revenue","5.75B","down","16.8%","PoP"),
  ("NRU","187,125","down","26.7%","PoP"),
  ("D7 Retention","31.4%","up","2.1%",""),
  ("ARPPU","387.64K","down","22.6%","PoP"),
  ("Crash-free","99.6%","up","0.1pt",""),
]

# AI summary: sev -> token color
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
  ("#FDEAE3","#F05A22","dashboard","Dashboards","Visual reports","124"),
  ("#eafae6","#52c41a","grid","Metrics","Standard definitions","86"),
  ("#f0f0f0","rgba(0,0,0,.65)","code","Datasets / Tables","Raw data sources","340"),
  ("#FDEAE3","#D8410F","game","Games","By game title","12/52"),
  ("#eaf2ff","#1677ff","users","Data Wiki","Docs &amp; guidelines","30"),
]

APPS = [
  ("Cube Playground","Drag-and-drop query builder","Popular","hot","barchart"),
  ("pLTV Explorer","Predicted lifetime value","","","fund"),
  ("S2S Tracker","Server-to-server events","","","realtime"),
  ("SDK Inspector","SDK versions & login logs","","","code"),
  ("Semantic Layer","Standard metric definitions","New","new","grid"),
  ("MCP Tools","500+ data connectors","","","manage"),
]

def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

# ---------- tiny sparkline generator (deterministic, token-colored) ----------
def spark(points, w=120, h=34, color="#F05A22", fill=True):
  mn, mx = min(points), max(points)
  rng = (mx - mn) or 1
  n = len(points)
  step = w / (n - 1)
  pad = 3
  ih = h - pad*2
  pts = []
  for i,v in enumerate(points):
    x = i*step
    y = pad + ih - (v-mn)/rng*ih
    pts.append((round(x,1), round(y,1)))
  line = " ".join(("M" if i==0 else "L")+str(x)+" "+str(y) for i,(x,y) in enumerate(pts))
  out = '<svg viewBox="0 0 '+str(w)+' '+str(h)+'" preserveAspectRatio="none" style="width:100%;height:'+str(h)+'px;display:block">'
  if fill:
    area = line + " L"+str(pts[-1][0])+" "+str(h)+" L"+str(pts[0][0])+" "+str(h)+" Z"
    gid = "g"+str(abs(hash(str(points)))%99999)
    out += ('<defs><linearGradient id="'+gid+'" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="'+color+'" stop-opacity=".22"/>'
            '<stop offset="1" stop-color="'+color+'" stop-opacity="0"/></linearGradient></defs>')
    out += '<path d="'+area+'" fill="url(#'+gid+')"/>'
  out += '<path d="'+line+'" fill="none" stroke="'+color+'" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
  out += '</svg>'
  return out

# ============================================================
# SECTION 1 — slim greeting + full-width search + Ask AI + chips
# ============================================================
greeting = (
  '<div class="r4-greet">'
    '<div class="r4-greet-row">'
      '<div>'
        '<h1 class="r4-hello">Good morning, Vy</h1>'
        '<p class="r4-helloSub">Tuesday, June 30 · 6 games need a look this morning</p>'
      '</div>'
    '</div>'
    '<div class="r4-searchrow">'
      '<div class="r4-search"><span class="r4-mag" data-ic="search"></span>'
        '<input autocomplete="off" placeholder="Search dashboards, metrics, datasets, games — or ask anything">'
      '</div>'
      '<button class="r4-ask"><span data-ic="sparkle"></span> Ask AI</button>'
    '</div>'
    '<div class="r4-chips">'
      '<span class="r4-chip"><span data-ic="sparkle"></span> DAU last 7 days</span>'
      '<span class="r4-chip">Top games by revenue</span>'
      '<span class="r4-chip">D7 retention this month</span>'
      '<span class="r4-chip">This month vs last month</span>'
    '</div>'
  '</div>'
)

# ============================================================
# SECTION 2 — BENTO HERO
#   tile A (wide, tall)  : AI daily summary
#   tile B (wide)        : Key metrics + game switcher + KPIs
#   tile C (tall)        : Top mover / alert
#   tile D (small)       : Logs / pipeline status
# ============================================================

# --- Tile A: AI daily summary ---
ai_items = ""
for sev,title,body in AI:
  c = SEV[sev]
  ai_items += (
    '<li class="r4-ai-item">'
      '<span class="r4-ai-dot" style="background:'+c+'"></span>'
      '<div class="r4-ai-tx"><b>'+esc(title)+'</b><p>'+esc(body)+'</p></div>'
    '</li>'
  )
tileA = (
  '<section class="r4-tile r4-tA">'
    '<header class="r4-th">'
      '<span class="r4-th-ic accent" data-ic="sparkle"></span>'
      '<div class="r4-th-tx"><b>AI daily summary</b><small>Generated Jun 30, 06:30 · 5 signals</small></div>'
      '<span class="r4-pill">5</span>'
    '</header>'
    '<ul class="r4-ai-list">'+ai_items+'</ul>'
    '<button class="r4-tile-foot">Open full briefing <span data-ic="export"></span></button>'
  '</section>'
)

# --- Tile B: Key metrics + game switcher + KPI cards ---
gswitch = '<button class="r4-gpill on">Nghich Thuy Han</button>'
for n,_ in GAMES[1:4]:
  gswitch += '<button class="r4-gpill">'+esc(n)+'</button>'
gswitch += '<button class="r4-gpill more">+8</button>'

kpi_cells = ""
# deterministic sparkline shapes per KPI direction
shapes = {
  "up":  [4,5,4,6,5,7,6,8],
  "down":[8,7,7,5,6,4,4,3],
}
for label,val,d,chg,pv in KPIS:
  arrow = "&#9650;" if d=="up" else "&#9660;"
  color = "#52c41a" if d=="up" else "#ff4d4f"
  pvspan = ' <span class="r4-pv">'+pv+'</span>' if pv else ''
  sp = spark(shapes[d], w=120, h=26, color=color, fill=False)
  kpi_cells += (
    '<div class="r4-kpi">'
      '<div class="r4-kpi-l">'+esc(label)+'</div>'
      '<div class="r4-kpi-v">'+val+'</div>'
      '<div class="r4-kpi-foot">'
        '<span class="r4-kpi-chg '+d+'">'+arrow+' '+chg+pvspan+'</span>'
        '<span class="r4-kpi-spark">'+sp+'</span>'
      '</div>'
    '</div>'
  )
tileB = (
  '<section class="r4-tile r4-tB">'
    '<header class="r4-th">'
      '<span class="r4-th-ic" data-ic="barchart"></span>'
      '<div class="r4-th-tx"><b>Key metrics</b><small>vs previous period · last sync 12m ago</small></div>'
      '<button class="r4-th-act"><span data-ic="refresh"></span></button>'
    '</header>'
    '<div class="r4-gswitch">'+gswitch+'</div>'
    '<div class="r4-kpi-grid">'+kpi_cells+'</div>'
  '</section>'
)

# --- Tile C: Top mover / alert (tall) ---
tileC = (
  '<section class="r4-tile r4-tC">'
    '<header class="r4-th">'
      '<span class="r4-th-ic warn" data-ic="alert"></span>'
      '<div class="r4-th-tx"><b>Top mover</b><small>biggest swing today</small></div>'
    '</header>'
    '<div class="r4-mover">'
      '<div class="r4-mover-game"><span class="r4-mover-av" style="background:#FDEAE3;color:#F05A22">NT</span>'
        '<div><b>Nghich Thuy Han</b><small>Game Studio Dreamers</small></div></div>'
      '<div class="r4-mover-metric">Revenue</div>'
      '<div class="r4-mover-val">5.75B</div>'
      '<div class="r4-mover-chg down">&#9660; 16.8% <span class="r4-pv">PoP</span></div>'
      '<div class="r4-mover-spark">'+spark([9,8,8,7,8,6,5,4,4,3], w=240, h=64, color="#ff4d4f")+'</div>'
      '<p class="r4-mover-note">Concentrated in the SEA pack; ARPPU down 22.6%. Worth a deeper revenue cut.</p>'
    '</div>'
    '<button class="r4-tile-foot">Investigate revenue <span data-ic="export"></span></button>'
  '</section>'
)

# --- Tile D: Logs / pipeline status (small) ---
LOGSTATS = [
  ("3","passed","#52c41a"),
  ("2","missing","#faad14"),
  ("1","awaiting","#1677ff"),
  ("1","resolved","rgba(0,0,0,.45)"),
]
log_cells = ""
for n,lbl,c in LOGSTATS:
  log_cells += '<div class="r4-log"><div class="r4-log-n" style="color:'+c+'">'+n+'</div><div class="r4-log-l">'+lbl+'</div></div>'
tileD = (
  '<section class="r4-tile r4-tD">'
    '<header class="r4-th">'
      '<span class="r4-th-ic" data-ic="n_monitor"></span>'
      '<div class="r4-th-tx"><b>Pipeline &amp; logs</b><small>7 tracked today</small></div>'
    '</header>'
    '<div class="r4-loggrid">'+log_cells+'</div>'
    '<div class="r4-logbar"><span style="flex:3;background:#52c41a"></span><span style="flex:2;background:#faad14"></span>'
      '<span style="flex:1;background:#1677ff"></span><span style="flex:1;background:#f0f0f0"></span></div>'
  '</section>'
)

bento = '<div class="r4-bento">'+tileA+tileB+tileC+tileD+'</div>'

# ============================================================
# SECTION 3 — Recent views + Favourite dashboards (two refined cards)
# ============================================================
recent_rows = ""
for kind,title,t in RECENT:
  recent_rows += (
    '<div class="r4-row">'
      '<span class="r4-row-ic" data-ic="realtime"></span>'
      '<div class="r4-row-tx"><b>'+esc(title)+'</b><small>'+esc(kind)+'</small></div>'
      '<span class="r4-row-t">'+esc(t)+'</span>'
    '</div>'
  )
recent_card = (
  '<section class="r4-tile r4-listcard">'
    '<header class="r4-th">'
      '<span class="r4-th-ic accent" data-ic="realtime"></span>'
      '<div class="r4-th-tx"><b>Recent views</b></div>'
      '<a class="r4-th-link" href="#" onclick="return false">View all</a>'
    '</header>'
    '<div class="r4-rows">'+recent_rows+'</div>'
  '</section>'
)

fav_rows = ""
for title,sub in FAVS:
  fav_rows += (
    '<div class="r4-row">'
      '<span class="r4-row-ic gold" data-ic="star"></span>'
      '<div class="r4-row-tx"><b>'+esc(title)+'</b><small>'+esc(sub)+'</small></div>'
      '<span class="r4-row-go" data-ic="export"></span>'
    '</div>'
  )
fav_card = (
  '<section class="r4-tile r4-listcard">'
    '<header class="r4-th">'
      '<span class="r4-th-ic gold" data-ic="star"></span>'
      '<div class="r4-th-tx"><b>Favourite dashboards</b></div>'
      '<a class="r4-th-link" href="#" onclick="return false">Manage</a>'
    '</header>'
    '<div class="r4-rows">'+fav_rows+'</div>'
  '</section>'
)
two_cards = '<div class="r4-two">'+recent_card+fav_card+'</div>'

# ============================================================
# SECTION 4 — Your games (6 + Show all 12)
# ============================================================
game_cells = ""
for i,(n,s) in enumerate(GAMES):
  bg,fg = GTINTS[i]
  game_cells += (
    '<div class="r4-game">'
      '<span class="r4-game-av" style="background:'+bg+';color:'+fg+'">'+initials(n)+'</span>'
      '<div class="r4-game-tx"><b>'+esc(n)+'</b><small>'+esc(s)+'</small></div>'
    '</div>'
  )
games_sec = (
  '<section class="r4-sec">'
    '<div class="r4-sec-h"><h2>Your games</h2><small>games you can access</small>'
      '<a class="r4-sec-more" href="#" onclick="return false">Show all '+str(GAMES_TOTAL)+' <span data-ic="export"></span></a></div>'
    '<div class="r4-games">'+game_cells+'</div>'
  '</section>'
)

# ============================================================
# SECTION 5 — Explore by data type
# ============================================================
xtiles = ""
for bg,fg,ic,name,sub,n in EXPLORE:
  xtiles += (
    '<div class="r4-xtile">'
      '<span class="r4-xic" style="background:'+bg+';color:'+fg+'" data-ic="'+ic+'"></span>'
      '<div class="r4-xtx"><b>'+name+'</b><small>'+sub+'</small></div>'
      '<span class="r4-xn">'+n+'</span>'
    '</div>'
  )
explore_sec = (
  '<section class="r4-sec">'
    '<div class="r4-sec-h"><h2>Explore by data type</h2><small>browse every data asset</small></div>'
    '<div class="r4-xgrid">'+xtiles+'</div>'
  '</section>'
)

# ============================================================
# SECTION 6 — Data apps
# ============================================================
appcards = ""
for name,tagline,tag,tagcls,ic in APPS:
  tagspan = '<span class="r4-app-tag '+tagcls+'">'+tag+'</span>' if tag else ''
  appcards += (
    '<a class="r4-app" href="#" onclick="return false">'
      '<span class="r4-app-ic" data-ic="'+ic+'"></span>'
      '<div class="r4-app-tx"><b>'+esc(name)+tagspan+'</b><small>'+esc(tagline)+'</small></div>'
    '</a>'
  )
apps_sec = (
  '<section class="r4-sec">'
    '<div class="r4-sec-h"><h2>Data apps</h2><small>playgrounds &amp; exploration tools</small></div>'
    '<div class="r4-apps">'+appcards+'</div>'
  '</section>'
)

HOME = greeting + bento + two_cards + games_sec + explore_sec + apps_sec

# ---------- R4 extra CSS (layout / craft only, token colors only) ----------
extra = """
<style>
/* ============ R4 BENTO — layout & craft (tokens only) ============ */
.r4{ --gap:16px; }
.home2.nexus{ background:#f5f5f5; }
.r4-greet{ margin-bottom:20px; }
.r4-hello{ margin:0; font-size:26px; font-weight:700; letter-spacing:-.02em; color:rgba(0,0,0,.88); text-wrap:pretty; }
.r4-helloSub{ margin:5px 0 0; font-size:13.5px; color:rgba(0,0,0,.45); }
.r4-searchrow{ display:flex; gap:12px; margin-top:18px; }
.r4-search{ flex:1; display:flex; align-items:center; gap:10px; height:46px; padding:0 16px;
  background:#fff; border:1px solid #d9d9d9; border-radius:8px; transition:border-color .15s, box-shadow .15s; }
.r4-search:focus-within{ border-color:#F05A22; box-shadow:0 0 0 3px #FDEAE3; }
.r4-mag{ width:18px; height:18px; display:inline-flex; color:rgba(0,0,0,.45); flex-shrink:0; }
.r4-search input{ flex:1; border:none; outline:none; background:none; font:inherit; font-size:14.5px; color:rgba(0,0,0,.88); }
.r4-search input::placeholder{ color:rgba(0,0,0,.45); }
.r4-ask{ display:inline-flex; align-items:center; gap:8px; height:46px; padding:0 22px; border:none; border-radius:8px;
  background:#F05A22; color:#fff; font:inherit; font-size:14px; font-weight:600; cursor:pointer; white-space:nowrap;
  box-shadow:0 1px 2px rgba(216,65,15,.25), 0 6px 16px rgba(240,90,34,.22); transition:background .15s, transform .1s; }
.r4-ask:hover{ background:#F3743F; }
.r4-ask:active{ background:#D8410F; transform:translateY(1px); }
.r4-ask [data-ic]{ width:16px; height:16px; display:inline-flex; }
.r4-chips{ display:flex; flex-wrap:wrap; gap:8px; margin-top:14px; }
.r4-chip{ display:inline-flex; align-items:center; gap:6px; padding:6px 14px; border-radius:999px;
  background:#fff; border:1px solid #d9d9d9; color:rgba(0,0,0,.65); font-size:13px; font-weight:500; cursor:pointer; transition:.15s; }
.r4-chip:hover{ border-color:#F05A22; color:#F05A22; background:#FDEAE3; }
.r4-chip [data-ic]{ width:13px; height:13px; display:inline-flex; color:#F05A22; }

/* ---- bento grid: 12-col, asymmetric spans ---- */
.r4-bento{ display:grid; grid-template-columns:repeat(12,1fr); gap:var(--gap); margin-bottom:var(--gap); align-items:stretch; }
.r4-tA{ grid-column:span 4; grid-row:span 2; }   /* AI summary — tall left */
.r4-tB{ grid-column:span 5; }                    /* Key metrics — wide top-mid */
.r4-tC{ grid-column:span 3; grid-row:span 2; }   /* Top mover — tall right */
.r4-tD{ grid-column:span 5; }                    /* logs — wide bottom-mid */
@media(max-width:1180px){
  .r4-bento{ grid-template-columns:repeat(6,1fr); }
  .r4-tA{ grid-column:span 6; grid-row:auto; }
  .r4-tB{ grid-column:span 6; }
  .r4-tC{ grid-column:span 6; grid-row:auto; }
  .r4-tD{ grid-column:span 6; }
}
@media(max-width:640px){ .r4-bento{ grid-template-columns:1fr; }
  .r4-tA,.r4-tB,.r4-tC,.r4-tD{ grid-column:span 1; } }

/* ---- tile chrome: subtle elevation, crisp 8px radius ---- */
.r4-tile{ background:#fff; border:1px solid #f0f0f0; border-radius:8px; padding:18px 20px;
  display:flex; flex-direction:column; min-width:0;
  box-shadow:0 1px 2px rgba(0,0,0,.04), 0 8px 24px rgba(0,0,0,.05); }
.r4-th{ display:flex; align-items:center; gap:12px; margin-bottom:16px; }
.r4-th-ic{ width:36px; height:36px; border-radius:8px; flex-shrink:0; display:inline-flex; align-items:center; justify-content:center;
  background:#f5f5f5; color:rgba(0,0,0,.65); }
.r4-th-ic.accent{ background:#FDEAE3; color:#F05A22; }
.r4-th-ic.warn{ background:#fff7ed; color:#faad14; }
.r4-th-ic.gold{ background:#fff7ed; color:#faad14; }
.r4-th-ic [data-ic], .r4-th-ic svg{ width:18px; height:18px; display:inline-flex; }
.r4-th-tx{ flex:1; min-width:0; }
.r4-th-tx b{ display:block; font-size:15px; font-weight:700; color:rgba(0,0,0,.88); line-height:1.3; }
.r4-th-tx small{ font-size:12px; color:rgba(0,0,0,.45); }
.r4-pill{ font-size:12px; font-weight:700; background:#FDEAE3; color:#F05A22; border-radius:999px; padding:2px 10px; font-variant-numeric:tabular-nums; }
.r4-th-act{ width:32px; height:32px; border:1px solid #f0f0f0; background:#fff; border-radius:8px; cursor:pointer; color:rgba(0,0,0,.45);
  display:inline-flex; align-items:center; justify-content:center; padding:0; }
.r4-th-act:hover{ background:#f5f5f5; color:rgba(0,0,0,.88); }
.r4-th-act [data-ic]{ width:15px; height:15px; display:inline-flex; }
.r4-th-link{ font-size:12.5px; font-weight:600; color:#F05A22; text-decoration:none; }
.r4-th-link:hover{ text-decoration:underline; }
.r4-tile-foot{ margin-top:auto; display:inline-flex; align-items:center; justify-content:center; gap:7px;
  border:1px solid #d9d9d9; background:#fff; border-radius:8px; height:38px; font:inherit; font-size:13px; font-weight:600;
  color:rgba(0,0,0,.88); cursor:pointer; transition:.15s; }
.r4-tile-foot:hover{ border-color:#F05A22; color:#F05A22; background:#FDEAE3; }
.r4-tile-foot [data-ic]{ width:14px; height:14px; display:inline-flex; }

/* ---- Tile A: AI list ---- */
.r4-ai-list{ list-style:none; margin:0 0 16px; padding:0; display:flex; flex-direction:column; flex:1; }
.r4-ai-item{ display:flex; gap:11px; padding:12px 0; border-top:1px solid #f0f0f0; }
.r4-ai-item:first-child{ border-top:none; padding-top:0; }
.r4-ai-dot{ width:9px; height:9px; border-radius:50%; flex-shrink:0; margin-top:5px; }
.r4-ai-tx{ min-width:0; }
.r4-ai-tx b{ font-size:13.5px; font-weight:600; color:rgba(0,0,0,.88); display:block; line-height:1.35; }
.r4-ai-tx p{ margin:3px 0 0; font-size:12.5px; color:rgba(0,0,0,.65); line-height:1.5; text-wrap:pretty; }

/* ---- Tile B: game switcher + KPI grid ---- */
.r4-gswitch{ display:flex; flex-wrap:wrap; gap:7px; margin-bottom:16px; }
.r4-gpill{ border:1px solid #d9d9d9; background:#fff; border-radius:999px; padding:5px 13px; font:inherit; font-size:12.5px;
  font-weight:500; color:rgba(0,0,0,.65); cursor:pointer; transition:.15s; }
.r4-gpill:hover{ border-color:#F05A22; color:#F05A22; }
.r4-gpill.on{ background:#F05A22; border-color:#F05A22; color:#fff; font-weight:600; }
.r4-gpill.more{ color:rgba(0,0,0,.45); font-weight:600; }
.r4-kpi-grid{ display:grid; grid-template-columns:repeat(3,1fr); gap:10px; }
@media(max-width:520px){ .r4-kpi-grid{ grid-template-columns:repeat(2,1fr); } }
.r4-kpi{ border:1px solid #f0f0f0; border-radius:8px; padding:11px 12px 9px; background:#fff; min-width:0; transition:.15s; }
.r4-kpi:hover{ border-color:#d9d9d9; box-shadow:0 2px 8px rgba(0,0,0,.05); }
.r4-kpi-l{ font-size:12px; font-weight:600; color:rgba(0,0,0,.45); margin-bottom:5px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.r4-kpi-v{ font-size:21px; font-weight:700; line-height:1.1; color:rgba(0,0,0,.88); font-variant-numeric:tabular-nums; }
.r4-kpi-foot{ display:flex; align-items:flex-end; justify-content:space-between; gap:8px; margin-top:7px; }
.r4-kpi-chg{ font-size:12px; font-weight:600; white-space:nowrap; font-variant-numeric:tabular-nums; }
.r4-kpi-chg.up{ color:#52c41a; } .r4-kpi-chg.down{ color:#ff4d4f; }
.r4-pv{ color:rgba(0,0,0,.45); font-weight:400; }
.r4-kpi-spark{ width:64px; flex-shrink:0; align-self:center; }

/* ---- Tile C: top mover ---- */
.r4-mover{ flex:1; display:flex; flex-direction:column; }
.r4-mover-game{ display:flex; align-items:center; gap:11px; margin-bottom:16px; }
.r4-mover-av{ width:42px; height:42px; border-radius:8px; display:inline-flex; align-items:center; justify-content:center;
  font-size:15px; font-weight:800; letter-spacing:.3px; flex-shrink:0; }
.r4-mover-game b{ font-size:14px; font-weight:700; color:rgba(0,0,0,.88); display:block; line-height:1.3; }
.r4-mover-game small{ font-size:12px; color:rgba(0,0,0,.45); }
.r4-mover-metric{ font-size:12px; font-weight:600; color:rgba(0,0,0,.45); text-transform:uppercase; letter-spacing:.04em; }
.r4-mover-val{ font-size:34px; font-weight:700; line-height:1.1; color:rgba(0,0,0,.88); font-variant-numeric:tabular-nums; margin-top:2px; }
.r4-mover-chg{ font-size:14px; font-weight:600; margin-top:4px; font-variant-numeric:tabular-nums; }
.r4-mover-chg.down{ color:#ff4d4f; }
.r4-mover-spark{ margin:14px 0 12px; }
.r4-mover-note{ margin:0 0 16px; font-size:12.5px; color:rgba(0,0,0,.65); line-height:1.55; text-wrap:pretty; }

/* ---- Tile D: logs ---- */
.r4-loggrid{ display:grid; grid-template-columns:repeat(4,1fr); gap:10px; margin-bottom:14px; }
.r4-log{ border:1px solid #f0f0f0; border-radius:8px; padding:10px 8px; text-align:center; }
.r4-log-n{ font-size:22px; font-weight:700; line-height:1; font-variant-numeric:tabular-nums; }
.r4-log-l{ font-size:11.5px; color:rgba(0,0,0,.45); margin-top:4px; }
.r4-logbar{ display:flex; gap:3px; height:8px; border-radius:999px; overflow:hidden; }
.r4-logbar span{ display:block; border-radius:2px; }

/* ---- Section 3: two list cards ---- */
.r4-two{ display:grid; grid-template-columns:1fr 1fr; gap:var(--gap); margin-bottom:28px; }
@media(max-width:820px){ .r4-two{ grid-template-columns:1fr; } }
.r4-listcard{ box-shadow:0 1px 2px rgba(0,0,0,.04), 0 6px 18px rgba(0,0,0,.04); }
.r4-rows{ display:flex; flex-direction:column; }
.r4-row{ display:flex; align-items:center; gap:12px; padding:11px 0; border-top:1px solid #f0f0f0; cursor:pointer; }
.r4-row:first-child{ border-top:none; padding-top:2px; }
.r4-row-ic{ width:34px; height:34px; border-radius:8px; flex-shrink:0; display:inline-flex; align-items:center; justify-content:center;
  background:#f5f5f5; color:rgba(0,0,0,.45); }
.r4-row-ic.gold{ background:#fff7ed; color:#faad14; }
.r4-row:hover .r4-row-ic{ background:#FDEAE3; color:#F05A22; }
.r4-row:hover .r4-row-ic.gold{ background:#fff7ed; color:#faad14; }
.r4-row-ic [data-ic], .r4-row-ic svg{ width:16px; height:16px; display:inline-flex; }
.r4-row-tx{ flex:1; min-width:0; }
.r4-row-tx b{ font-size:13.5px; font-weight:600; color:rgba(0,0,0,.88); display:block; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.r4-row-tx small{ font-size:12px; color:rgba(0,0,0,.45); }
.r4-row-t{ font-size:12px; color:rgba(0,0,0,.45); flex-shrink:0; font-variant-numeric:tabular-nums; }
.r4-row-go{ width:14px; height:14px; display:inline-flex; color:rgba(0,0,0,.45); flex-shrink:0; }
.r4-row:hover .r4-row-go{ color:#F05A22; }

/* ---- Section header (shared) ---- */
.r4-sec{ margin-bottom:28px; }
.r4-sec-h{ display:flex; align-items:baseline; gap:10px; margin-bottom:14px; }
.r4-sec-h h2{ margin:0; font-size:17px; font-weight:700; color:rgba(0,0,0,.88); letter-spacing:-.01em; }
.r4-sec-h small{ font-size:13px; color:rgba(0,0,0,.45); }
.r4-sec-more{ margin-left:auto; display:inline-flex; align-items:center; gap:6px; font-size:13px; font-weight:600;
  color:#F05A22; text-decoration:none; }
.r4-sec-more:hover{ text-decoration:underline; }
.r4-sec-more [data-ic]{ width:13px; height:13px; display:inline-flex; }

/* ---- Section 4: games ---- */
.r4-games{ display:grid; grid-template-columns:repeat(auto-fill,minmax(248px,1fr)); gap:12px; }
.r4-game{ display:flex; align-items:center; gap:13px; background:#fff; border:1px solid #f0f0f0; border-radius:8px;
  padding:13px 15px; cursor:pointer; transition:.15s; box-shadow:0 1px 2px rgba(0,0,0,.03); }
.r4-game:hover{ box-shadow:0 6px 18px rgba(0,0,0,.08); transform:translateY(-2px); border-color:#d9d9d9; }
.r4-game-av{ width:46px; height:46px; border-radius:8px; flex-shrink:0; display:inline-flex; align-items:center; justify-content:center;
  font-size:16px; font-weight:800; letter-spacing:.3px; }
.r4-game-tx{ min-width:0; }
.r4-game-tx b{ font-size:14px; font-weight:600; color:rgba(0,0,0,.88); display:block; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.r4-game-tx small{ font-size:12.5px; color:rgba(0,0,0,.45); }

/* ---- Section 5: explore ---- */
.r4-xgrid{ display:grid; grid-template-columns:repeat(auto-fill,minmax(232px,1fr)); gap:12px; }
.r4-xtile{ display:flex; align-items:center; gap:13px; background:#fff; border:1px solid #f0f0f0; border-radius:8px;
  padding:14px 16px; cursor:pointer; transition:.15s; box-shadow:0 1px 2px rgba(0,0,0,.03); }
.r4-xtile:hover{ box-shadow:0 6px 18px rgba(0,0,0,.08); transform:translateY(-2px); border-color:#d9d9d9; }
.r4-xic{ width:42px; height:42px; border-radius:8px; flex-shrink:0; display:inline-flex; align-items:center; justify-content:center; }
.r4-xic [data-ic], .r4-xic svg{ width:20px; height:20px; display:inline-flex; }
.r4-xtx{ flex:1; min-width:0; }
.r4-xtx b{ font-size:14px; font-weight:600; color:rgba(0,0,0,.88); display:block; }
.r4-xtx small{ font-size:12px; color:rgba(0,0,0,.45); }
.r4-xn{ font-size:12px; font-weight:700; color:rgba(0,0,0,.65); background:#f5f5f5; border-radius:999px; padding:3px 10px;
  flex-shrink:0; font-variant-numeric:tabular-nums; }

/* ---- Section 6: data apps ---- */
.r4-apps{ display:grid; grid-template-columns:repeat(auto-fill,minmax(290px,1fr)); gap:12px; }
.r4-app{ display:flex; align-items:center; gap:13px; background:#fff; border:1px solid #f0f0f0; border-radius:8px;
  padding:14px 16px; text-decoration:none; cursor:pointer; transition:.15s; box-shadow:0 1px 2px rgba(0,0,0,.03); }
.r4-app:hover{ box-shadow:0 6px 18px rgba(0,0,0,.08); transform:translateY(-2px); border-color:#d9d9d9; }
.r4-app-ic{ width:42px; height:42px; border-radius:8px; flex-shrink:0; display:inline-flex; align-items:center; justify-content:center;
  background:#FDEAE3; color:#F05A22; }
.r4-app-ic [data-ic], .r4-app-ic svg{ width:20px; height:20px; display:inline-flex; }
.r4-app-tx{ min-width:0; }
.r4-app-tx b{ font-size:14px; font-weight:600; color:rgba(0,0,0,.88); display:flex; align-items:center; gap:8px; }
.r4-app-tx small{ font-size:12.5px; color:rgba(0,0,0,.45); display:block; margin-top:2px; }
.r4-app-tag{ font-size:10px; font-weight:700; padding:1px 7px; border-radius:999px; text-transform:uppercase; letter-spacing:.03em; }
.r4-app-tag.hot{ background:#FDEAE3; color:#F05A22; }
.r4-app-tag.new{ background:#eafae6; color:#52c41a; }
</style>
"""

# add 'fund' icon if not present in ICON map (graceful fallback handled in paintIcons)
# ---------- ASSEMBLE ----------
out = (
'<!doctype html><head><meta charset=utf-8>'
'<meta name=viewport content="width=device-width,initial-scale=1">'
'<title>Analytics Home — R4 Bento</title>'
'<link rel="preconnect" href="https://fonts.googleapis.com">'
'<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
+ style
+ extra +
'</head><body><div class="app">'
+ sidebar +
'<div class="main"><div id="root" style="flex:1;display:flex;flex-direction:column;min-height:0">'
'<div class="home2 nexus r4" style="padding:18px 24px 60px">'
+ HOME +
'</div></div></div></div>'
'<script>'
+ icon +
'function paintIcons(){document.querySelectorAll("[data-ic]").forEach(function(e){var k=e.dataset.ic; if(ICON[k]){e.innerHTML=ICON[k];} else if(ICON.barchart){e.innerHTML=ICON.barchart;}});}'
'paintIcons();'
'</script></body></html>'
)

os.makedirs(os.path.join(BASE,"design-demos"), exist_ok=True)
io.open(os.path.join(BASE,"design-demos","r4-bento.html"),"w",encoding="utf-8").write(out)
print("wrote", os.path.join(BASE,"design-demos","r4-bento.html"), len(out), "bytes")
