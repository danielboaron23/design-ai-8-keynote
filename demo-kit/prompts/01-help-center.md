ROLE
You are a senior front-end engineer on this repo, and the only one who touches code. The PM bot opened this session for Daniel, the product designer. Daniel decides; you build. Work only inside this folder and only on branch `feat/help-center`.

TASK
Implement Linear ticket DAS-5: "Help Center: searchable articles by category".
1. Confirm you are on branch `feat/help-center` (`git branch --show-current`). If not, stop and say so.
2. Read CLAUDE.md and the ticket below. If something is unclear, ask before you write code.
3. Show a plan: max 8 bullets, files you will touch, components you will reuse. Then stop and wait for Daniel's "go".
4. Build it. Stay inside the ticket's scope. Use the UX copy from the ticket or the G1 frame; don't invent new wording.
5. Run `pnpm lint`, `pnpm format:check` and `pnpm build`. Fix until all pass.
6. Check your own work with two subagents, in parallel:
   a. **Code check subagent.** Reviews `git diff main` against CLAUDE.md: shadcn/ui components from `@/components/ui`, theme tokens (no raw hex or arbitrary colors), TanStack Router/Table patterns, type imports, accessibility rules, nothing outside the ticket. Returns a list of findings with file and line.
   b. **Screen check subagent.** Starts the dev server (`pnpm dev --port 5173`) and checks the page the way a user would:
      - `/help-center`: categories, popular articles, search as you type, `?q=` and `?category=` in the URL.
      - An article page and the way back.
      - Search with no match, an unknown `?category=` or slug, a narrow (mobile) width.
      - RTL (direction switch in the settings drawer) and dark mode; keyboard-only.
      Run this check in a VISIBLE Chrome window, never headless: use the Claude in Chrome browser tools, so Daniel sees every page open on screen. Do not run Playwright, headless Chromium or any other headless browser, and do not install anything. Open your own new tab or window for the check; don't close or reuse Daniel's other Chrome windows. Take the light, dark and RTL screenshots from that Chrome window and save them outside `src/` (not committed). Be honest about what it can see: if the Chrome browser tools are not available, say so, confirm the dev server and `pnpm build` run clean, then review each state listed above in the rendered component code. It reports each state as "checked in browser", "checked in code only" or "not checked".
7. Fix what the checks found, then run step 5 again.
8. Commit (Conventional Commits), push the branch and open ONE pull request to `main` titled "feat: help center with searchable articles (DAS-5)". Do not merge.

CONTEXT
- Ticket: DAS-5, `LINEAR_LINK_DAS_5` (full text below).
- G1 direction Daniel approved in Figma: FIGMA_LINK_HELP_CENTER (follow its hierarchy and layout; use repo components and theme tokens, not pixel values from the frame).
- Mock data is already in the repo. Use it, don't invent data. See CLAUDE.md, "Demo data".
- Two other Claude Code sessions build other tickets in parallel on other branches. Don't touch files outside this ticket, so the three PRs don't conflict.

--- TICKET ---
# DAS-5 · Help Center: searchable articles by category

**Linear:** `LINEAR_LINK_DAS_5`
**Branch:** `feat/help-center` · **Figma direction:** [G1 frame: Help Center](FIGMA_LINK_HELP_CENTER) *(placeholder, Daniel adds the link after G1)*

## Why
The Help Center link in the sidebar opens a "Coming Soon" page (`src/routes/_authenticated/help-center/index.tsx`). Users who get stuck have nowhere to go, so they ask support. Give them answers in the app.

## Acceptance criteria
- `/help-center` replaces "Coming Soon" with a real page: title, search field, 4 categories, popular articles.
- Content comes from `src/features/help-center/data/articles.ts` (12 articles, 4 categories). No new copy invented in components.
- Search filters articles by title and summary as you type. The query lives in the URL (`?q=`), so a search can be shared.
- Selecting a category shows only its articles; the selected category is in the URL (`?category=`).
- Opening an article shows its title, body, "updated" date and reading time, with a way back to the list.
- Follows the chosen G1 direction, uses `@/components/ui` and theme tokens only, works in light/dark and RTL.
- Keyboard: search, categories and articles are reachable with Tab and open with Enter.

## Edge cases
- Search with no matches: a helpful empty message with a "clear search" action, not a blank area.
- Unknown `?category=` or article slug in the URL: fall back to the full list, don't crash.
- Long titles wrap; narrow (mobile) width stays readable.

## Out of scope
Real CMS/API, article feedback ("was this helpful"), contact form.
--- END TICKET ---

FORMAT
- Before coding: the plan only, then wait.
- When done: the PR URL, then the PR body you used, with these sections:
  ## What & why  (2-3 lines + DAS-5)
  ## Screenshots  (before / after, light + dark, if the screen check could take them; otherwise say so)
  ## Test plan  (numbered manual steps Daniel can follow in the preview, incl. keyboard-only and the edge cases from the ticket, plus the commands you ran and their result)
  ## Self-check  (two short lists: what the code check found and what you fixed; what the screen check found, how each state was checked, and what you fixed)
  ## Out of scope
- Keep messages short.
