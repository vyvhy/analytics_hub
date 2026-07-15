# -*- coding: utf-8 -*-
import io

STYLE = io.open('/tmp/p_style.html', 'r', encoding='utf-8').read()
SIDEBAR = io.open('/tmp/p_sidebar.html', 'r', encoding='utf-8').read()
ICON = io.open('/tmp/p_icon.js', 'r', encoding='utf-8').read()

# Severity colors (from source tokens)
C = {'err': '#ff4d4f', 'warn': '#faad14', 'ok': '#52c41a', 'info': '#1677ff'}

# ---- DATA ----
GAMES = [
    ('Nghich Thuy Han', 'Game Studio Dreamers'),
    ('Lineage 2 Mobile', 'NC Soft & VNGG'),
    ('JX1 Castle Siege', 'Game Studio 1'),
    ('Dau La Mini', 'Fast Game Studio'),
    ('Kiem The Origin', 'Game Studio 1'),
    ('Vo Lam Truyen Ky', 'VNGGames'),
]
# KPIs for Nghich Thuy Han: label, value, dir(up/down), change, prev-note
KPIS = [
    ('DAU', '803,230', 'up', '13.1%', 'PoP'),
    ('Revenue', '5.75B', 'down', '16.8%', 'PoP'),
    ('NRU', '187,125', 'down', '26.7%', 'PoP'),
    ('D7 Retention', '31.4%', 'up', '2.1%', 'PoP'),
    ('ARPPU', '387.64K', 'down', '22.6%', 'PoP'),
    ('Crash-free', '99.6%', 'up', '0.1pt', 'PoP'),
]
AI = [
    ('err', 'JX1 · pipeline delay', 'payment_log 2h late vs 06:00 cron — DAG jx1_payment retrying; revenue may be partial.'),
    ('warn', 'Gunny Origin · retention drop', 'D7 -5pt WoW (17%); early churn from 6/28 UA burst.'),
    ('warn', 'NTH · revenue -16.8%', 'Concentrated in SEA pack; ARPPU -22.6%.'),
    ('ok', 'Lineage 2 Mobile · healthy', 'DAU +4%, revenue +5.2%, crash-free 99.0%.'),
    ('info', 'Logs', '7 tracked · 3 passed · 2 missing (1 resolved) · 1 awaiting.'),
]
RECENT = [
    ('dashboard', 'My Game Overview', 'Dashboard', 'just now'),
    ('app', 'Cube Playground', 'App', '51m'),
    ('game', 'Nghich Thuy Han', 'Game', '36m'),
    ('metric', 'D7 Retention', 'Metric', '3h'),
]
FAVS = [
    ('KPI Overview — NTH', 'Nghich Thuy Han'),
    ('Revenue Deep-dive', 'Lineage 2 Mobile'),
    ('Retention Cohort', 'JX1 Castle Siege'),
    ('Operation', 'GS1 workspace'),
]
EXPLORE = [
    ('dashboard', '#FDEAE3', '#F05A22', 'Dashboards', 'Visual reports', '124'),
    ('grid', '#ecfdf5', '#52c41a', 'Metrics', 'Standard definitions', '86'),
    ('code', '#f5f3ff', '#7c3aed', 'Datasets / Tables', 'Raw data sources', '340'),
    ('game', '#fff7ed', '#ea580c', 'Games', 'By game title', '12/52'),
    ('users', '#FDEAE3', '#4f46e5', 'Data Wiki', 'Docs &amp; guidelines', '30'),
]
APPS = [
    ('code', 'Cube Playground', 'Drag-and-drop query builder', 'Popular', 'hot'),
    ('barchart', 'pLTV Explorer', 'Predicted lifetime value', '', ''),
    ('realtime', 'S2S Tracker', 'Server-to-server events', '', ''),
    ('grid', 'SDK Inspector', 'SDK versions &amp; login logs', '', ''),
    ('grid', 'Semantic Layer', 'Standard metric definitions', 'New', 'new'),
    ('manage', 'MCP Tools', '500+ data connectors', '', ''),
]

# tyBadge mapping copied from source M={}
TYBADGE = {
    'game': ('game', 'Game', '#fff7ed', '#D8410F'),
    'dashboard': ('barchart', 'Dashboard', '#FDEAE3', '#F3743F'),
    'metric': ('grid', 'Metric', '#ecfdf5', '#52c41a'),
    'app': ('code', 'App', '#FDEAE3', '#4f46e5'),
}

def ic(name):
    return '<span data-ic="%s"></span>' % name

def tybadge(kind):
    m = TYBADGE.get(kind, TYBADGE['dashboard'])
    return ('<span class="tybadge" style="background:%s;color:%s">%s%s</span>'
            % (m[2], m[3], ic(m[0]), m[1]))

# ---- HERO row: greeting + search + Ask AI + suggested chips ----
hero = []
hero.append('<div class="sec" style="margin-bottom:16px">')
hero.append('<div class="hub-greet" style="color:#1f1f1f;font-size:20px;font-weight:700;display:flex;align-items:center;gap:8px;margin-bottom:10px">'
            + '<span data-ic="sparkle" style="width:20px;height:20px;color:#F05A22;display:inline-flex"></span> Good morning, Vy</div>')
hero.append('<div style="display:flex;gap:10px;align-items:center">')
hero.append('<div class="hsearch" style="flex:1;max-width:none">'
            + '<input placeholder="Search dashboards, metrics, datasets, games — or ask a question…">'
            + '<span class="hs-ic" data-ic="search"></span></div>')
hero.append('<button class="nbtn pri" style="height:40px;display:inline-flex;align-items:center;gap:6px" onclick="#">'
            + '<span data-ic="sparkle" style="width:15px;height:15px;display:inline-flex"></span> Ask AI</button>')
hero.append('</div>')
# suggested chips row (use real .hub-chip; on light bg the .home2.nexus variant applies)
chips = ['DAU last 7 days', 'Top games by revenue', 'D7 retention this month', 'This month vs last month']
chiphtml = '<span class="sec-h .sub" style="font-size:13px;color:var(--muted);font-weight:600">Suggested:</span>'
chiphtml = '<span style="font-size:13px;color:var(--muted);font-weight:600">Suggested:</span>'
for i, c in enumerate(chips):
    pre = '<span data-ic="sparkle" style="width:13px;height:13px;display:inline-flex"></span> ' if i == 0 else ''
    chiphtml += '<span class="hub-chip" onclick="#">%s%s</span>' % (pre, c)
hero.append('<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:12px">' + chiphtml + '</div>')
hero.append('</div>')
HERO = '\n'.join(hero)

# ---- HERO 2-col: Key metrics (left) + AI daily summary (right) ----
# game pills using real .gd-tabsrow/.gd-tab
pills = '<div class="gd-tabsrow" style="border-bottom:1px solid var(--border);padding:0;margin:-2px 0 14px">'
selpills = ['Nghich Thuy Han', 'Lineage 2 Mobile', 'JX1 Castle Siege']
for i, g in enumerate(selpills):
    cls = 'gd-tab active' if i == 0 else 'gd-tab'
    pills += '<div class="%s" onclick="pickGame(this)">%s</div>' % (cls, g)
pills += '</div>'

kpi_cards = ''
for (label, val, d, chg, note) in KPIS:
    arrow = '▲' if d == 'up' else '▼'
    kpi_cards += ('<div class="kpi"><div class="label">%s <span class="iq" data-ic="info"></span></div>'
                  '<div class="val">%s</div>'
                  '<div class="chg %s">%s %s <span class="pv">vs prev. (%s)</span></div></div>'
                  % (label, val, d, arrow, chg, note))

left_card = ('<div class="card" style="margin-bottom:0">'
             '<div class="sec-h" style="margin:0 0 12px"><span class="bar"></span>'
             '<h2>Key metrics</h2><span class="sub">· daily report</span></div>'
             + pills +
             '<div class="kpi-grid">' + kpi_cards + '</div></div>')

ai_items = ''
for (sev, title, detail) in AI:
    dot = ('<span style="flex-shrink:0;width:9px;height:9px;border-radius:50%%;margin-top:6px;'
           'background:%s;display:inline-block"></span>' % C[sev])
    ai_items += ('<div class="nrow" style="align-items:flex-start;gap:10px">' + dot +
                 '<div class="nbody"><b>%s</b><p>%s</p></div></div>' % (title, detail))
ai_card = ('<div class="rail-card">'
           '<div class="rail-h"><h3><span class="rail-ic" data-ic="sparkle" style="background:#FDEAE3;color:#F05A22"></span> AI daily summary</h3></div>'
           '<div class="rail-list">' + ai_items + '</div></div>')

HERO2 = ('<div class="sec"><div style="display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:20px;align-items:start">'
         + left_card + ai_card + '</div></div>')

# ---- Two columns: Recent views | Favourite dashboards ----
recent_rows = ''
for (kind, name, src, ago) in RECENT:
    recent_rows += ('<div class="nrow"><div class="nbody">' + tybadge(kind) +
                    '<b>%s</b><p>%s</p></div><span class="act-ago">%s</span></div>' % (name, src, ago))
recent_card = ('<div class="rail-card"><div class="rail-h"><h3>'
               '<span class="rail-ic" data-ic="realtime" style="background:#FDEAE3;color:#F05A22"></span> Recent views</h3></div>'
               '<div class="rail-list">' + recent_rows + '</div></div>')

fav_rows = ''
for (name, sub) in FAVS:
    fav_rows += ('<div class="nrow" onclick="#"><div class="nbody"><small>Dashboard</small>'
                 '<b>%s</b><p>%s</p></div>'
                 '<button class="pinx" title="Favourite" onclick="event.stopPropagation()" style="color:#f59e0b">'
                 '<span data-ic="star" style="display:inline-flex;width:14px;height:14px"></span></button></div>'
                 % (name, sub))
fav_card = ('<div class="rail-card"><div class="rail-h"><h3>'
            '<span class="rail-ic" data-ic="star" style="background:#fff7ed;color:#f59e0b"></span> Favourite dashboards</h3></div>'
            '<div class="rail-list">' + fav_rows + '</div></div>')

TWOCOL = ('<div class="sec"><div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start">'
          + recent_card + fav_card + '</div></div>')

# ---- Your games ----
game_cards = ''
for (name, studio) in GAMES:
    game_cards += ('<div class="fav" onclick="#"><span class="thumb img" title="View game info">'
                   '<img src="assets/_missing.png" alt="%s" onerror="this.style.display=\'none\'"></span>'
                   '<div class="info"><b>%s</b><small>%s</small></div></div>' % (name, name, studio))
# Show all 12 affordance using real .morecell
DN = '<svg viewBox="0 0 20 20" fill="none"><path d="M6 8l4 4 4-4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
game_cards += '<div class="morecell" onclick="#">' + DN + '<span>Show all 12</span></div>'
GAMES_SEC = ('<div class="sec"><div class="sec-h"><span class="bar" style="background:#F05A22"></span>'
             '<h2>Your games</h2><span class="sub">· games you can access</span><span class="grow"></span>'
             '<button class="nbtn" onclick="#"><span data-ic="lock" style="width:13px;height:13px;display:inline-flex;vertical-align:-2px;margin-right:4px"></span>Request access</button></div>'
             '<div class="fav-grid">' + game_cards + '</div></div>')

# ---- Explore by data type ----
xtiles = ''
for (icn, bg, fg, b, small, n) in EXPLORE:
    xtiles += ('<div class="xtile" onclick="#"><span class="xic" style="background:%s;color:%s" data-ic="%s"></span>'
               '<div class="xtx"><b>%s</b><small>%s</small></div><span class="xn">%s</span></div>'
               % (bg, fg, icn, b, small, n))
EXPLORE_SEC = ('<div class="sec"><div class="sec-h"><span class="bar"></span><h2>Explore by data type</h2>'
               '<span class="sub">· browse all data assets</span><span class="grow"></span></div>'
               '<div class="x-grid">' + xtiles + '</div></div>')

# ---- Data apps ----
appcards = ''
for (icn, name, tagline, tag, tagcls) in APPS:
    tagh = ('<span class="app-tag %s">%s</span>' % (tagcls, tag)) if tag else ''
    appcards += ('<a class="appcard" href="#" onclick="return false">'
                 '<span class="aic" data-ic="%s"></span>'
                 '<span class="atx"><b><span class="anm">%s</span>%s</b><small>%s</small></span></a>'
                 % (icn, name, tagh, tagline))
APPS_SEC = ('<div class="sec"><div class="sec-h"><span class="bar" style="background:#7c3aed"></span>'
            '<h2>Data apps</h2><span class="sub">· playgrounds &amp; exploration tools</span><span class="grow"></span></div>'
            '<div class="apps-grid">' + appcards + '</div></div>')

HOME = HERO + HERO2 + TWOCOL + GAMES_SEC + EXPLORE_SEC + APPS_SEC

JS = '''
function pickGame(el){var p=el.parentElement;[].forEach.call(p.children,function(c){c.classList.remove('active');});el.classList.add('active');}
function paintIcons(){document.querySelectorAll('[data-ic]').forEach(function(e){if(ICON[e.dataset.ic])e.innerHTML=ICON[e.dataset.ic];});}
'''

OUT = (
    '<!doctype html><html lang=en><head><meta charset=utf-8>'
    '<meta name=viewport content="width=device-width,initial-scale=1">'
    '<link rel=preconnect href=https://fonts.googleapis.com>'
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel=stylesheet>'
    + STYLE + '</head>'
    '<body><div class="app">' + SIDEBAR +
    '<div class="main"><div id="root" style="flex:1;display:flex;flex-direction:column;min-height:0">'
    '<div class="home2 nexus" style="position:relative;padding:18px 24px 60px">'
    + HOME +
    '</div></div></div></div>'
    '<script>' + ICON + '\n' + JS + '\npaintIcons();</script></body></html>'
)

io.open('/Users/lap15847/code/analytics-prototype/design-demos/r1-cockpit.html', 'w', encoding='utf-8').write(OUT)
print('wrote r1-cockpit.html', len(OUT), 'bytes')
