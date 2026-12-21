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
