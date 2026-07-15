# Non-game Home — shared design brief (VNGGames Analytics Zone / Analytics Hub)

We are designing ONE screen: the **Home page for a "Non-game" user** of an internal analytics platform.

## Context — the 3 user branches (only branch 3 is being designed here)
- **Guest** — no game access yet → sees an onboarding empty-state that lets them *request* game access. (Already built.)
- **Game** — owns/covers games → sees game KPIs (Key metrics) or an all-games Portfolio. (Already built.)
- **Non-game** — this brief. Product teams (Apollo, Analytics, CS) & Function teams (HRA, SRM, Infrastructure). They do NOT own games and do NOT request game access. **Their core need: pin the dashboards they care about directly onto their Home, and see them there.** Home is essentially a personal dashboard board.

So for a Non-game user: NO game-KPI hero, NO "Your games" cards, NO "Request game access". Instead the hero of the page is **their pinned dashboards**, with an easy way to add/browse more.

## Sample user (use this exact person in the mockup)
**Linh Dao · Product Analyst · Apollo (Product team)** — avatar initial "L", teal accent. Non-game. She pins product & company dashboards.

## Show BOTH states (make the flow legible)
Include a small toggle (or two stacked sections labeled clearly) so the viewer can see:
1. **Empty state** — Linh hasn't pinned anything yet. Must invite her to pin: a friendly prompt + a **"Browse dashboards"** action + a short list of **suggested dashboards for her team** each with a **"Pin"** button.
2. **Populated state** — she has pinned several dashboards → shown as a board of dashboard cards, plus an **"+ Add dashboard"** affordance. Each card: dashboard title, source/owner, last-updated, and a small preview or trend cue.

## Sample dashboards (non-game flavored — NOT game revenue)
Pinned/suggested candidates: "Apollo DAU & Retention", "Apollo Feature Adoption", "Apollo Funnel", "Crash & Performance", "Data Platform Health", "Pipeline SLA", "Support Tickets & CSAT", "Cloud Cost Overview", "Company Headcount", "Recruitment Funnel". Pick a sensible subset. Use labeled gray placeholders for any chart thumbnail — do NOT draw fake precise charts unless trivial (a simple sparkline/bar is fine).

## Keep the product recognizable (same app chrome)
- Left sidebar exists (Analytics Home active, GDS Workspace, My Library, etc.) — you may render a simplified version.
- Top bar: app name "Analytics Zone", greeting "Good morning, Linh", a search box, "Customize" + "Ask AI" buttons, notification bell, avatar "L".
- Right rail is OPTIONAL per direction (GDS Workspace list / Quick actions / AI summary / Data Wiki). Use it if your direction benefits.
- Generic sections that suit everyone MAY appear lower: "Explore by data type", "Data Wiki", "Blog". Focus effort on the pinned-dashboards hero.

## IUAI design tokens (use exactly — this must match the live app)
- Primary orange #F05A22 (hover #F3743F, pressed #D8410F, light tint #FDEAE3)
- Ink #1f1f1f · Muted #595959 / #8a8f98 · Border #d9d9d9 / #f0f0f0 / hairline #ececec
- App bg #f5f5f5 · Card #ffffff · Positive #52c41a · Negative #ff4d4f · a teal accent #0891b2 for Linh
- Radius 8–12px · subtle shadow only (0 1px 2px rgba(16,24,40,.05)); flat, professional, NOT "AI-slop" (no purple gradients, no emoji icons, no neon). Inline SVG line icons, honest hairline borders, tabular numbers.
- Fonts: Inter / IBM Plex Sans (system fallback fine). 

## HARD CONSTRAINTS
- All UI copy in ENGLISH. Keep proper nouns (Apollo, VNGGames) as-is.
- Desktop web, 1440px wide. Body must never scroll horizontally.
- ONE self-contained static HTML file (inline CSS + minimal inline JS for the empty/populated toggle and Pin button hover/click). Vanilla, no build, no external assets except optionally Google Fonts.
- Output must look like a real, premium screen — the Pin buttons and state toggle should visibly work.
