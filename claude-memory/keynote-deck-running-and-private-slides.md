---
name: keynote-deck-running-and-private-slides
description: "How to serve the Three Gates deck locally without it freezing, and which slide must stay out of the public Vercel copy"
metadata:
  node_type: memory
  type: project
  originSessionId: 52c2cbf2-a868-4bfd-a3dc-90f49aa5d65c
  modified: 2026-11-25T15:34:33.605Z
---

Two standing facts about the "Three Gates" deck in `/Users/danielboaron/ppt לכנס שלי/`, both from 25 Nov 2026:

1. **Serve it with `serve.py` (or double-click `start-deck.command`), never `python3 -m http.server`.** The stdlib server cannot answer byte ranges, so the browser holds one connection per started video; after about six demo clips all six connections are stuck and nothing loads, not even a reload. `.claude/launch.json` already points at `serve.py`. Daniel presents with a clicker; the deck's key handler was hardened for it (F5 goes full screen instead of reloading, Tab is swallowed, held keys count once).

2. **The research slide (`data-title="V1c · The research (illustration)"`) is an illustration, not part of the filmed run, and is marked `data-noshare`.** `~/demo-rec/edit/00-admin/build_share2.py` leaves `data-noshare` slides out of `_share-vercel/`. Daniel approved the clip on 25 Nov 2026; he has not yet checked Mobbin's terms for showing the screens publicly.

**Why:** (1) the deck froze in front of Daniel mid-walk and a headless check had missed it; (2) the research step was never filmed on 24 Nov, so the clip was built from real Mobbin screens fetched afterwards, and Daniel's rule is that nothing is passed off as part of the run.

**How to apply:** verify deck changes in the real browser pane, not only headless. Do not remove `data-noshare` or deploy that slide unless Daniel says he checked Mobbin's terms. Keep the "המחשה" label on that clip and slide. See [[demo-clips-edit-approach]] and [[design-ai-8-keynote-three-gates]].

14 Dec 2026: the local server on port 4180 is the Claude app's preview server (launch.json 'deck'), and the app can stop and restart it on its own (it did at 16:24 for 46 seconds while he was walking the show; the thank-you slide came up with no background because its clip was requested in that gap). **Why:** nothing was wrong with the deck or the file. **How to apply:** when a slide shows without its clip or picture, check `preview_list` / `preview_logs` for a server stop before looking for a bug; for the show itself recommend running `python3 serve.py <other port>` from Terminal so it does not depend on the app. The deck now preloads the next slide's scene from any slide and retries a failed scene every 2 s.

How he presents (he had to remind me on 14 Dec 2026, do not forget again): he double-clicks `start-deck.command` in the project folder; the Claude app will be CLOSED at the conference and there is no internet dependence. His requirement in his words: the deck must run with no errors, no bugs, no Claude app, no internet. Since 14 Dec the launcher always starts its own serve.py on port 4181 (next free up to 4189), never reuses 4180, and stops its server when its window closes; `DECK_NO_OPEN=1` starts it without opening Chrome (for tests). Show address is therefore `http://localhost:4181/stage.html` (printed in the Terminal window as `Show:`). My own test scripts default to 4180 (the app's preview server); pass the base URL to test the launcher's server. Offline check script: scratchpad `offline/requests.mjs` (Chrome with `--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE localhost`); result on 14 Dec: zero outside requests over the whole show.
