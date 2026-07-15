# Role-adaptive Home — shared spec for 3 design directions

You are designing a mockup of the **Home page** of VNGGames' internal analytics platform
("Analytics Zone"). The KEY IDEA: the Home **auto-adapts to the logged-in user's role** —
there is **NO "view as role" switcher in the UI** (in production the role is known from SSO /
the permission system). For this mockup, the role is chosen by a URL query param
`?role=game|allgames|crossgame|product` (default `game`) **only so we can screenshot each
variant** — do NOT render any visible role-switcher control on the page.

Desktop web, design at **1440px** wide. Output ONE self-contained static HTML file
(inline CSS + a small inline `<script>` that reads `?role=` and renders the matching variant).
Vanilla JS/HTML/CSS, no build. Charts = clean inline SVG with the exact numbers below.
Game/app/miniapp thumbnails = labeled gray placeholders (honest, no fake photos).

## HARD CONSTRAINTS
- All UI copy in ENGLISH. Keep proper nouns / game titles as-is.
- No AI-slop: no purple gradients, no emoji-as-icons, no neon-on-dark-blue. Inline SVG line icons, honest borders.
- Body never scrolls horizontally.
- **No role switcher UI.** Role comes only from `?role=`.

## IUAI DESIGN TOKENS
- Primary orange #F05A22 (hover #F3743F, pressed #D8410F, light tint #FDEAE3)
- Ink #1f1f1f · Muted #595959 / #8a8f98 · Border #d9d9d9 / #f0f0f0
- App bg #f5f5f5 · Card #ffffff · Positive #52c41a · Negative #ff4d4f
- Radius 6–8px · Shadow sm: 0 1px 2px rgba(16,24,40,.05)
- Fonts: Inter (primary), IBM Plex Sans, JetBrains Mono. The orange must stay the brand accent in every variant.

## CONSTANT CHROME (same for all roles)
- **Left sidebar (~230px):** "A" mark + "Analytics Zone"; nav: Analytics Home (active), My dashboards, Game Dashboard 2.0, My apps; sections QUICK ACCESS, SETTINGS (Dashboard/Permission/Workspace Settings); bottom user chip (changes per role, see below).
- **Top bar:** greeting "Good morning, {firstName}" (name per role) + center search ("Search dashboards, metrics, datasets, games — or ask a question…") + "Ask AI" button + bell(24) + avatar.
- **Right rail** exists in all roles but its content adapts (see each role).
- Floating bottom-right "Ask AI" pill.

You may keep lower sections (Data apps / Explore by data type / Data Wiki / Blog) LIGHT or omit
Wiki/Blog to focus effort on the role-differentiating zones. Explore-by-data-type tile row is nice to keep.

---
## THE 4 ROLES (same content across all 3 design options; options differ only in HOW the layout adapts)

### role=game  →  Game / Studio analyst
- User chip: "Vy Vo · Studio Analyst · Game Studio Dreamers" (avatar V).
- Mental model: owns ONE game (a few at most). Home is about **their game**.
- HERO "Key metrics" for **Nghich Thuy Han** (a game selector pill "Nghich Thuy Han ▾" limited to their studio's games):
  Gross Booking 1.2B ▼50.1% (vs prev 80.33M) · AOV 23.2K ▲10.1% · PU 6,329 ▲10.1% · CVR% 87.3% ▲10.1%
  + Distribution By Shop donut (IAP 19.7% / WEB 80.3%, total 362.6k) + Weekly Gross Booking grouped bars (Mon–Sun, this vs prev).
- Signature section: **"Your games"** = only their studio's games: Nghich Thuy Han · Game Studio Dreamers; Dau La Mini · Fast Game Studio (studio-scoped, 2–3 games).
- Right rail: AI summary about NTH; "Your dashboards" (KPI Overview — NTH, Revenue Deep-dive); Quick actions.

### role=allgames  →  All-games / FP&A / Dept head
- User chip: "An Nguyen · FP&A Analyst · Finance" (avatar A). Can view ALL 52 games.
- Mental model: **portfolio / financial oversight** across all games; compare studios.
- HERO "Portfolio metrics" (scope = ALL GAMES, no single-game selector; instead a scope pill "All games · 52"):
  Total Gross Booking 48.6B ▲8.4% (vs prev 44.8B) · Total PU 512K ▲6.2% · Blended ARPPU 94.9K ▼2.1% · Active games 52 (▲3)
  + a chart: "Gross Booking by studio" (bars: GS1, GS2, Dreamers, Fast, VNGG…) OR revenue trend.
- Signature section: **"Games leaderboard"** — a ranked table of top games by revenue with trend + share:
  1. Nghich Thuy Han — 12.1B — ▲12% — 24.9% share
  2. Lineage 2 Mobile — 9.4B — ▲6% — 19.3%
  3. JX1 Castle Siege — 7.8B — ▼2% — 16.0%
  4. Gunny Origin — 5.2B — ▲18% — 10.7%
  5. Kiem The Origin — 4.1B — ▲4% — 8.4%
  (columns: Rank · Game · Studio · Gross Booking · Δ vs prev · % of portfolio · mini sparkline)
- Right rail: AI summary at portfolio level (which studios up/down, refund anomaly); "Finance dashboards" (Payment & Revenue Realtime, Gross Booking, Revenue vs Net); Quick actions (Export portfolio report…).

### role=crossgame  →  Cross-game / non-owner specialist (e.g. central LiveOps / Payment Ops)
- User chip: "Trang Le · LiveOps Analyst · Central LiveOps" (avatar T). Owns NO game; watches ONE metric-theme across ALL games.
- Mental model: **one metric compared across many games** + cross-game reports.
- HERO: a **cross-game metric focus**, e.g. "IAP Refund — all games":
  Refund rate 1.8% ▼0.3pt · Refund amount 214M ▲5.0% · Disputes 1,204 ▼8% · Auto-approved 92% ▲1pt
  + chart: "Refund rate by studio" horizontal bars (GS1 2.1%, GS2 1.4%, Dreamers 1.9%, Fast 1.2%, VNGG 2.4%).
- Signature section: **"Cross-game watchlist"** — several cross-cutting metrics, each with a tiny per-game breakdown:
  • IAP Refund rate — 1.8% avg — top offender: VNGG 2.4%
  • Level-up completion (D7) — 61% avg — lowest: JX1 48%
  • Payment success rate — 97.3% avg — dip: Gunny 95.1%
  • D7 Retention — 29% avg — best: NTH 31%
  Plus a list "Cross-game reports": "Level-up performance — all games", "IAP refund by studio", "Payment funnel cross-game".
- No "Your games" (they own none) — replace with the watchlist above.
- Right rail: AI summary about cross-game anomalies; "Cross-game reports"; Quick actions.

### role=product  →  Product / Miniapps analyst
- User chip: "Huy Pham · Product Analyst · Miniapps" (avatar H). Barely game-related.
- Mental model: **product/miniapp analytics**, not game KPIs.
- HERO "Miniapp metrics" (scope pill "All miniapps · 8"):
  MAU 1.24M ▲9.0% · New users 82K ▲12% · D7 Retention 24% ▲1pt · Feature adoption 63% ▲4pt
  + chart: "Weekly active users" line/bars + a funnel or adoption donut.
- Signature section: **"Your miniapps"** (replaces "Your games") — product tiles:
  Payment Mini · Fintech · MAU 420K; Rewards Hub · Growth · MAU 310K; Event Center · LiveOps · MAU 180K; Referral · Growth · MAU 96K.
- Right rail: AI summary about product/miniapp; "Product dashboards" (Adoption funnel, Retention cohort, Feature usage); Quick actions.

---
## WHAT DIFFERS BETWEEN THE 3 OPTIONS
The role CONTENT above is identical across options. The options differ ONLY in **how strongly the
layout adapts** per role — your specific direction is in your individual prompt (A / B / C).

## DELIVERABLE
One HTML file (path in your prompt). Reads `?role=`; renders that role's Home; no switcher UI.
Must look like a real, premium analytics home at 1440px for each role.
