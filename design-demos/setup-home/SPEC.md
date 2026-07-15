# "Set up / Customize your Home" — shared spec for 3 UX options

You are designing a mockup of the **"Set up your Home" experience** for VNGGames' internal
analytics platform ("Analytics Zone" / Analytics Hub). Users log in (role known from O365) and
land on a Home that is auto-tailored to their role — but they can **customize what they see**.

The KEY product idea (context, don't render as text unless it helps):
- **Role → smart default** (auto from O365). Many roles map to ~4 **archetypes**: Studio (own studio's games), Portfolio/All-games (FP&A, GMT), Product/Non-game (Apollo/Analytics/CS), Explorer (analysts).
- **User customizes on top**: show/hide blocks, reorder, add blocks from a library, set default game/metrics, pin dashboards. Overrides persist. "Reset to role default" always available.
- Home is composed of **modular widget blocks**.

Design a **desktop web** screen at **1440px** wide. Output ONE self-contained static HTML file
(inline CSS, minimal inline JS for the interactions that make the concept legible — toggles,
drag affordance visuals, tab switches). Vanilla HTML/CSS/JS, no build. No external assets except
Google Fonts. Use labeled gray placeholders for any thumbnail imagery.

## HARD CONSTRAINTS
- All UI copy in ENGLISH. Keep proper nouns / game titles as-is.
- No AI-slop: no purple gradients, no emoji-as-icons, no neon-on-dark-blue. Inline SVG line icons, honest borders.
- Body never scrolls horizontally.

## IUAI DESIGN TOKENS
- Primary orange #F05A22 (hover #F3743F, pressed #D8410F, light tint #FDEAE3)
- Ink #1f1f1f · Muted #595959 / #8a8f98 · Border #d9d9d9 / #f0f0f0
- App bg #f5f5f5 · Card #ffffff · Positive #52c41a · Negative #ff4d4f
- Radius 8–12px · Shadow sm: 0 1px 2px rgba(16,24,40,.05); md: 0 10px 28px rgba(16,24,40,.09)
- Fonts: Inter (primary), IBM Plex Sans, JetBrains Mono. Orange is the brand accent.

## THE WIDGET LIBRARY (blocks a user can show on their Home)
Use these real blocks (icon + name + one-line desc). Role-recommended ones can be highlighted.
- **Key metrics** — your game's KPIs (Gross Booking, AOV, PU, CVR%) + charts
- **Portfolio metrics** — all-games totals + Gross Booking by studio (FP&A/GMT)
- **Games leaderboard** — ranked table of games by revenue
- **Your interest** — recent views + pinned dashboards + favourite apps
- **Cross-game watchlist** — one metric compared across games (refund, level-up, retention)
- **Your games** — the games you can access (cards)
- **Data apps** — pinned playgrounds & tools (Cube, pLTV, Semantic Layer…)
- **Explore by data type** — Dashboards / Metrics / Datasets / Games / Wiki tiles
- **AI summary** — daily AI insight card
- **GDS Workspace** — official cross-studio dashboards + trends
- **Data Wiki** — guidelines & metric definitions
- **Blog** — product news & releases

## SAMPLE USER (for the mockup)
"An Nguyen · FP&A Analyst · FP&A" (avatar A) — archetype **Portfolio (All games)**. Role default already
turned ON: Portfolio metrics, Games leaderboard, Your interest, GDS Workspace, AI summary. OFF by default:
Your games (they don't own games), Blog. The screen lets An tweak this.

## COMMON CHROME
Keep it recognizable as the same product: a top bar with the app name "Analytics Zone", and the
setup UI. You do NOT need the full left sidebar unless your direction benefits from it. Focus effort
on the SET-UP experience itself.

## DELIVERABLE
One HTML file (path in your prompt). Should look like a real, premium "customize your home" screen at
1440px. The interaction that defines your direction should visibly work (toggles flip, tabs switch,
drag handles/hover states show, AI input accepts text + shows a result preview).
