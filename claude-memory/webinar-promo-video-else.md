---
name: webinar-promo-video-else
description: Social promo video for Daniel's workshop webinar with the partner "else" - what it is built from, where the files and scripts are, draft 1 sent 20 Dec 2026
metadata:
  type: project
---

Started 20 Dec 2026. Daniel asked for one joined video for the webinar about his workshop ("Claude Code & GrokBot · תהליכים אייג'נטים מקצה לקצה · מי מנהל את הסוכנים שלך?"), done together with the partner company whose white logo he sent (asterisk + the word "else"; file `~/Downloads/Main_Solid_White.svg`).

His structure, in his words: starts with the slide "לאן תהליך העיצוב יכול להגיע" (the cockpit, first slide of the talk in [[design-ai-8-keynote-three-gates]]), the partner's logo next to the Design AI logo on that slide, and when the zoom-in happens the screen he uploaded (`~/Downloads/1.mp4`, 1200x752, 6 s, 24 fps, very quiet sound) comes up.

He said the video is for **promotion on social networks** (not an opener played inside the webinar).

Files, all in `webinar-video/` in the project folder:
- `capture.mjs` films slide 1 frame by frame from a local server (I used my own `python3 serve.py 4193`), adds the two-logo lockup only inside the browser session. `index.html` is not changed.
- `build.sh <frames> <clip> <out>` joins frames + clip (ffmpeg from [[demo-take-2026-11-24-sources]]). Do not use `apad` with `-shortest` there: it hung; the script sets a fixed length.
- `else-logo-white.svg` is the partner logo with the empty margins cut.
- `webinar-promo-draft-1.mp4`: 1920x1080, 10.3 s (3 s on the slide, 1.6 s flight, 6 s clip, 0.375 s cross-fade).

20 Dec, after draft 1 he said it is good and asked for one change: the text on the cockpit screen, for this video only, in **Almoni Tzar DemiBold** (installed in `~/Library/Fonts`, family "Almoni Tzar ML v5 AAA"; loaded in `capture.mjs` with `local()`, headline 128px, small line 48px). `webinar-promo-draft-2.mp4` has it. The deck keeps Ploni.

Later on 20 Dec he asked for a 9:16 version and a ready registration post. He gave the date: **the webinar is on 27.1.2027 (Wednesday) at 19:30**.
- `webinar-promo-vertical-draft-1.mp4` (1080x1920): `PORTRAIT=1 node capture.mjs` films the middle column of the slide without text; `text-portrait.html` (headline in two lines) and `lockup-portrait.html` are shot with `textshot.mjs`; `build-vertical.sh` joins. The workshop clip shown whole was a thin strip, so its middle (x 220-980) is enlarged on the flat colour #060609 with the two logos above; the side windows are cut.
- Post draft: `webinar-video/פוסט-הרשמה-טיוטה-1.md`, written short in his voice (see [[linkedin-conference-summary-posts]]). The three "what we will see" lines are my guess from the talk.

Open on 20 Dec: he has not reacted to the vertical draft or the post; missing from him: registration link, whom to tag at else, whether the webinar is free, what the webinar really covers; no date inside the video; a larger or vertical source of the workshop clip would be better.
