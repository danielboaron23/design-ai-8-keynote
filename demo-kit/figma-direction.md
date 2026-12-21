# G1 direction frames (text only: what each frame must show)

In the run, the **Product Designer** bot in the "Product Team" room makes these directions in Figma and writes the UX copy. Daniel picks one per feature (and may adjust it by hand). Every bot message about a feature starts with its tag, e.g. `[DAS-5 Help Center]`.

> The Product Designer bot does not exist yet. Until it does, Daniel makes the frames from this file.

One Figma page, `G1 · Directions`. Per feature: 3 directions side by side (A / B / C), 1440 wide, light mode, inside the real app shell (sidebar + header), using the repo's look (shadcn/ui, slate theme). Each frame gets a one-line tag above it, like slide 14 (`too busy` / `wrong thing first` / `the thing that matters, first`). Daniel picks one per feature and writes one line on why. That line becomes the "G1 decision" in the ticket comment and the link `FIGMA_LINK_*` in the prompt.

Use the real mock content (article titles, KPI values, `zzzz` search) so frame and preview can sit side by side on slide 17.

## 1. Help Center (DAS-5) · `FIGMA_LINK_HELP_CENTER`
- **A · Category grid first.** Title, search field, 4 large category cards, popular articles below. Tag: `browse first`.
- **B · Search first.** Big centered search ("How can we help?"), 4 popular articles under it, categories as small chips. Tag: `the question first`.
- **C · Docs layout.** Left list of categories and articles, article body on the right. Tag: `too dense for a first visit`.
- Also show, small, under the chosen direction: the article view (title, updated date, reading time, body, back link) and the "no matching articles" state with "Clear search".

## 2. Download report (DAS-6) · `FIGMA_LINK_DOWNLOAD`
- **A · One primary button** "Download report" with a download icon, toast "Report downloaded · dashboard-report-2026-11.csv". Tag: `one click, one file`.
- **B · Split button** Download + menu (CSV / PDF / date range). Tag: `options nobody asked for`.
- **C · Secondary button + inline note** "Exports what you see, as CSV". Tag: `quiet, but clear`.
- Show the toast state and the focus state of the button.

## 3. Empty states (DAS-7) · `FIGMA_LINK_EMPTY_STATES`
Show it on Tasks with search `zzzz`; Users uses the same pattern.
- **A · Plain text** in the table: `No tasks match "zzzz".` + text link "Clear filters". Tag: `still looks broken`.
- **B · Centered block** inside the table: icon, title `No tasks match "zzzz"`, one help line ("Try another word or clear the filters"), outline button "Clear filters". Tag: `says what happened and what to do`.
- **C · Illustration + 2 buttons** (Clear filters / Create task). Tag: `too much for a search`.
- Show the variant with facet filters only (no search text): `No tasks match these filters.`

## UX copy (Product Designer writes it, PM adds it to the ticket at G1)
Claude Code is told to use this copy and not invent wording, so it must be in the ticket or the chosen frame before the run.
- **Help Center:** page title and subtitle, search placeholder, category card labels (use `helpCategories` titles), "Popular articles", article meta ("Updated …", "… min read"), back link, no-match message + "Clear search". Article titles and bodies already exist in `articles.ts`; the designer only edits them if needed.
- **Download:** button label, success toast, error toast, screen-reader text.
- **Empty states:** title with and without a search term, one help line, button label, for Tasks and for Users.

## Notes
- Theme tokens only in the frames too (muted, muted-foreground, border, primary), so Claude Code doesn't invent hex values.
- If Daniel adjusts the chosen frame by hand, keep the before/after: it is good footage for V3 (BRIEF §13.1).
