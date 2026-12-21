ROLE
You are a senior front-end engineer on this repo, and the only one who touches code. The PM bot opened this session for Daniel, the product designer. Daniel decides; you build. Work only inside this folder and only on branch `feat/empty-states`.

TASK
Implement Linear ticket DAS-7: "Tables: real empty states instead of 'No results.'".
1. Confirm you are on branch `feat/empty-states` (`git branch --show-current`). If not, stop and say so.
2. Read CLAUDE.md and the ticket below. If something is unclear, ask before you write code.
3. Show a plan: max 8 bullets, files you will touch, components you will reuse. Then stop and wait for Daniel's "go".
4. Build it. Stay inside the ticket's scope. Use the UX copy from the ticket or the G1 frame; don't invent new wording.
5. Run `pnpm lint`, `pnpm format:check` and `pnpm build`. Fix until all pass.
6. Check your own work with two subagents, in parallel:
   a. **Code check subagent.** Reviews `git diff main` against CLAUDE.md: shadcn/ui components from `@/components/ui`, theme tokens (no raw hex or arbitrary colors), TanStack Router/Table patterns, type imports, accessibility rules, nothing outside the ticket. Returns a list of findings with file and line.
   b. **Screen check subagent.** Starts the dev server (`pnpm dev --port 5175`) and checks the page the way a user would:
      - `/tasks?filter=zzzz` and `/users?username=zzzz`: the empty state, with the search term in the message.
      - Facet filters only (no search text): no empty quotes.
      - "Clear filters" resets the URL and goes back to page 1.
      - Narrow (mobile) width, RTL and dark mode; keyboard-only and the status announcement.
      Run this check in a VISIBLE Chrome window, never headless: use the Claude in Chrome browser tools, so Daniel sees every page open on screen. Do not run Playwright, headless Chromium or any other headless browser, and do not install anything. Open your own new tab or window for the check; don't close or reuse Daniel's other Chrome windows. Take the light, dark and RTL screenshots from that Chrome window and save them outside `src/` (not committed). Be honest about what it can see: if the Chrome browser tools are not available, say so, confirm the dev server and `pnpm build` run clean, then review each state listed above in the rendered component code. It reports each state as "checked in browser", "checked in code only" or "not checked".
7. Fix what the checks found, then run step 5 again.
8. Commit (Conventional Commits), push the branch and open ONE pull request to `main` titled "feat: empty states for tasks and users tables (DAS-7)". Do not merge.

CONTEXT
- Ticket: DAS-7, `LINEAR_LINK_DAS_7` (full text below).
- G1 direction Daniel approved in Figma: FIGMA_LINK_EMPTY_STATES (follow its hierarchy and layout; use repo components and theme tokens, not pixel values from the frame).
- Mock data is already in the repo. Use it, don't invent data. See CLAUDE.md, "Demo data".
- Two other Claude Code sessions build other tickets in parallel on other branches. Don't touch files outside this ticket, so the three PRs don't conflict.

--- TICKET ---
# DAS-7 · Tables: real empty states instead of "No results."

**Linear:** `LINEAR_LINK_DAS_7`
**Branch:** `feat/empty-states` · **Figma direction:** [G1 frame: Empty states](FIGMA_LINK_EMPTY_STATES) *(placeholder, Daniel adds the link after G1)*

## Why
When a filter matches nothing, Tasks and Users show a bare "No results." in the table (`src/features/tasks/components/tasks-table.tsx` ~186, `src/features/users/components/users-table.tsx` ~183). It looks broken, not empty, and gives the user no next step.

## Acceptance criteria
- One shared empty-state component (icon, short title, one line of help, action), used by both tables.
- Tasks with no match (`/tasks?filter=zzzz`): says nothing matched the search/filters and offers "Clear filters", which resets search and facet filters in the URL.
- Users with no match (`/users?username=zzzz`): same pattern, wording fits users.
- The message names what was searched when there is a search term (for example: No tasks match "zzzz").
- Announced to screen readers (`role='status'` or `aria-live='polite'`); the action is a real `button`, keyboard reachable.
- Follows the chosen G1 direction; `@/components/ui` and theme tokens only; light/dark and RTL.

## Edge cases
- Only facet filters active (no search text): the message doesn't show empty quotes.
- After "Clear filters", pagination returns to page 1.
- Narrow (mobile) width: the empty state fits inside the table area.

## Out of scope
Empty states for pages with zero data overall (new account), the command menu's "No results found.".
--- END TICKET ---

FORMAT
- Before coding: the plan only, then wait.
- When done: the PR URL, then the PR body you used, with these sections:
  ## What & why  (2-3 lines + DAS-7)
  ## Screenshots  (before / after, light + dark, if the screen check could take them; otherwise say so)
  ## Test plan  (numbered manual steps Daniel can follow in the preview, incl. keyboard-only and the edge cases from the ticket, plus the commands you ran and their result)
  ## Self-check  (two short lists: what the code check found and what you fixed; what the screen check found, how each state was checked, and what you fixed)
  ## Out of scope
- Keep messages short.
