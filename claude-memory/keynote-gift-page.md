---
name: keynote-gift-page
description: The QR gift page for the Design AI 8.0 keynote: what Daniel wants on it (told 24 Nov 2026)
metadata:
  type: project
---

Daniel always gives the audience a gift: a page on Vercel, reached by the QR on slide 37 of the "Three Gates" deck. On 24 Nov 2026 he said it would be built by 25 Nov 2026 at the latest, "in our style", and that it should hold:

- a link to his LinkedIn
- a link to his workshop for organizations
- a link to Design AI
- how he built this deck
- how he recommends doing the process shown in the talk
- gifts people can use the day after

**Why:** slide 37 promises "the Gate Card, the repo and everything from the talk", and `assets/qr-resources.png` is still missing until the page has a URL.

**How to apply:** when the page is built, generate the QR from its final URL into `assets/qr-resources.png` and check that slide 37's promise matches what the page really holds. Deploying to Vercel only on his explicit request. See [[design-ai-8-keynote-three-gates]] and [[demo-clips-edit-approach]].

**Status 25 Nov 2026:** a first version is built at `gift/index.html` inside the deck folder (self-contained, previews at `http://localhost:4180/gift/`). Still missing: the workshop and LinkedIn URLs (the `LINKS` object at the end of the file), Daniel's review of the copy, the Vercel deploy and the QR.

**Deployed 25 Nov 2026 (Daniel asked: "upload everything to Vercel"):** gift page at https://three-gates-gift.vercel.app (Vercel project `three-gates-gift`, deploy with `vercel deploy --prod --yes` from `gift/`); the QR in `assets/qr-resources.png` points there and slide 38 shows it. The deck's share copy is https://three-gates-flight.vercel.app (project `three-gates-flight`, built into `_share-vercel/` with speaker notes stripped, then deployed from that folder). Both are snapshots: redeploy after any change, and only when Daniel asks. Links are set in the page's link map: workshop https://designai.co.il/workshop-for-product-n-design/, LinkedIn https://www.linkedin.com/in/danielboaronux (Daniel confirmed it on 29 Nov 2026).

**Redesign draft 15 Dec 2026 (the day before the conference):** Daniel asked for a much better gift site with scroll parallax, less visible text, one gifts area that also holds the UI resources site (https://designai-ui-resources.vercel.app, stays as it is, only linked), the agent guide inside the main site, and his links plus info about him. The draft is `gift/index.v2.html` (same asset paths as `index.html`, so going live is a swap of the two files); the live `gift/index.html` is untouched and nothing was deployed. What the draft has: full-screen hero, a pinned three-gates scene (G0/G1/G2 illustrations from `scenes/`, exported to `gift/img/g0|g1|g2|map|dawn.jpg`), eight gift tiles whose full content opens in a bottom sheet, the agent guide as a light "lab" panel with one step per tab, checklist with a ring, route of nine stations (research added as 02, from deck slide 15), about block (text and numbers from deck slide 2) with the three links, phone dock. It was generated once from the old page by a script (not kept), so edit `index.v2.html` directly. Backups of the pre-change files: `_backup-2026-12-15/`. Open for him: the 10,000+ and 50+ numbers (deck notes say they are last year's), whether the workshop link is the right one next to the Design to Code logo, and his go to swap and deploy. See [[keynote-first-agent-guide]].

**Live 15 Dec 2026 (Daniel: "כן, להעלות"):** the redesign replaced `gift/index.html` (there is no `index.v2.html` any more) and was deployed to https://three-gates-gift.vercel.app; the agent guide was deployed to https://first-design-agent.vercel.app the same evening. Live pages were compared byte for byte with the local files. To go back: copy `_backup-2026-12-15/gift-index.html` over `gift/index.html` (and `agent-index.html` over `agent/index.html`, then rerun the sync script) and redeploy. Not yet checked on a real phone; the three open points above (numbers, workshop link, research station) went live as drafted.
