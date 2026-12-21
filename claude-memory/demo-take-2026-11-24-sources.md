---
name: demo-take-2026-11-24-sources
description: "Where the raw recordings of the 24 Nov 2026 demo take are, their measured start times, and the ffmpeg binary that already exists on the Mac"
metadata:
  node_type: memory
  type: reference
  originSessionId: 52c2cbf2-a868-4bfd-a3dc-90f49aa5d65c
  modified: 2026-11-24T14:22:59.974Z
---

Raw recordings of the real run for the [[design-ai-8-keynote-three-gates]] demo clips (read-only, never modify):
- Dell (Screen Studio): `/Users/danielboaron/Downloads/demo app /mac_record.mp4` (the folder name ends with a space). 3840x2160, 60 fps, H.264, no audio, 1:35:24.
- Phone: `/Users/danielboaron/Downloads/demo app /mobile_record.MP4`. 1206x2622, HEVC, variable frame rate, 1:38:12.
- Measured on 2026-11-24 from the minute change of each device's clock: Dell t=0 is 13:46:44.5, phone t=0 is 13:46:45.0 (±0.5 s each). No visible drift at 15:20. The menu-bar clock shows minutes only.
- Edit brief (written by Grok Bot): `~/demo-rec/EDIT-BRIEF.md`. Take log: `~/demo-rec/TAKE-LOG.md`. Work folder for the edit: `~/demo-rec/edit/`.
- ffmpeg 7.1 is already on the machine, no install needed: `~/Library/Python/3.14/lib/python/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1` (no ffprobe; `ffmpeg -i` gives the stream details).
- The phone recording is mostly Daniel's private DM with the director bot "Presantion maker", which dictates his lines. Only the moments where the phone shows the room "Design AI 8.0 · Demo" are usable.
