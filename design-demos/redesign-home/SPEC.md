# Redesign Spec — Analytics Home (VNGGames "Analytics Zone")

You are redesigning the **Home page** of a real internal analytics platform used by
game studios at VNGGames. The audience is Product Owners, analysts, marketing/UA teams,
and studio operators who log in daily to check game KPIs, open dashboards, and explore data.

This is a **desktop web app** (not mobile). Design at **1440px wide** content viewport.
Output a **single self-contained static HTML file** (inline CSS, no build step, no external JS
except Google Fonts + optionally Chart rendering via inline SVG/canvas or a CDN charting lib).
Vanilla HTML/CSS is fine — this is a visual design mockup, not a functional build. Charts can be
static SVG that LOOKS real (real-looking bars/donut with the exact numbers below).

## HARD CONSTRAINTS
- **All UI copy in ENGLISH.** Keep proper nouns / game titles as-is (they may be Vietnamese).
- Use the REAL content below verbatim. Do NOT invent extra fake stats or filler sections.
- No AI-slop: no purple gradients, no emoji-as-icons, no generic neon-on-dark-blue.
  Use crisp icons (inline SVG line icons, or simple geometric glyphs), honest borders.
- Responsive: page body must never scroll horizontally; wide content scrolls in its own container.
- Fonts available: Inter (primary), IBM Plex Sans, JetBrains Mono. Google Fonts link allowed.

## BRAND / DESIGN TOKENS (the existing IUAI design system)
- Primary/orange: #F05A22   hover #F3743F   pressed #D8410F   light tint #FDEAE3
- Ink/text: #1f1f1f    Muted text: #595959    Border: #d9d9d9 / #f0f0f0
- App background: #f5f5f5   Card surface: #ffffff
- Positive/green: #52c41a   Negative/red: #ff4d4f
- Radius: 6–8px (design system is fairly tight-cornered)
- Shadows (system): sm = 0 1px 2px rgba(16,24,40,.04),0 1px 3px rgba(16,24,40,.05);
                    md = 0 10px 28px rgba(16,24,40,.09)

Depending on your assigned design logic you may extend/reinterpret these — but the orange
#F05A22 must remain the recognizable brand accent in every variant.

## PAGE STRUCTURE & EXACT CONTENT

### Left sidebar (fixed, ~230px)
- Brand: square "A" mark + "Analytics Zone" (collapsible ‹ button)
- Section "ANALYTICS": Analytics Home (active), My dashboards, Game Dashboard 2.0, My apps
- Section "QUICK ACCESS" (expandable)
- Section "SETTINGS": Dashboard Settings, Permission Settings, Workspace Settings
- Bottom user chip: avatar "V" · "vyvhy" · "Product Owner"

### Top bar
- Greeting: "Good morning, Vy" (with a small sparkle/star glyph)
- Center search: placeholder "Search dashboards, metrics, datasets, games — or ask a question…"
- Right: primary "Ask AI" button (with icon), notifications bell (badge "24"), user avatar "V"

### Main column — sections in this order

**1. Key metrics** (heading) + right-aligned game selector dropdown "Nghich Thuy Han"
Four KPI cards:
- Gross Booking — 1.2B — ▼ 50.1% vs prev. (80.33M)   [negative/red]
- AOV — 23.2K — ▲ 10.1% vs prev. (9.33K)   [positive/green]
- PU — 6,329 — ▲ 10.1% vs prev. (9.33K)   [positive/green]
- CVR% — 87.3% — ▲ 10.1% vs prev. (79.7%)   [positive/green]

**2. Two charts side by side**
- "Distribution By Shop" — donut chart, center label "Total 362.6k", legend: IAP (19.7%) orange, WEB (80.3%) blue
- "Weekly Gross Booking" — grouped bar chart, x-axis Mon–Sun, two series: "This period" (orange) vs "Prev period" (blue)

**3. Recent views** (heading, ⚡ glyph)
Three cards, each with a small type tag:
- [GAME] "Nghich Thuy Han" · Game Studio Dreamers · 30m ago
- [DASHBOARD] "KPI Overview — NTH" · Game Studio Dreamers · 1h ago
- [DASHBOARD] "Revenue Deep-dive" · Builder · 2h ago

**4. Pinned dashboards** (heading ⭐, right link "Edit")
Three cards, each shows workspace label + title + subtitle + a star:
- My workspace · "KPI Overview — NTH" · Nghich Thuy Han
- GDS workspace · "Marketing" · 658 - Kiem Thế Origin
- GS1 workspace · "Operation" · 162 - JX1 Công Thành Chiến

**5. Data apps · your pinned apps** (heading, right button "Browse all apps →")
Three app cards (icon + title + tag + subtitle + favorite star):
- Cube Playground [Popular] — "Drag-and-drop query builder"
- pLTV Explorer — "Predicted lifetime value"
- Semantic Layer [New] — "Standard metric definitions"

**6. Explore by data type** (heading, sub "· browse all data assets")
Five tiles (icon + label + count/sub):
- Dashboards — "Visual reports" — 124
- Metrics — "Standard definitions" — 86
- Datasets / Tables — "Raw data sources" — 340
- Games — "By game title" — 🔒 12 / 52
- Data Wiki — "Docs & guidelines" — 30

**7. Your games** (heading, sub "· games you can access", right button "🔒 Request access")
Grid of game cards (thumbnail + title + studio). Use gray image placeholders (labeled) for thumbnails:
- Nghich Thuy Han · Game Studio Dreamers
- Lineage 2 Mobile · NC Soft & VNGG
- JX1 Castle Siege · Game Studio 1
- Dau La Mini · Fast Game Studio
- Kiem The Origin · Game Studio 1
- Vo Lam Truyen Ky · VNGGames
- Gunny Origin · VNGGames
- Au Di Nhe · VNGGames
- + a "Show all 12" affordance

**8. Data Wiki** (heading, right button "Open Wiki")
Tab row: Guideline (active) / Knowledge sharing / Metric definitions / Data sources
Four article cards (category tag + title + one-line desc + author avatar + date + read time).
Use gray image placeholders for the article thumbnails:
- [Guideline] "Data Dictionary — Core metrics" — Understand DAU, NRU, ARPPU, Retention… and exactly how each one is calculated. — Data Platform · Jun 15 · 5 min read
- [Guideline] "How to read Cohort Retention" — How to interpret cohort tables and common mistakes when comparing across games. — Analytics Team · Jun 12 · 7 min read
- [Metric definitions] "Revenue vs Gross Bookings" — When to use each metric, and why net revenue differs from gross bookings. — Finance Data · Jun 10 · 4 min read
- [Data sources] "Connecting a new game dataset" — Step-by-step guide to onboard a game's data into the analytics platform. — Data Eng · Jun 8 · 6 min read

**9. Blog** (heading, right button "View all")
One large feature card + three compact side items. Gray image placeholders.
- Feature: Jun 12, 2026 · Product — "Analytics Platform 2.0 — what's new" — A faster home, semantic metrics and AI-assisted search. Everything that shipped this quarter, and how to use it.
- Side: Jun 10, 2026 · News — "Ballistic Hero joins the ecosystem" — Early data shows strong D1 retention and promising monetization.
- Side: Jun 8, 2026 · Release — "New: Gross Booking dashboard" — Real-time booking volume and cross-market comparisons.
- Side: Jun 5, 2026 · Insight — "Unlocking enterprise data for agentic AI" — Your AI agents are only as good as the data behind them.

### Right rail (~340px) — currently under-used, make it earn its space
**A. AI summary** (dark card, right selector "Today")
- Performance: Gross Booking reached $12K (+5% vs. yesterday). CCU peaked at 8,500 during golden hours.
- Technical: All pipelines running smoothly. 1 minor log delay detected at 02:00 AM (Resolved).
- Recommendation: Launch a 24-hour flash event to boost mid-tier spenders.

**B. GDS Workspace** (heading, sub "7d · views", right link "Browse all")
Three rows with a mini sparkline + trend:
- Game Performance Monthly — Standard · All studios — ▲ +12% — 9.1k
- Marketing Funnel Overview — Standard · UA Team — ▲ +6% — 5.4k
- Payment & Revenue Realtime — Standard · Finance — ▼ -2% — 7.8k

**C. Quick actions** (heading)
- Create new dashboard
- Ask AI about your data
- Browse metrics catalog

**D. Tip card** — "Type your question in the search box above — AI will build the chart for you."

### Floating
- Bottom-right floating "Ask AI" button (primary orange, pill).

## KNOWN PROBLEMS TO FIX (why we're redesigning)
1. Too cluttered — many sections stacked vertically at even weight; no clear hierarchy of what matters most.
2. Right column is mostly empty below the AI summary — wasted space.
3. Feels "demo-ish", not premium — card/spacing/typography not refined enough.
4. Visually flat — everything is one gray+orange tone, no focal point, no "wow".

Your redesign must visibly improve at least #1 and #3, and address #2 and #4 within your design logic.

## DELIVERABLE
A single HTML file (path told to you). It should look like a real, shippable, premium
analytics home when screenshotted at 1440px wide. Prioritize: clear visual hierarchy,
confident typography, purposeful use of the orange accent, and refined spacing.
