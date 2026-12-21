## What & why
Prepares inputs for the Design AI 8.0 demo run (KAN-8, KAN-9, KAN-10). No feature is implemented here; the three features ship as their own PRs during the run.

- **Help Center mock content:** `src/features/help-center/data/articles.ts` – typed, 12 articles in 4 categories.
- **Dashboard report data:** `src/features/dashboard/data/report.ts` – KPIs, monthly revenue, recent sales. The Overview chart and Recent Sales now render from it (fixed values instead of `Math.random`), so a future export matches the screen.
- **CLAUDE.md:** stack, conventions (shadcn/ui, theme tokens, TanStack Router/Table patterns, a11y), commands, demo data, and the one-feature-one-PR rule with a test plan.

Empty results need no toggle: table filters are URL-synced, so `/tasks?filter=zzzz` and `/users?username=zzzz` reach the empty state.

## Screenshots
No intended visual change, except: the Overview bars are now fixed values instead of random on each load, and the second Recent Sales avatar loses its stray border.

## Test plan
1. `pnpm install --frozen-lockfile --ignore-scripts && pnpm lint && pnpm format:check && pnpm build` – all pass (lint: 0 errors, 4 existing warnings in `packages/design-system`).
2. `pnpm dev`, open `/` – Overview chart and Recent Sales render the same 5 people and amounts as before; reload, bars stay the same.
3. Open `/tasks?filter=zzzz` and `/users?username=zzzz` – "No results." shows (this is the state KAN-10 replaces).
4. `/help-center` still shows "Coming Soon" (KAN-8 replaces it).

## Out of scope
The three features, the review Skill (ships inside the run PR), OG/title tags, Vercel.
