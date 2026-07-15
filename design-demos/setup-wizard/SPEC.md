# Setup Wizard — "Set up your Analytics Hub" onboarding (VNGGames Analytics Zone / Analytics Hub)

Design a **first-run onboarding wizard** shown right after a user signs in for the first time. Reference feel: the Rows.com onboarding — a clean multi-step flow, left = the question + selectable chips + Next, right = a live preview mockup of the product that updates with the answer, progress dots at the bottom.

## WHY THIS EXISTS (core rationale — don't render as text, but let it drive the design)
The system CANNOT reliably auto-detect whether a user works on games, oversees all games, or is a non-game (Product/Function) team member — they all start with no data. So instead of guessing, we **ask them once** at setup, then compose their Home from the answers. Overridable later via "Customize". A "Skip, use a recommended setup" escape is always available.

## THE FLOW (3 steps)
**Step 1 — "How do you work with games?"** (single choice; this is the role/archetype question)
- "I work on specific game(s)" → maps to a **Studio** home (that game's KPIs + dashboards). Sub-hint: "e.g. Game Operator, PM, Data Analyst on a title/studio."
- "I oversee all games" → **Portfolio** home (all-games totals, leaderboard, studio splits). Sub-hint: "e.g. FP&A, GMT, executives."
- "I'm not on games" → **Non-game** home (pin the dashboards you follow; no game KPIs). Sub-hint: "e.g. Product teams (Apollo, Analytics, CS) or Function teams (HRA, SRM, Infrastructure)."

**Step 2 — "What do you want on your Home?"** (multi-select chips; the set shown DEPENDS on step 1's answer)
- Common blocks: Key metrics / Portfolio overview / Games leaderboard / Your interest (recent + pinned) / Your games / Data apps / GDS Workspace / AI summary / Data Wiki / Blog.
- If step1 = "not on games", replace game-specific blocks with: Pinned dashboards, Suggested dashboards, Your interest, Data apps, Data Wiki.
- Recommended ones are pre-selected (highlighted). User can toggle.

**Step 3 — "Pick what to start with"** (depends on step 1)
- Studio / All-games → a short list of games with a "Request access" or select action (real VNGGames titles: Nghich Thuy Han, Lineage 2 Mobile, JX1 Castle Siege, Gunny Origin, Kiem The Origin).
- Non-game → a short list of dashboards to pin with a "Pin" toggle (Apollo DAU & Retention, Apollo Feature Adoption, Crash & Performance, Support Tickets & CSAT, Cloud Cost Overview).
- Then a primary **"Go to my Home"** button.

## RIGHT-SIDE LIVE PREVIEW
Show a simplified mockup of the resulting Analytics Hub Home (sidebar + top bar + main blocks as labeled gray placeholders / mini cards) that visibly changes as the user answers: e.g. choosing "oversee all games" makes the preview show a portfolio/leaderboard; "not on games" shows a pinned-dashboards board. Keep it a tasteful placeholder preview, not a full render.

## SAMPLE USER
"Linh Dao" (avatar "L", teal #0891b2). Greeting on the preview top bar: "Good morning, Linh".

## IUAI DESIGN TOKENS (match the live app exactly)
- Primary orange #F05A22 (hover #F3743F, pressed #D8410F, light tint #FDEAE3). Selected chips = orange tint bg + orange border + ink text.
- Ink #1f1f1f · Muted #595959 / #8a8f98 · Border #d9d9d9 / #f0f0f0 / hairline #ececec
- App bg #f5f5f5 · Card #fff · Positive #52c41a · Negative #ff4d4f · teal accent #0891b2 (Linh)
- Radius 8–12px · subtle shadow only · flat, professional, NO AI-slop (no purple gradients, no emoji icons, no neon). Inline SVG line icons. Tabular numbers.
- Fonts: Inter / IBM Plex Sans (system fallback fine).

## HARD CONSTRAINTS
- ALL UI copy in ENGLISH. Keep proper nouns (Apollo, VNGGames, game titles) as-is.
- Desktop web, 1440px wide, body never scrolls horizontally.
- ONE self-contained static HTML file, inline CSS + minimal inline JS. The interactions MUST work: chips select/deselect, Next/Back move steps, step 2/3 content adapts to step 1's answer, progress dots update, and the right preview changes with the role choice. "Skip" and a final "Go to my Home" present (can just show an alert/console or swap to a 'done' state).
- No external assets except optionally Google Fonts.
