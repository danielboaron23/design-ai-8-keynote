# DAS-6 · Dashboard: make the Download button export the report

**Linear:** `LINEAR_LINK_DAS_6`
**Branch:** `feat/download-report` · **Figma direction:** [G1 frame: Download](FIGMA_LINK_DOWNLOAD) *(placeholder, Daniel adds the link after G1)*

## Why
The Dashboard has a primary "Download" button (`src/features/dashboard/index.tsx`, ~line 40) that does nothing. A primary button that does nothing breaks trust in everything else on the screen.

## Acceptance criteria
- Clicking Download saves a CSV file of the dashboard report, named like `dashboard-report-2026-11.csv`.
- The file contains exactly what the screen shows: the 4 KPI cards, monthly revenue and recent sales, all from `src/features/dashboard/data/report.ts`.
- The user gets clear feedback that the file was created (for example a `sonner` toast), announced to screen readers.
- The button has a clear label and an icon; it works with keyboard (Enter/Space) and shows focus.
- No new dependency for CSV; generate it in the browser.
- Follows the chosen G1 direction; theme tokens only; light/dark and RTL.

## Edge cases
- Values with commas or quotes (for example `$45,231.89`) are escaped correctly in the CSV.
- Double-click does not create two downloads at once.
- If the export fails, show an error message instead of failing silently.

## Out of scope
PDF export, choosing a date range, server-side reports.
