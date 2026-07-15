# Portfolio view — two modes (VNGGames Analytics Zone / Analytics Hub)

Design the **Portfolio home block** (the multi-game overview that lives in the main content column). It must work well at two very different scopes, and the design should make BOTH feel intentional, not one stretched to fit the other.

## THE TWO MODES (this is the whole point)
**Mode 1 — "My games" (a handful of games).** The user has access to 2–5 specific games, possibly across different studios (e.g. a cross-game analyst, a marketing analyst tracking a few titles). Picking "Portfolio" should give a compact personal scoreboard: totals across just their games + a small comparison. No heavy studio grouping — too few games for that to matter.
Sample data (Mode 1 — 3 games, mixed studios):
- Gunny Origin (Game Studio 1) — Gross Booking 5.2B, ▲18%
- Au Di Nhe (VNGGames) — 1.4B, ▲7%
- Play Together VNG (Game Studio 1) — 0.2B, ▲12%
Totals: GB ~6.8B, PU ~72K, games 3.

**Mode 2 — "Studios / All games" (whole studio(s) or the entire company).** The user oversees a full studio, several studios, or ALL VNGGames titles (FP&A, GMT, executives). This can be dozens of games. The Portfolio must roll up by **studio** (studio splits / bars by studio), offer a **scope selector** (All VNGGames ▸ pick a studio ▸ drill to one game), and show a leaderboard that stays readable at scale (top-N + "view all", grouping, or pagination).
Sample data (Mode 2 — All VNGGames, 12 games across studios):
- Nghich Thuy Han (Dreamers) 12.1B ▲12% · Lineage 2 Mobile (GS1) 9.4B ▲6% · JX1 Castle Siege (GS2) 7.8B ▼2% · Gunny Origin (GS1) 5.2B ▲18% · Kiem The Origin (GS2) 4.1B ▲4% · Dau La Mini (Fast) 3.2B ▲9% · Vo Lam Truyen Ky (GS1) 2.6B ▼3% · Au Di Nhe (VNGGames) 1.4B ▲7% · Roblox VN (Roblox Studio) 1.1B ▲5% · Dau Truong Chan Ly (GS1) 0.9B ▲9% · Tay Du VNG (GS1) 0.5B ▼3% · Play Together VNG (GS1) 0.2B ▲12%
- Studio rollup: Game Studio 1 ~18.8B (6 games) · Dreamers 12.1B (1) · Game Studio 2 11.9B (2) · Fast 3.2B (1) · VNGGames 1.4B (1) · Roblox Studio 1.1B (1). Total ~48.5B, PU ~514K, 12 games, 6 studios.

Real note: at true scale a FP&A user may have ~87 games across many studios — the Mode-2 design must not fall apart there (mention how it holds: top-N leaderboard + studio rollup + "view all", not 87 rows dumped).

## COMMON ELEMENTS the block already has (reuse the language)
- A header: title + a subtitle "Last 7 days · compared to previous period" + a **scope chip/selector** on the right (in Mode 2 it's a dropdown: All VNGGames · N / All <Studio> · N / a single game; in Mode 1 it just reads "My games · 3").
- A KPI strip: Total Gross Booking, Total PU, Blended ARPPU, Games (count).
- A bar chart: Mode 1 = Gross Booking **by game**; Mode 2 = Gross Booking **by studio**.
- A leaderboard table: # / Game / Studio / Gross Booking / Δ vs prev / % of portfolio / Trend. Clicking a row drills into that single game's Key metrics.

## WHAT TO EXPLORE (give the reviewer real choices)
Show, in ONE file, BOTH modes via a toggle at the top labeled "Mode 1: My games (few) ↔ Mode 2: Studios / All (FP&A)". Make each mode look deliberately right for its scale. Your DIRECTION is how you handle the difference (see per-direction prompt).

## IUAI DESIGN TOKENS (match the live app exactly)
- Primary orange #F05A22 (hover #F3743F, pressed #D8410F, tint #FDEAE3)
- Ink #1f1f1f · Muted #595959 / #8a8f98 · Border #d9d9d9 / #f0f0f0 / hairline #ececec
- App bg #f5f5f5 · Card #fff · Positive #52c41a · Negative #ff4d4f
- Radius 8–12px · subtle shadow only (0 1px 2px rgba(16,24,40,.05)) · flat, professional, NO AI-slop (no purple gradients, emoji icons, neon). Inline SVG line icons, hairline borders, tabular numbers.
- Fonts: Inter / IBM Plex Sans (system fallback fine).

## HARD CONSTRAINTS
- ALL UI copy in ENGLISH. Keep proper nouns (game titles, studio names) as-is.
- Desktop web, main-column width ~880px (the block sits in a content column, not full 1440). Render it on a light #f5f5f5 page with the block as a white card. Body never scrolls horizontally.
- ONE self-contained static HTML file, inline CSS + minimal inline JS (the mode toggle + scope dropdown + a bar/row hover must work). Numbers can be static/placeholder but must be consistent with the sample data.
- No external assets except optionally Google Fonts.
