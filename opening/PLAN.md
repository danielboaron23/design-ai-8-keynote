# Opening, phase 1: two slides to review · Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax.

**Goal:** Build the new "but" slide and Shobby's loop-and-gate slide in the opening site, so Daniel can see them before the order changes.

**Architecture:** One static file `opening/index.html`, with its own engine. Elements with `class="in dN"` reveal on slide enter. `assets/motion.js` keys custom timelines by the section's `data-title` (`S['אבל']`). New slides use the existing tokens (`--ink`, `--lime`, Ploni, JetBrains Mono) and type classes (`kicker`, `h-m`, `h-l`, `hl`, `punch`).

**Tech Stack:** HTML/CSS, GSAP (vendored), served by `../serve.py` on :4180.

**Spec:** `opening/DESIGN.md` (approved 29.11.2026)

## Global Constraints
- Every number has a source line, in the source's own wording (fact-check of 29.11).
- Shobby appears only with parts that really exist in `~/Downloads/shobby-deck.html`. Felix Lee gets credit as the inspiration, and none of his numbers are used.
- Phase 1 does not reorder, delete or deploy anything. The original is kept as `index.original.html`.

## Review Focus
- Projector at 1920×1080 and laptop at 1512×761: no overlap or clipping after the reveal ends (check at 4 s).
- Clicker (PageDown/PageUp) moves on, and the new slide gets the same reveal as its neighbours.
- countUp on "91%" and "20%" ends on the source value, not on 0 or NaN.
- Hebrew/RTL: the loop reads right to left, and Latin words (Shobby, PNG, HTML) do not flip punctuation.

---

### Task 1: New "but" slide (replaces the content of slide 9, `data-title="אבל"`)
**Files:** Modify `opening/index.html` (section `s-but`, CSS `.s-but .notes` columns 3 → 2).
- [x] Two notes: `91%`, "עובדים עם AI כל שבוע (54% ב-2025)"; `20%`, "חיסכון בזמן בניסוי מבוקר, 50 מעצבים ו-50 מנהלי מוצר". Punch: "לא פי 10. הכלי לבד לא משנה תהליך."
- [x] Source line: AI in Design Report 2026 (Designer Fund · Foundation Capital, 906 מעצבים) · arXiv 2609.26725, ניסוי מבוקר עם Figma Make.
- [x] Check in the browser: 2 `.note` elements, the counters end on "91%" and "20%", no overflow at 4 s.

### Task 2: Shobby loop-and-gate slide (new `s-loop`, `data-title="הלולאה של Shobby"`, inserted after slide 13)
**Files:** Modify `opening/index.html` (new section and new `.s-loop` CSS block).
- [x] Loop from the Shobby deck, right to left: בריף → רפרנסים → כיוונים ב-HTML → **יוסי בוחר** (lime, labelled GATE) → פרומפט ל-Spring → חוק חדש, with a return arrow to בריף.
- [x] Headline: "הוא עושה את העבודה. יוסי מחליט." Real fact line: "שלושה כיוונים זה לצד זה. יוסי בוחר במבט אחד."
- [x] Felix strip, labelled "השראה · Felix Lee": the one-way door, meaning nothing moves on without a yes, and silence when nothing has changed.
- [x] Check in the browser: 21 slides, the reveal plays, the gate card is lime, no overlap at 1920 and 1512.
