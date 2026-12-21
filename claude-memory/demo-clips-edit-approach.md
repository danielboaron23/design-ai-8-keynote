---
name: demo-clips-edit-approach
description: How Daniel wants the keynote demo clips edited (approved 24 Nov 2026 after he rejected tight-crop cuts)
metadata:
  type: feedback
---

For the "Three Gates" demo clips, Daniel rejected my first cuts on 24 Nov 2026 ("looks bad, no flow, no story, can't see the app or the terminal") and then approved this format, stage by stage:

- Every stage opens with an illustrated card from the deck's world (stage title, one line on what we are about to see, the route strip with the current station lit).
- The real screen comes as a whole window first, then one push-in to the important line. Private things are blurred, not cropped away.
- Hebrew callout chips (amber = the agents, lime = Daniel), and each stage ends with a chip that says what came out of it.
- Fast: about 25 to 30 seconds per stage. No clock on screen, only the speed tag.
- The whole run ends with a moral and a setup line for him (what he teaches companies, the next generation of builders); he asked to keep that for the end.

**Why:** what matters to him is that viewers know where they are in the process at every moment and what each stage is worth; pretty crops without context read as unprofessional to him.

**How to apply:** build any further clip (V1b for slide 9, the ending) in this format with `~/demo-rec/edit/overlays/engine.py` and the `stageN_*.py` scripts as the pattern. Before writing a callout, check the footage supports the claim: the storyboard said "the page falls to 500, he notices and fixes", but the recording shows a manual browser reload, so that beat was dropped. See [[demo-take-2026-11-24-sources]].

30 Nov 2026: Daniel asked to remove the iPhone approval from the G1 (Figma directions) clip: "I approve at the computer because I need to see the design". Re-rendered from the raw footage with `overlays/stage2_g1_nophone.py` (same shots, no phone layer). In the filmed take he did type from the phone, so captions name no device rather than say "from the computer". The other clips that say "מהטלפון" (G0, review, handoff, parallel) were left as they were; ask before changing them.

6 Dec 2026: after the dress rehearsal Daniel asked for a second cut of the meeting clip (V1): after the Linear board, open the ticket and show a full spec; drop the drawn phone beat at the end and stop on the Grok Bot room, where he says the work is run there in one conversation with all the agents. Built with `overlays/stage0_meeting_v2.py` (44.5 s). The ticket shot is NOT footage of the run: it is a screenshot of the real ticket DAS-5 in his Linear (workspace `dashboard-new`), taken 6 Dec through the Chrome extension (its `zoom` action takes regions in CSS pixels and saves them at 2x when `scale` is left at 1, so tiles stitch into a sharp still); later-written parts of the ticket are blurred and a private reminder is in the slide's notes. The raw footage has only 5 s of the DAS-6 ticket page with 23 Nov rehearsal logs (13:53:24). Chip and note wordings were mine from his words and awaited his approval; not deployed that day.

