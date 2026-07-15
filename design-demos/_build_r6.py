#!/usr/bin/env python3
import io, pathlib

base = pathlib.Path("/tmp")
style = (base/"p_style.html").read_text()
sidebar = (base/"p_sidebar.html").read_text()
icon = (base/"p_icon.js").read_text()

# ---------- extra CSS (R6 control-room matrix). Tokens only. ----------
extra_css = """
<style>
/* ===== R6 — Portfolio matrix / control room ===== */
.r6{display:flex;flex-direction:column;gap:18px}
.r6 *{font-variant-numeric:tabular-nums}

/* 1 — slim greeting bar */
.r6-greet{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.r6-greet .gt{flex:1;min-width:220px}
.r6-greet .gt h1{margin:0;font-size:22px;font-weight:700;color:rgba(0,0,0,.88);letter-spacing:-.01em}
.r6-greet .gt p{margin:3px 0 0;font-size:13px;color:rgba(0,0,0,.45)}
.r6-search{display:flex;align-items:center;gap:9px;height:40px;padding:0 14px;background:#fff;border:1px solid #d9d9d9;border-radius:8px;min-width:300px;flex:1;max-width:460px}
.r6-search .si{width:17px;height:17px;color:rgba(0,0,0,.45);flex-shrink:0;display:inline-flex}
.r6-search input{flex:1;min-width:0;border:0;outline:0;background:none;font-family:inherit;font-size:14px;color:rgba(0,0,0,.88)}
.r6-ask{display:inline-flex;align-items:center;gap:7px;height:40px;padding:0 18px;border-radius:8px;border:1px solid #F05A22;background:#F05A22;color:#fff;font-family:inherit;font-size:14px;font-weight:600;cursor:pointer;white-space:nowrap}
.r6-ask:hover{background:#F3743F;border-color:#F3743F}
.r6-ask .wic{width:16px;height:16px;display:inline-flex}
.r6-chips{display:flex;gap:8px;flex-wrap:wrap}
.r6-chip{height:30px;display:inline-flex;align-items:center;padding:0 13px;border-radius:8px;font-size:13px;font-weight:500;background:#fff;border:1px solid #d9d9d9;color:rgba(0,0,0,.65);cursor:pointer}
.r6-chip:hover{border-color:#F05A22;color:#F05A22}

/* 2 — AI alert strip */
.r6-alerts{display:flex;flex-direction:column;gap:10px}
.r6-alert{display:flex;align-items:flex-start;gap:12px;padding:12px 14px;border-radius:8px;border:1px solid #f0f0f0;background:#fff}
.r6-alert.err{border-color:#ff4d4f;background:#fff5f5}
.r6-alert.warn{border-color:#faad14;background:#fffbf0}
.r6-alert .ai-ic{width:30px;height:30px;border-radius:8px;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center}
.r6-alert.err .ai-ic{background:rgba(255,77,79,.12);color:#ff4d4f}
.r6-alert.warn .ai-ic{background:rgba(250,173,20,.14);color:#faad14}
.r6-alert .ai-ic svg{width:17px;height:17px}
.r6-alert .ai-tx{flex:1;min-width:0}
.r6-alert .ai-tx .t{font-size:13.5px;font-weight:700;color:rgba(0,0,0,.88);display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.r6-alert .ai-tx .t .lvl{font-size:10px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 7px;border-radius:6px}
.r6-alert.err .lvl{background:rgba(255,77,79,.14);color:#D8410F}
.r6-alert.warn .lvl{background:rgba(250,173,20,.18);color:#faad14}
.r6-alert .ai-tx .d{margin-top:3px;font-size:13px;color:rgba(0,0,0,.65);line-height:1.5}
.r6-alert .ai-act{display:flex;align-items:center;gap:6px;flex-shrink:0}
.r6-alert .ai-link{font-size:12.5px;font-weight:600;color:#F05A22;text-decoration:none;white-space:nowrap;padding:5px 10px;border-radius:6px}
.r6-alert .ai-link:hover{background:#FDEAE3}
.r6-alert .ai-x{width:26px;height:26px;border:0;background:none;border-radius:6px;cursor:pointer;color:rgba(0,0,0,.45);display:inline-flex;align-items:center;justify-content:center;flex-shrink:0;padding:0;font-size:15px;line-height:1}
.r6-alert .ai-x:hover{background:rgba(0,0,0,.05);color:rgba(0,0,0,.88)}
.r6-logmeta{display:flex;align-items:center;gap:7px;font-size:12px;color:rgba(0,0,0,.45);padding:0 2px;flex-wrap:wrap}
.r6-logmeta .lm-ic{width:14px;height:14px;display:inline-flex;color:rgba(0,0,0,.45)}
.r6-logmeta b{color:rgba(0,0,0,.65);font-weight:600}
.r6-logmeta .ok{color:#52c41a}
.r6-logmeta .miss{color:#ff4d4f}
.r6-logmeta .sep{width:1px;height:11px;background:#d9d9d9}

/* 3 — HERO matrix */
.r6-matrix{background:#fff;border:1px solid #d9d9d9;border-radius:8px;overflow:hidden;box-shadow:0 1px 2px rgba(0,0,0,.04)}
.mx-head{display:flex;align-items:center;gap:12px;padding:16px 20px 14px}
.mx-head .bar{width:4px;height:20px;border-radius:2px;background:#F05A22}
.mx-head h2{margin:0;font-size:16px;font-weight:700;color:rgba(0,0,0,.88)}
.mx-head .cnt{font-size:12px;font-weight:600;color:#F05A22;background:#FDEAE3;padding:2px 9px;border-radius:6px}
.mx-head .grow{flex:1}
.mx-legend{display:flex;align-items:center;gap:14px;font-size:12px;color:rgba(0,0,0,.45)}
.mx-legend span{display:inline-flex;align-items:center;gap:5px}
.mx-legend i{width:8px;height:8px;border-radius:50%;display:inline-block}
.mx-scroll{overflow-x:auto}
.mx-tbl{width:100%;border-collapse:collapse;font-size:13px;min-width:920px}
.mx-tbl thead th{position:sticky;top:0;background:#fafafa;border-bottom:1px solid #d9d9d9;color:rgba(0,0,0,.45);font-weight:600;font-size:11px;letter-spacing:.04em;text-transform:uppercase;padding:9px 14px;white-space:nowrap;z-index:1}
.mx-tbl thead th.r{text-align:right}
.mx-tbl thead th.c{text-align:center}
.mx-tbl tbody td{padding:12px 14px;border-bottom:1px solid #f0f0f0;white-space:nowrap}
.mx-tbl tbody tr:last-child td{border-bottom:none}
.mx-tbl tbody tr{transition:background .12s}
.mx-tbl tbody tr:hover{background:#fafafa;cursor:pointer}
.mx-tbl td.r{text-align:right}
.mx-tbl td.c{text-align:center}
.mx-game{display:flex;align-items:center;gap:11px;min-width:200px}
.mx-logo{width:34px;height:34px;border-radius:8px;flex-shrink:0;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:12px;letter-spacing:.3px}
.mx-gn{min-width:0}
.mx-gn b{display:block;font-size:13.5px;font-weight:600;color:rgba(0,0,0,.88);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:170px}
.mx-gn small{font-size:11.5px;color:rgba(0,0,0,.45);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block;max-width:170px}
.mx-val{font-weight:600;color:rgba(0,0,0,.88);font-size:13.5px}
.mx-delta{display:inline-flex;align-items:center;gap:2px;font-size:11.5px;font-weight:600;padding:1px 6px;border-radius:6px;margin-top:2px}
.mx-delta.up{color:#52c41a;background:rgba(82,196,26,.12)}
.mx-delta.down{color:#ff4d4f;background:rgba(255,77,79,.12)}
.mx-delta svg{width:9px;height:9px}
.mx-cell{display:flex;flex-direction:column;align-items:flex-end;gap:0}
.mx-spark{display:block}
.mx-status{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600}
.mx-dot{width:9px;height:9px;border-radius:50%;flex-shrink:0;position:relative}
.mx-dot.ok{background:#52c41a}
.mx-dot.watch{background:#faad14}
.mx-dot.risk{background:#ff4d4f}
.mx-status.ok{color:#52c41a}
.mx-status.watch{color:#faad14}
.mx-status.risk{color:#ff4d4f}
.mx-tbl tbody tr.tot{background:#fafafa;border-top:2px solid #d9d9d9}
.mx-tbl tbody tr.tot td{font-weight:700;border-bottom:none}
.mx-tbl tbody tr.tot:hover{background:#fafafa;cursor:default}
.mx-foot{display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-top:1px solid #f0f0f0;flex-wrap:wrap;gap:10px}
.mx-foot .note{font-size:12px;color:rgba(0,0,0,.45)}
.mx-showall{height:32px;padding:0 15px;border:1px solid #d9d9d9;border-radius:6px;background:#fff;font-family:inherit;font-size:13px;font-weight:600;color:rgba(0,0,0,.88);cursor:pointer}
.mx-showall:hover{border-color:#F05A22;color:#F05A22}

/* 4 — two cards row */
.r6-two{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start}
@media(max-width:900px){.r6-two{grid-template-columns:1fr}}
.r6-card{background:#fff;border:1px solid #d9d9d9;border-radius:8px;padding:16px 18px;box-shadow:0 1px 2px rgba(0,0,0,.04)}
.r6-card .ch{display:flex;align-items:center;gap:9px;margin-bottom:14px}
.r6-card .ch .ci{width:30px;height:30px;border-radius:8px;background:#FDEAE3;color:#F05A22;display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}
.r6-card .ch .ci svg{width:16px;height:16px}
.r6-card .ch h3{margin:0;font-size:15px;font-weight:700;color:rgba(0,0,0,.88)}
.r6-card .ch .grow{flex:1}
.r6-card .ch a{font-size:12.5px;color:#F05A22;font-weight:600;text-decoration:none}
.r6-card .ch a:hover{text-decoration:underline}
.r6-rows{display:flex;flex-direction:column}
.r6-rrow{display:flex;align-items:center;gap:12px;padding:10px 0;border-top:1px solid #f0f0f0;cursor:pointer}
.r6-rrow:first-child{border-top:0;padding-top:2px}
.r6-rrow .ri{width:36px;height:36px;border-radius:8px;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;color:#fff}
.r6-rrow .ri svg{width:18px;height:18px}
.r6-rrow .rtx{flex:1;min-width:0}
.r6-rrow .rtx b{display:block;font-size:13.5px;font-weight:600;color:rgba(0,0,0,.88);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.r6-rrow .rtx small{font-size:12px;color:rgba(0,0,0,.45)}
.r6-rrow .rt-type{font-size:11px;font-weight:600;color:rgba(0,0,0,.45);background:#f5f5f5;border-radius:6px;padding:2px 8px;flex-shrink:0}
.r6-rrow:hover .rtx b{color:#F05A22}
.r6-rrow .rt-star{width:15px;height:15px;color:#faad14;flex-shrink:0}

/* 5 — explore */
.r6-explore .xgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
.r6-xtile{display:flex;align-items:center;gap:13px;background:#fff;border:1px solid #d9d9d9;border-radius:8px;padding:13px 15px;cursor:pointer;transition:.15s;box-shadow:0 1px 2px rgba(0,0,0,.04)}
.r6-xtile:hover{border-color:#F05A22;box-shadow:0 4px 12px rgba(240,90,34,.1);transform:translateY(-1px)}
.r6-xic{width:40px;height:40px;border-radius:8px;background:#FDEAE3;color:#F05A22;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.r6-xic svg{width:20px;height:20px}
.r6-xtx{flex:1;min-width:0}
.r6-xtx b{font-size:14px;font-weight:600;color:rgba(0,0,0,.88);display:block}
.r6-xtx small{font-size:12px;color:rgba(0,0,0,.45)}
.r6-xn{font-size:12px;font-weight:700;color:rgba(0,0,0,.65);background:#f5f5f5;border-radius:8px;padding:2px 9px;flex-shrink:0}

/* 6 — data apps */
.r6-apps .agrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.r6-app{display:flex;align-items:center;gap:11px;background:#fff;border:1px solid #d9d9d9;border-radius:8px;padding:12px 14px;cursor:pointer;transition:.15s}
.r6-app:hover{border-color:#F05A22;box-shadow:0 4px 12px rgba(240,90,34,.08)}
.r6-app .aic{width:34px;height:34px;border-radius:8px;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;color:#fff}
.r6-app .aic svg{width:17px;height:17px}
.r6-app b{font-size:13.5px;font-weight:600;color:rgba(0,0,0,.88)}
.r6-app small{display:block;font-size:11.5px;color:rgba(0,0,0,.45)}

.r6-sec-h{display:flex;align-items:baseline;gap:10px;margin-bottom:2px}
.r6-sec-h h2{margin:0;font-size:16px;font-weight:700;color:rgba(0,0,0,.88)}
.r6-sec-h .m{font-size:13px;color:rgba(0,0,0,.45)}
</style>
"""

# ---------- helpers ----------
# token-only palette for game logo tiles
GAME_COLORS = ["#F05A22","#1677ff","#52c41a","#D8410F","#1677ff","#F3743F",
               "#52c41a","#faad14","#1677ff","#F05A22","#52c41a","#D8410F"]

def spark(points, color, w=92, h=26):
    mn=min(points); mx=max(points); rng=(mx-mn) or 1
    n=len(points); step=w/(n-1)
    pts=[]
    for i,v in enumerate(points):
        x=round(i*step,1)
        y=round(h-3-((v-mn)/rng)*(h-6),1)
        pts.append(f"{x},{y}")
    pl=" ".join(pts)
    dotx,doty=pts[-1].split(",")
    return (f'<svg class="mx-spark" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" aria-hidden="true">'
            f'<polyline points="{pl}" stroke="{color}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<circle cx="{dotx}" cy="{doty}" r="1.9" fill="{color}"/></svg>')

UP='<svg viewBox="0 0 10 10" fill="none"><path d="M5 2.5 8 6.5H2z" fill="currentColor"/></svg>'
DN='<svg viewBox="0 0 10 10" fill="none"><path d="M5 7.5 2 3.5h6z" fill="currentColor"/></svg>'

def delta(txt, up):
    cls="up" if up else "down"
    arr=UP if up else DN
    return f'<span class="mx-delta {cls}">{arr}{txt}</span>'

def cell(val, dtxt, up):
    return (f'<td class="r"><div class="mx-cell"><span class="mx-val">{val}</span>'
            f'{delta(dtxt,up)}</div></td>')

# Games: 6 visible (12 total). Row 1 = NTH with EXACT KPIs.
# columns: Game | DAU | Revenue | NRU | D7 Ret | ARPPU | Crash-free | 7d trend | status
rows = [
  # name, studio, initials, DAU(val,delta,up), Rev, NRU, D7, ARPPU, crash, spark(up?), status
  dict(n="Nghich Thuy Han",s="Game Studio Dreamers",ini="NT",
       dau=("803,230","13.1%",True), rev=("5.75B","16.8%",False), nru=("187,125","26.7%",False),
       d7=("31.4%","2.1%",True), arppu=("387.64K","22.6%",False), crash=("99.6%",None,None),
       spk=[58,61,60,66,72,70,79], up=True, st="watch"),
  dict(n="Lineage 2 Mobile",s="NC Soft & VNGG",ini="L2",
       dau=("612,480","4.4%",True), rev=("9.12B","6.1%",True), nru=("96,540","2.3%",True),
       d7=("38.7%","0.8%",True), arppu=("521.30K","3.5%",True), crash=("99.8%",None,None),
       spk=[40,42,41,45,48,47,52], up=True, st="ok"),
  dict(n="JX1 Castle Siege",s="Game Studio 1",ini="JX",
       dau=("248,910","9.2%",False), rev=("3.41B","11.4%",False), nru=("41,260","18.9%",False),
       d7=("27.6%","3.4%",False), arppu=("298.55K","5.2%",False), crash=("98.9%",None,None),
       spk=[70,66,64,58,55,52,48], up=False, st="risk"),
  dict(n="Dau La Mini",s="Fast Game Studio",ini="DL",
       dau=("431,070","21.7%",True), rev=("2.18B","14.9%",True), nru=("128,400","9.6%",True),
       d7=("22.9%","1.2%",False), arppu=("142.80K","4.1%",True), crash=("99.4%",None,None),
       spk=[30,34,38,44,52,60,68], up=True, st="watch"),
  dict(n="Kiem The Origin",s="Game Studio 1",ini="KT",
       dau=("389,640","2.8%",True), rev=("6.07B","1.9%",True), nru=("58,910","0.7%",False),
       d7=("34.1%","0.5%",True), arppu=("445.12K","2.0%",True), crash=("99.7%",None,None),
       spk=[50,52,51,53,52,54,55], up=True, st="ok"),
  dict(n="Vo Lam Truyen Ky",s="VNGGames",ini="VL",
       dau=("517,820","7.3%",True), rev=("8.44B","3.2%",True), nru=("72,330","11.5%",False),
       d7=("41.2%","1.6%",True), arppu=("612.90K","4.8%",True), crash=("99.9%",None,None),
       spk=[44,45,48,47,50,54,57], up=True, st="ok"),
]

def status_html(st):
    lbl={"ok":"Healthy","watch":"Watch","risk":"At risk"}[st]
    return f'<span class="mx-status {st}"><span class="mx-dot {st}"></span>{lbl}</span>'

def crash_html(v):
    pct=float(v.replace("%",""))
    col="#52c41a" if pct>=99.5 else ("#faad14" if pct>=99.0 else "#ff4d4f")
    return f'<td class="r"><span class="mx-val" style="color:{col}">{v}</span></td>'

tbody=[]
for i,r in enumerate(rows):
    col=GAME_COLORS[i]
    spkcol = "#52c41a" if r["up"] else "#ff4d4f"
    tr=[]
    tr.append('<tr>')
    tr.append(f'<td><div class="mx-game"><span class="mx-logo" style="background:{col}">{r["ini"]}</span>'
              f'<span class="mx-gn"><b>{r["n"]}</b><small>{r["s"]}</small></span></div></td>')
    tr.append(cell(r["dau"][0],r["dau"][1],r["dau"][2]))
    tr.append(cell(r["rev"][0],r["rev"][1],r["rev"][2]))
    tr.append(cell(r["nru"][0],r["nru"][1],r["nru"][2]))
    tr.append(cell(r["d7"][0],r["d7"][1],r["d7"][2]))
    tr.append(cell(r["arppu"][0],r["arppu"][1],r["arppu"][2]))
    tr.append(crash_html(r["crash"][0]))
    tr.append(f'<td class="c">{spark(r["spk"],spkcol)}</td>')
    tr.append(f'<td class="c">{status_html(r["st"])}</td>')
    tr.append('</tr>')
    tbody.append("".join(tr))

# portfolio total row
tot_row=('<tr class="tot"><td><div class="mx-game"><span class="mx-logo" style="background:rgba(0,0,0,.06);color:rgba(0,0,0,.65)">Σ</span>'
         '<span class="mx-gn"><b>Portfolio total</b><small>6 of 12 games shown</small></span></div></td>'
         '<td class="r">3,003,150</td><td class="r">34.97B</td><td class="r">584,565</td>'
         '<td class="r">32.7%</td><td class="r">&mdash;</td><td class="r">99.6%</td>'
         '<td class="c">&mdash;</td><td class="c"><span class="mx-status watch"><span class="mx-dot watch"></span>Watch</span></td></tr>')
tbody.append(tot_row)
tbody_html="\n".join(tbody)

# ---------- HOME markup ----------
home = f"""
<div class="r6">

  <!-- 1 greeting + search + AskAI + chips -->
  <div class="r6-greet">
    <div class="gt"><h1>Good morning, vyvhy</h1><p>Tuesday, 30 Jun 2026 · 6 of 12 games in your portfolio</p></div>
    <div class="r6-search"><span class="si" data-ic="search"></span><input placeholder="Search games, dashboards, metrics, datasets…"/></div>
    <button class="r6-ask"><span class="wic" data-ic="sparkle"></span>Ask AI</button>
  </div>
  <div class="r6-chips">
    <span class="r6-chip">Why is NTH revenue down?</span>
    <span class="r6-chip">Compare D7 across my games</span>
    <span class="r6-chip">Top revenue movers WoW</span>
    <span class="r6-chip">Build a retention dashboard</span>
  </div>

  <!-- 2 AI alert strip -->
  <div class="r6-alerts">
    <div class="r6-alert err">
      <span class="ai-ic" data-ic="alert"></span>
      <div class="ai-tx">
        <div class="t"><span class="lvl">Error</span>JX1 · pipeline delay</div>
        <div class="d">payment_log 2h late vs 06:00 cron — DAG <b>jx1_payment</b> retrying; revenue may be partial.</div>
      </div>
      <div class="ai-act"><a class="ai-link" href="#">View DAG</a><button class="ai-x" onclick="this.closest('.r6-alert').remove()">&times;</button></div>
    </div>
    <div class="r6-alert warn">
      <span class="ai-ic" data-ic="alert"></span>
      <div class="ai-tx">
        <div class="t"><span class="lvl">Warning</span>Gunny Origin · retention drop</div>
        <div class="d">D7 &minus;5pt WoW (17%); early churn from 6/28 UA burst.</div>
      </div>
      <div class="ai-act"><a class="ai-link" href="#">Investigate</a><button class="ai-x" onclick="this.closest('.r6-alert').remove()">&times;</button></div>
    </div>
    <div class="r6-logmeta">
      <span class="lm-ic" data-ic="info"></span>
      <b>Logs</b> 7 tracked<span class="sep"></span><span class="ok">3 passed</span><span class="sep"></span><span class="miss">2 missing</span> (1 resolved)<span class="sep"></span>1 awaiting
    </div>
  </div>

  <!-- 3 HERO portfolio matrix -->
  <div class="r6-matrix">
    <div class="mx-head">
      <span class="bar"></span><h2>Portfolio overview</h2><span class="cnt">6 / 12 games</span>
      <span class="grow"></span>
      <div class="mx-legend">
        <span><i style="background:#52c41a"></i>Healthy</span>
        <span><i style="background:#faad14"></i>Watch</span>
        <span><i style="background:#ff4d4f"></i>At risk</span>
      </div>
    </div>
    <div class="mx-scroll">
      <table class="mx-tbl">
        <thead><tr>
          <th>Game</th>
          <th class="r">DAU</th>
          <th class="r">Revenue</th>
          <th class="r">NRU</th>
          <th class="r">D7 Ret</th>
          <th class="r">ARPPU</th>
          <th class="r">Crash-free</th>
          <th class="c">7-day trend</th>
          <th class="c">Status</th>
        </tr></thead>
        <tbody>
        {tbody_html}
        </tbody>
      </table>
    </div>
    <div class="mx-foot">
      <span class="note">Compared vs previous 7 days · revenue in VND · updated 2 min ago</span>
      <button class="mx-showall">Show all 12 games</button>
    </div>
  </div>

  <!-- 4 Recent views + Favourite dashboards -->
  <div class="r6-two">
    <div class="r6-card">
      <div class="ch"><span class="ci" data-ic="calendar"></span><h3>Recent views</h3><span class="grow"></span><a href="#">View all</a></div>
      <div class="r6-rows">
        <div class="r6-rrow"><span class="ri" style="background:#F05A22" data-ic="dashboard"></span><div class="rtx"><b>My Game Overview</b><small>just now</small></div><span class="rt-type">Dashboard</span></div>
        <div class="r6-rrow"><span class="ri" style="background:#1677ff" data-ic="grid"></span><div class="rtx"><b>Cube Playground</b><small>51m ago</small></div><span class="rt-type">App</span></div>
        <div class="r6-rrow"><span class="ri" style="background:#52c41a" data-ic="game"></span><div class="rtx"><b>Nghich Thuy Han</b><small>36m ago</small></div><span class="rt-type">Game</span></div>
        <div class="r6-rrow"><span class="ri" style="background:#D8410F" data-ic="barchart"></span><div class="rtx"><b>D7 Retention</b><small>3h ago</small></div><span class="rt-type">Metric</span></div>
      </div>
    </div>
    <div class="r6-card">
      <div class="ch"><span class="ci" data-ic="star"></span><h3>Favourite dashboards</h3><span class="grow"></span><a href="#">Manage</a></div>
      <div class="r6-rows">
        <div class="r6-rrow"><span class="ri" style="background:#F05A22" data-ic="dashboard"></span><div class="rtx"><b>KPI Overview — NTH</b><small>Nghich Thuy Han</small></div><span class="rt-star" data-ic="star"></span></div>
        <div class="r6-rrow"><span class="ri" style="background:#1677ff" data-ic="dashboard"></span><div class="rtx"><b>Revenue Deep-dive</b><small>Lineage 2 Mobile</small></div><span class="rt-star" data-ic="star"></span></div>
        <div class="r6-rrow"><span class="ri" style="background:#52c41a" data-ic="dashboard"></span><div class="rtx"><b>Retention Cohort</b><small>JX1 Castle Siege</small></div><span class="rt-star" data-ic="star"></span></div>
        <div class="r6-rrow"><span class="ri" style="background:#D8410F" data-ic="dashboard"></span><div class="rtx"><b>Operation</b><small>GS1 workspace</small></div><span class="rt-star" data-ic="star"></span></div>
      </div>
    </div>
  </div>

  <!-- 5 Explore by data type -->
  <div class="r6-explore">
    <div class="r6-sec-h"><h2>Explore by data type</h2><span class="m">Browse everything in the platform</span></div>
    <div class="xgrid" style="margin-top:12px">
      <div class="r6-xtile"><span class="r6-xic" data-ic="dashboard"></span><div class="r6-xtx"><b>Dashboards</b><small>Saved boards</small></div><span class="r6-xn">124</span></div>
      <div class="r6-xtile"><span class="r6-xic" data-ic="barchart"></span><div class="r6-xtx"><b>Metrics</b><small>Defined KPIs</small></div><span class="r6-xn">86</span></div>
      <div class="r6-xtile"><span class="r6-xic" data-ic="grid"></span><div class="r6-xtx"><b>Datasets / Tables</b><small>Source tables</small></div><span class="r6-xn">340</span></div>
      <div class="r6-xtile"><span class="r6-xic" data-ic="game"></span><div class="r6-xtx"><b>Games</b><small>Accessible / total</small></div><span class="r6-xn">12 / 52</span></div>
      <div class="r6-xtile"><span class="r6-xic" data-ic="info"></span><div class="r6-xtx"><b>Data Wiki</b><small>Docs &amp; guides</small></div><span class="r6-xn">30</span></div>
    </div>
  </div>

  <!-- 6 Data apps -->
  <div class="r6-apps">
    <div class="r6-sec-h"><h2>Data apps</h2><span class="m">Specialised tools &amp; live artifacts</span></div>
    <div class="agrid" style="margin-top:12px">
      <div class="r6-app"><span class="aic" style="background:#1677ff" data-ic="grid"></span><div><b>Cube Playground</b><small>Explore the semantic cube</small></div></div>
      <div class="r6-app"><span class="aic" style="background:#F05A22" data-ic="barchart"></span><div><b>pLTV Explorer</b><small>Predicted LTV models</small></div></div>
      <div class="r6-app"><span class="aic" style="background:#52c41a" data-ic="realtime"></span><div><b>S2S Tracker</b><small>Server-to-server events</small></div></div>
      <div class="r6-app"><span class="aic" style="background:#722ed1 0,#722ed1" data-ic="code"></span><div><b>SDK Inspector</b><small>Client SDK debugging</small></div></div>
      <div class="r6-app"><span class="aic" style="background:#D8410F" data-ic="manage"></span><div><b>Semantic Layer</b><small>Model definitions</small></div></div>
      <div class="r6-app"><span class="aic" style="background:#1677ff" data-ic="sparkle"></span><div><b>MCP Tools</b><small>AI agent connectors</small></div></div>
    </div>
  </div>

</div>
"""

# fix off-token color slipped into SDK Inspector
home = home.replace('style="background:#722ed1 0,#722ed1"','style="background:#D8410F"')

# ---------- JS ----------
js = """
function paintIcons(){
  document.querySelectorAll('[data-ic]').forEach(function(el){
    var k=el.getAttribute('data-ic');
    if(ICON[k] && !el.dataset.painted){ el.innerHTML=ICON[k]; el.dataset.painted='1'; }
  });
}
function toggleSidebar(){ document.querySelector('.sidebar').classList.toggle('collapsed'); }
function navSecToggle(s){ var el=document.querySelector('.nav-sec[data-sec="'+s+'"]'); if(el) el.classList.toggle('col'); }
function accountToggle(){}
"""

# ---------- assemble ----------
out = io.StringIO()
out.write("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n")
out.write("<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n")
out.write("<title>Analytics Home — Portfolio Control Room</title>\n")
out.write('<link rel="preconnect" href="https://fonts.googleapis.com">\n')
out.write('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n')
out.write('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')
out.write(style)
out.write(extra_css)
out.write("\n</head>\n<body>\n<div class=\"app\">\n")
out.write(sidebar)
out.write('\n<div class="main"><div id="root" style="flex:1;display:flex;flex-direction:column;min-height:0">')
out.write('<div class="home2 nexus" style="padding:18px 24px 60px">')
out.write(home)
out.write('</div></div></div>\n</div>\n')
out.write("<script>\n")
out.write(icon)
out.write("\n")
out.write(js)
out.write("\npaintIcons();\n")
out.write("</script>\n</body>\n</html>\n")

target = pathlib.Path("/Users/lap15847/code/analytics-prototype/design-demos/r6-matrix.html")
target.write_text(out.getvalue())
print("WROTE", target, len(out.getvalue()), "bytes")
