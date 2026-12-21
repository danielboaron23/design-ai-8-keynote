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
