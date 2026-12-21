"""MERGED 29.11.2026 (night): Daniel approved, and the result of this script is now index.html itself (41 slides, clock recomputed).
From here on the stage slides are edited directly in index.html. This script is kept as the record of how they were built; it reads
the deck as it was before the merge (_backup-2026-11-29/index.before-stage-cards-merge.html) and writes archive/index-stages-experiment.html.

EXPERIMENT (29.11.2026, round 3): build index-stages.html from index.html. index.html is not changed.

Daniel's ask: the slides that introduce the gates should show what the audience is about to see, with less airplane and little
text, and read as THE moment of decision. Round 1 (eight cards) and round 2 (five cards, "who -> frame -> decision" with three
arrows) were both too busy and too static for him: "crowded, no movement, the three arrows are not a concept that works".

Round 3: the gate is a thing that moves.
  A track runs across the slide. On the right, the agent that brings the work. The work itself (a real frame from the run)
  rides the track to the left and STOPS at a lime barrier, the gate. Under the barrier sits Daniel, at a computer: "I decide".
  On the click: "yes", the barrier lifts, the work rides on to whoever is next, who lights up.
  One thing happens at a time. Words on the slide: the question, three name tags, one "yes" line, one small "no" line.

Only the three gate slides are replaced in the copy; their speaker notes are kept. The meeting and review cards of round 2 are
out (same rejected layout). Art in scenes/drafts/stage-cards/ : cast-*.jpg from Higgsfield (GPT Image 2.6, 2 credits each),
f*.jpg stills taken from the real clips.

  python3 -I build-stage-cards.py      then open  http://localhost:4180/index-stages.html
"""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(ROOT, "_backup-2026-11-29", "index.before-stage-cards-merge.html"), encoding="utf-8").read()
A = "scenes/drafts/stage-cards/"
L = lambda x: '<span dir="ltr">%s</span>' % x

def gate(src, n, code, q, frm, to, token_logo, token_cap, frame, yes, no):
    """frm / to: (art file, name, role word). The speaker notes and the section attributes come from the slide it replaces."""
    tag = re.match(r'<section class="slide[^"]*"([^>]*)>', src).group(1)
    notes = re.search(r'<aside class="notes">[\s\S]*?</aside>', src).group(0)
    st = lambda cls, x: '<div class="gt-st %s"><img src="%s%s" alt=""><b><span dir="ltr">%s</span><i>%s</i></b></div>' % (cls, A, x[0], x[1], x[2])
    logo = '<img%s src="%s" alt="">' % token_logo if token_logo else ''
    return '''<section class="slide gt"%s>
    <div class="gt-head"><div class="gt-n">שער החלטה %d מתוך 3</div><div class="gt-q"><b class="gtag">%s</b><span>%s</span></div></div>
    <div class="gt-track r"></div><div class="gt-track l"></div>
    %s
    %s
    <div class="gt-token"><span class="gt-cap">%s<span>%s</span></span><img class="f" src="%s%s" alt=""><em class="gt-stamp step" data-step="1">כן</em></div>
    <div class="gt-bar"><b>%s</b></div>
    <div class="gt-me"><img src="%scast-me-decide.jpg" alt=""></div>
    <div class="gt-say"><b class="gt-i">אני מחליט</b><p class="gt-y step" data-step="1"><em>כן</em><span>%s</span></p></div>
    <p class="gt-no"><em>לא</em><span>%s</span><i>→</i></p>
    %s
  </section>''' % (tag, n, code, q, st("from", frm), st("to", to), logo, token_cap, A, frame, code, A, yes, no, notes)

PM, DES, CC, DEV = ("cast-pm-board.jpg", "PM", "מביא"), ("cast-designer.jpg", "Designer", "מביא"), ("cast-claude-code.jpg", "Claude Code", "מביא"), None
GATES = {
 "G0 · Is this worth building?": dict(n=1, code="G0", q="שווה לבנות את זה?", frm=PM, to=("cast-designer.jpg", "Designer", "מעצב"),
      token_logo=(' class="dk"', "assets/logo-grok-bot.svg"), token_cap="ההיקף: מה בפנים ומה בחוץ", frame="f3-g0.jpg",
      yes="עוברים לעיצוב", no="ההיקף חוזר ל־%s" % L("PM")),
 "G1 · Three directions. I pick one.": dict(n=2, code="G1", q="זה הכיוון?", frm=DES, to=("cast-claude-code.jpg", "Claude Code", "בונה"),
      token_logo=("", "assets/prev-conf/figma-logo-nobg.png"), token_cap="שלושה כיוונים ב־%s" % L("Figma"), frame="f4-g1.jpg",
      yes="%s בונה" % L("Claude Code"), no="חוזר למעצב"),
 "G2 · Ready for dev?": dict(n=3, code="G2", q="מוכן לפיתוח?", frm=CC, to=("cast-dev.jpg", "Developer", "מקבל הודעה"),
      token_logo=None, token_cap="המסך המוכן", frame="f7b-after.jpg",
      yes="%s בודק ומנקה את ה־%s" % (L("/ship"), L("PR")), no="חוזר לתיקון"),
}
n_done = 0
for t, g in GATES.items():
    m = re.search(r'<section class="slide[^"]*"[^>]*data-title="%s"[\s\S]*?</section>' % re.escape(t), s)
    assert m, t
    html = gate(m.group(0), **g)
    if g["code"] == "G2":     # Daniel: after his yes /ship checks the PR and hands it back clean; only then the automatic message to the developer
        html = html.replace('<section class="slide gt"', '<section class="slide gt viaship"', 1)
        html = html.replace('<div class="gt-token">', '<div class="ck-post ship-post"><b dir="ltr">/ship</b></div>\n    <div class="gt-token">', 1)
        html = html.replace('<em class="gt-stamp step" data-step="1">כן</em></div>', '<img class="f after" src="%sf8-g2.jpg" alt=""><em class="gt-stamp step" data-step="1">כן</em><em class="gt-stamp clean">נקי</em></div>' % A, 1)
        html = html.replace('</p></div>\n    <p class="gt-no">', '</p><p class="gt-y then">ואז הודעה אוטומטית למפתח</p></div>\n    <p class="gt-no">', 1)
        # what he judges at the gate is the screen itself; the PR only shows up at /ship, clean
        cap0 = '<span class="gt-cap"><span>המסך המוכן</span></span>'
        assert html.count(cap0) == 1
        html = html.replace(cap0, '<span class="gt-cap"><span class="c0">המסך המוכן</span><span class="c1"><img src="assets/prev-conf/github-logo-black.svg" alt="">ה־<span dir="ltr">PR</span>, נקי</span></span>')
        html = html.replace('</aside>', '<p>מה שמגיע אליי בשער הוא המסך עצמו, חי ומוכן. אני מעצב: אני שופט את המסך, לא את הקוד.</p><p><b>קליק, כן:</b> וזה עוד לא עובר למפתח. /ship בודק את ה-PR ומחזיר אותו נקי, ורק אז יוצאת ההודעה האוטומטית למפתח.</p></aside>', 1)
        assert "viaship" in html and "ship-post" in html and "gt-stamp clean" in html and "gt-y then" in html
    s = s[:m.start()] + html + s[m.end():]; n_done += 1


def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:50]); s = s.replace(old, new)
swap("<p>ולפני שאני עונה על השער: מי דואג שהבדיקות יעברו ושההערות יטופלו? בריצה שראיתם זה קרה בלי הפקודה הזאת.",
     "<p>אמרתי כן. ומכאן, לפני שזה מגיע למפתח: מי מלווה את ה-PR עד שהוא באמת מוכן? בריצה שראיתם זה קרה בלי הפקודה הזאת.")
swap("<p>ועכשיו, כשהכל ירוק, אני יכול לענות על השער. <b>קליק:</b> הסרטון של ההעברה.</p>",
     "<p>ורק עכשיו, כשהכל ירוק, המפתח מקבל הודעה. <b>קליק:</b> הסרטון של ההעברה, כמו שהיא נראתה בריצה.</p>")

# ---------- the build: Grok Bot starts Claude Code on Daniel's own Mac (his ask: this is what really happens, show it instead of the airplane) ----------
# From the take (TAKE-LOG 15:00): the bot pastes the DAS-5 prompt into the terminal on the Mac; nobody touches the keyboard.
import json
m = re.search(r'<section class="slide[^"]*"[^>]*data-title="V3b · The build"[\s\S]*?</section>', s)
assert m
v3b = m.group(0)
at = re.search(r'data-at="([^"]*)"', v3b).group(1)
a = 'data-video="assets/video/v3b-build.mp4"'
assert v3b.count(a) == 1
beats = json.loads(re.search(r"data-beats='([^']*)'", v3b).group(1))[1:]          # the clip now starts after its own opener card
v3b2 = v3b.replace(a, a + ' data-start="3"')
v3b2 = re.sub(r"data-beats='[^']*'", "data-beats='%s'" % json.dumps(beats, ensure_ascii=False), v3b2)
v3b2 = re.sub(r'(<i class="vn">)1/\d+(</i><span class="vt">)[^<]*', lambda q: '%s1/%d%s%s' % (q.group(1), len(beats), q.group(2), beats[0][1]), v3b2, count=1)
tl = lambda d, cls, mark, text: '<div class="bm-l %s sv-in" style="--d:%ss"><i>%s</i><span>%s</span></div>' % (cls, d, mark, text)
BUILD = '''<section class="slide bm" data-title="Stage · Grok Bot starts Claude Code on my Mac" data-one data-at="%s" data-act="התהליך" data-pos="4">
    <div class="gt-head"><div class="gt-n">אחרי G1</div><div class="gt-q"><span>הבנייה</span></div>
      <p class="bm-sub">ה־<span dir="ltr">PM</span> פותח את <span dir="ltr">Claude Code</span> אצלי ב־<span dir="ltr">Mac</span>. אני לא נוגע במקלדת.</p></div>
    <div class="gt-st from bm-from"><img src="%scast-pm-board.jpg" alt=""><b><span dir="ltr">PM</span><i dir="ltr">Grok Bot</i></b></div>
    <div class="gt-track r bm-track"></div>
    <div class="bm-token"><img class="dk" src="assets/logo-grok-bot.svg" alt=""><span>הטיקט, והכיוון שבחרתי</span></div>
    <div class="bm-mac">
      <div class="bm-bar"><u></u><span dir="ltr">iTerm · claude</span><b>ה־<span dir="ltr">Mac</span> שלי</b></div>
      <div class="bm-scr" dir="ltr">
        <div class="bm-l cmd sv-in" style="--d:2.1s"><i>$</i><span class="bm-type">claude</span></div>
        %s
      </div>
    </div>
    <aside class="notes"><p>אחרי שבחרתי כיוון, ה-PM שלי ב-Grok Bot פותח את Claude Code אצלי ב-Mac ומדביק לו את המשימה: הטיקט, והכיוון שבחרתי. <b>לא אני פתחתי אותו, ואני לא נוגע במקלדת.</b></p><p>Claude Code קורא, מציג תוכנית ומחכה ל-go שלי.</p><p><b>קליק:</b> הסרטון. זה מה שקרה על המסך.</p><p class="todo-n">מהריצה (15:00): הבוט הדביק את ה-prompt של DAS-5 בטרמינל ב-Mac. השורות בטרמינל שבשקף הן קיצור של מה שרואים בסרטון.</p></aside>
  </section>''' % (at, A, "\n        ".join([
        tl(3.0, "cc", "✻", "Claude Code"),
        tl(3.8, "in", "&gt;", 'Build Linear ticket DAS-5 "Help Center page"'),
        tl(4.5, "dim", "", "Design: approved at G1 · B, search first"),
        tl(5.4, "run", "⏺", "Reading the ticket and the design"),
        tl(6.4, "ok", "⏺", "Plan ready. Waiting for go."),
    ]))
s = s[:m.start()] + BUILD + "\n\n  " + v3b2 + s[m.end():]

import json
# ---------- his review: the one real "no" of the run ----------
m = re.search(r'<section class="slide[^"]*"[^>]*data-title="V6 · Your review"[\s\S]*?</section>', s)
assert m
v6 = m.group(0)
at6 = re.search(r'data-at="([^"]*)"', v6).group(1)
a = 'data-video="assets/video/v6-review.mp4"'
assert v6.count(a) == 1
beats6 = json.loads(re.search(r"data-beats='([^']*)'", v6).group(1))[1:]
v6b = v6.replace(a, a + ' data-start="3"')
v6b = re.sub(r"data-beats='[^']*'", "data-beats='%s'" % json.dumps(beats6, ensure_ascii=False), v6b)
v6b = re.sub(r'(<i class="vn">)1/\d+(</i><span class="vt">)[^<]*', lambda q: '%s1/%d%s%s' % (q.group(1), len(beats6), q.group(2), beats6[0][1]), v6b, count=1)
REVIEW = '''<section class="slide gt rv" data-title="Stage · My review: the one real no" data-one data-at="%s" data-act="התהליך" data-pos="4">
    <div class="gt-head"><div class="gt-n">לפני השער האחרון</div><div class="gt-q"><span>ה־<span dir="ltr">review</span> שלי</span></div></div>
    <div class="gt-track r"></div><div class="gt-track l"></div>
    <div class="gt-st from"><img src="%scast-claude-code.jpg" alt=""><b><span dir="ltr">Claude Code</span><i>מביא</i></b><em class="rv-skill step" data-step="2">נכתב כלל חדש</em></div>
    <div class="gt-st to"><div class="rv-next">G2</div><b><span>השער האחרון</span></b></div>
    <div class="gt-token"><span class="gt-cap"><span>העמוד החי</span></span><img class="f" src="%sf7-review.jpg" alt=""><img class="f after" src="%sf7b-after.jpg" alt=""><em class="gt-stamp no step" data-step="1">לא</em><em class="gt-stamp fixed step" data-step="2">תוקן</em></div>
    <div class="gt-bar"><b>review</b></div>
    <div class="gt-me"><img src="%scast-me-review.jpg" alt=""></div>
    <div class="gt-say"><b class="gt-i">אני בודק</b><p class="gt-y no step" data-step="1"><em>לא</em><span>התגית מתחרה בכותרת</span></p><p class="gt-y step" data-step="2"><em>תוקן</em><span>וממשיכים</span></p></div>
    <aside class="notes"><p>לפני השער האחרון, ה-review שלי. Claude Code מביא את העמוד החי, ואני בודק אותו מול המחשב.</p><p><b>קליק:</b> לא. בכל שורה יש תגית נושא שמתחרה בכותרת. העבודה חוזרת אליו.</p><p><b>קליק:</b> הוא מתקן, כותב כלל כדי שזה לא יחזור, והעמוד מגיע שוב, מתוקן. עכשיו הוא עובר.</p><p>זה ה"לא" היחיד בריצה, והוא ההוכחה שהשערים אמיתיים. <b>קליק:</b> הסרטון.</p></aside>
  </section>''' % (at6, A, A, A, A)
s = s[:m.start()] + REVIEW + "\n\n  " + v6b + s[m.end():]

# ---------- it checks itself: the work goes through Claude Code's own checks before it ever reaches Daniel ----------
# From the take (15:13 to 15:17): lint, format and build; the page in a browser; "Found a real bug on mobile: the topic chips row
# forces the page wider than the screen. Fixing that"; then the checks again.
m = re.search(r'<section class="slide[^"]*"[^>]*data-title="V5 · It checks itself"[\s\S]*?</section>', s)
assert m
v5 = m.group(0)
at5 = re.search(r'data-at="([^"]*)"', v5).group(1)
a = 'data-video="assets/video/v5-checks.mp4"'
assert v5.count(a) == 1
beats5 = json.loads(re.search(r"data-beats='([^']*)'", v5).group(1))[1:]
v5b = v5.replace(a, a + ' data-start="3"')
v5b = re.sub(r"data-beats='[^']*'", "data-beats='%s'" % json.dumps(beats5, ensure_ascii=False), v5b)
v5b = re.sub(r'(<i class="vn">)1/\d+(</i><span class="vt">)[^<]*', lambda q: '%s1/%d%s%s' % (q.group(1), len(beats5), q.group(2), beats5[0][1]), v5b, count=1)
def post(x, name, marks):
    return '<div class="ck-post" style="left:%dpx"><span class="ck-m">%s</span><b%s>%s</b></div>' % (x, marks, "" if re.search("[א-ת]", name) else ' dir="ltr"', name)
OK = lambda d: '<i class="ok sv-in" style="--d:%ss">✓</i>' % d
CHECKS = '''<section class="slide gt ck" data-title="Stage · It checks itself before I look" data-one data-at="%s" data-act="התהליך" data-pos="4">
    <div class="gt-head"><div class="gt-n">לפני שאני מסתכל</div><div class="gt-q"><span>הוא בודק את עצמו</span></div></div>
    <div class="gt-track r ck-track"></div>
    <div class="gt-st from"><img src="%scast-claude-code.jpg" alt=""><b><span dir="ltr">Claude Code</span><i>בודק</i></b></div>
    <div class="gt-st to ck-me"><img src="%scast-me-review.jpg" alt=""><b><span>אני</span><i>ה־<span dir="ltr">review</span> שלי</i></b></div>
    %s
    %s
    %s
    <div class="ck-token"><img class="f" src="%sf5-build.jpg" alt=""></div>
    <div class="ck-caps">
      <p class="sv-tmp" style="--d:.7s;--e:3.4s">מריץ את הבדיקות, אחת אחת.</p>
      <p class="sv-tmp bad" style="--d:3.7s;--e:6.3s">באג במובייל. הוא מצא אותו לבד.</p>
      <p class="sv-tmp" style="--d:6.6s;--e:8.3s">מתקן, ובודק הכול שוב.</p>
      <p class="sv-in fin" style="--d:8.6s">רק עכשיו זה מגיע אליי.</p>
    </div>
    <aside class="notes"><p>ראיתם עכשיו: מסך שנראה גמור, ואני לא נגעתי במקלדת. <b>אז מי מחליט אם זה טוב?</b> קודם הוא בודק את עצמו, ואחר כך אני.</p><p>השקף רץ לבד, בערך תשע שניות.</p><p>הוא מריץ lint ו-build, פותח את העמוד בדפדפן, ובודק אותו במובייל. במובייל הוא מוצא באג אמיתי: שורת הנושאים רחבה מהמסך. הוא חוזר, מתקן, ומריץ את הכול שוב.</p><p><b>רק עכשיו זה מגיע אליי.</b> קליק: הסרטון.</p><p class="todo-n">מהריצה (15:13 עד 15:17): "Found a real bug on mobile: the topic chips row forces the page wider than the screen."</p></aside>
  </section>''' % (at5, A, A, post(1196, "lint · build", OK(1.4)), post(946, "דפדפן", OK(2.8)),
                    post(696, "מובייל", '<i class="bad sv-tmp" style="--d:3.5s;--e:7.8s">✗</i>' + OK(7.9)), A)
s = s[:m.start()] + CHECKS + "\n\n  " + v5b + s[m.end():]

# ---------- the meeting and the research: three tickets are born, ride to the first gate, and get their research ----------
# From the run: one call, three problems; the PM bot opens DAS-5, DAS-6, DAS-7 in Linear. The research clip is an illustration.
TICKETS = [("Help Center", "DAS-5", 200), ("Download report", "DAS-6", 450), ("Empty results", "DAS-7", 700)]
def start_after_opener(t, video):
    global s
    m = re.search(r'<section class="slide[^"]*"[^>]*data-title="%s"[\s\S]*?</section>' % re.escape(t), s); assert m, t
    x = m.group(0); a = 'data-video="assets/video/%s.mp4"' % video
    assert x.count(a) == 1
    s = s[:m.start()] + x.replace(a, a + ' data-start="3"') + s[m.end():]
    return re.search(r'data-at="([^"]*)"', x).group(1)
def before(t, html):
    global s
    m = re.search(r'<section class="slide[^"]*"[^>]*data-title="%s"' % re.escape(t), s); assert m, t
    s = s[:m.start()] + html + "\n\n  " + s[m.start():]
at1 = start_after_opener("V1 · The meeting", "v1-meeting")
before("V1 · The meeting", '''<section class="slide gt mt" data-title="Stage · The meeting: three tickets" data-one data-at="%s" data-act="התהליך" data-pos="0">
    <div class="gt-head"><div class="gt-n">מכאן מתחילים</div><div class="gt-q"><span>הפגישה</span></div></div>
    <div class="gt-track r full"></div>
    <div class="mt-call"><img src="%sf1-meeting.jpg" alt=""><b>שיחת <span dir="ltr">Zoom</span></b></div>
    <div class="gt-st from mt-pm"><img src="%scast-pm-board.jpg" alt=""><b><span dir="ltr">PM</span><i>מקשיב</i></b></div>
    <div class="gt-bar first"><b>G0</b></div>
    %s
    <div class="ck-caps">
      <p class="sv-tmp" style="--d:.6s;--e:3.2s">שיחה אחת. שלוש בעיות במוצר.</p>
      <p class="sv-tmp" style="--d:3.4s;--e:6.9s">ה־<span dir="ltr">PM</span> מקשיב, ופותח טיקט לכל בעיה.</p>
      <p class="sv-in fin" style="--d:7.1s">שלושה טיקטים מחכים לשער הראשון.</p>
    </div>
    <aside class="notes"><p>מכאן מתחילים. פגישה אחת עם מנהל המוצר, שלוש בעיות במוצר. השקף רץ לבד, בערך שמונה שניות.</p><p>ה-PM שלי ב-Grok Bot מקשיב לשיחה. בסופה יש שלושה טיקטים ב-Linear, אחד לכל בעיה, ואף אחד לא כתב אותם.</p><p><b>קליק:</b> הסרטון.</p></aside>
  </section>''' % (at1, A, A, "\n    ".join(
        '<div class="tk" style="left:%dpx;--from:%dpx;--d:%.1fs"><i></i><b dir="ltr">%s</b></div>' % (x, 1040 - x, 3.4 + .8 * k, n)
        for k, (n, c, x) in enumerate(TICKETS))))
at2 = start_after_opener("V1c · The research (illustration)", "v1c-research")
before("V1c · The research (illustration)", '''<section class="slide gt rs" data-noshare data-title="Stage · The research: something to decide on" data-one data-at="%s" data-act="התהליך" data-pos="0.5">
    <div class="gt-head"><div class="gt-n">המחשה · לפני השער הראשון</div><div class="gt-q"><span>המחקר</span></div></div>
    <div class="gt-track r full"></div>
    <div class="gt-st from"><img src="%scast-research.jpg" alt=""><b><span dir="ltr">Research</span><i>מביא</i></b></div>
    <div class="gt-bar first"><b>G0</b></div>
    %s
    %s
    <div class="ck-caps">
      <p class="sv-tmp" style="--d:.6s;--e:2.9s">לפני שמחליטים: איך אחרים פתרו את זה?</p>
      <p class="sv-tmp" style="--d:3.1s;--e:6.3s">שלושה מסכים ותובנה אחת, לכל טיקט.</p>
      <p class="sv-in fin" style="--d:6.5s">עכשיו יש על מה להחליט.</p>
    </div>
    <aside class="notes"><p>לפני השער הראשון: המחקר. שלושת הטיקטים מחכים, וסוכן המחקר מביא לכל אחד שלושה מסכים של מוצרים אחרים ותובנה אחת. השקף רץ לבד.</p><p><b>זו המחשה</b>, לא חלק מהריצה המצולמת. <b>קליק:</b> הסרטון.</p></aside>
  </section>''' % (at2, A,
        "\n    ".join('<div class="tk still" style="left:%dpx"><i></i><b dir="ltr">%s</b><em class="sv-in" style="--d:%.1fs">✓ מחקר</em></div>' % (x, n, 3.0 + 1.5 * (2 - k))
                       for k, (n, c, x) in enumerate(TICKETS)),
        "\n    ".join('<div class="rs-pack" style="left:%dpx;--from:%dpx;--d:%.1fs"><i></i><i></i><i></i></div>' % (x + 44, 1440 - x, 1.6 + 1.5 * (2 - k))
                       for k, (n, c, x) in enumerate(TICKETS))))

CSS = '''
/* ---------- EXPERIMENT · the gate as a thing that moves: work rides a track, stops at a barrier, "yes" lifts it ---------- */
.gt-head{position:absolute;top:118px;right:110px;left:110px}
.gt-n{font:400 22px/1 var(--mono);color:var(--lime);letter-spacing:.04em}
.gt-q{display:flex;align-items:center;gap:22px;margin-top:14px;font:900 96px/1 var(--sans);letter-spacing:-.02em}
.gt-q .gtag{position:static;margin:0;font-size:56px;padding:10px 16px 8px}
.gt-track{position:absolute;top:629px;height:6px;border-radius:3px}
.gt-track.r{left:850px;right:100px;background:repeating-linear-gradient(90deg,rgba(255,180,60,.85) 0 12px,transparent 12px 30px);animation:gtRun 1s linear infinite}
.gt-track.l{left:100px;width:736px;background:repeating-linear-gradient(90deg,rgba(244,244,246,.22) 0 12px,transparent 12px 30px)}
.gt[data-s="1"] .gt-track.l{background:repeating-linear-gradient(90deg,var(--green) 0 12px,transparent 12px 30px);animation:gtRun 1s linear infinite}
.gt-st{position:absolute;top:332px;width:290px;display:flex;flex-direction:column;align-items:center}
.gt-st img{width:270px;height:270px;object-fit:contain;mix-blend-mode:screen}
.gt-st b{display:flex;align-items:baseline;gap:10px;margin-top:54px;font:700 25px/1 var(--mono);color:#FFD79A;border:1.5px solid rgba(255,180,60,.6);border-radius:999px;padding:9px 18px 8px;background:var(--ink)}
.gt-st b i{font:400 22px/1 var(--sans);font-style:normal;color:rgba(255,215,154,.75)}
.gt-st.from{right:100px}
.gt-st.to{left:100px}
.gt-st.to img,.gt-st.to b{opacity:.2;transition:opacity .7s ease 1.2s}
.gt[data-s="1"] .gt-st.to img,.gt[data-s="1"] .gt-st.to b{opacity:1}
.gt-token{position:absolute;left:872px;top:360px;width:424px;transform-origin:50% 100%}
.gt-token .f{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:12px;border:2px solid rgba(244,244,246,.55);box-shadow:0 10px 40px rgba(0,0,0,.7)}
.gt-cap{position:absolute;bottom:100%;right:0;margin-bottom:10px;display:flex;align-items:center;gap:10px;white-space:nowrap;font:600 25px/1 var(--sans);color:var(--paper)}
.gt-cap img{width:30px;height:30px;padding:4px;border-radius:7px;background:#fff;object-fit:contain}
.gt-cap img.dk{background:none;padding:0}
.gt-stamp{position:absolute;left:-22px;top:-26px;font:900 44px/1 var(--sans);font-style:normal;color:var(--ink);background:var(--green);border-radius:12px;padding:8px 20px 11px;transform:rotate(-9deg);box-shadow:0 6px 24px rgba(0,0,0,.6)}
.gt-bar{position:absolute;left:838px;top:350px;width:11px;height:290px;border-radius:6px;background:var(--lime);box-shadow:0 0 26px rgba(214,242,37,.7);animation:gtPulse 1.6s ease-in-out infinite;transition:height .7s cubic-bezier(.3,.9,.3,1) .25s,background .4s ease .25s}
.gt-bar b{position:absolute;bottom:100%;left:50%;transform:translateX(-50%);margin-bottom:8px;font:500 30px/1 var(--pixel);color:var(--ink);background:var(--lime);border-radius:6px;padding:7px 10px 5px;transition:background .4s ease .25s}
.gt[data-s="1"] .gt-bar{height:34px;background:var(--green);box-shadow:0 0 18px rgba(61,255,162,.6);animation:none}
.gt[data-s="1"] .gt-bar b{background:var(--green)}
.gt-me{position:absolute;left:690px;top:662px;width:306px}
.gt-me img{display:block;width:306px;height:306px;object-fit:contain;mix-blend-mode:screen}
.gt-say{position:absolute;left:110px;width:560px;top:716px;display:flex;flex-direction:column;align-items:flex-start;gap:14px}
.gt-i{font:800 36px/1 var(--sans);color:var(--ink);background:var(--lime);border-radius:999px;padding:10px 28px 11px;animation:gtPulse 1.6s ease-in-out infinite}
.gt[data-s="1"] .gt-i{animation:none}
.gt-say p,.gt-no{display:flex;align-items:center;gap:14px}
.gt-no{position:absolute;left:1010px;top:668px;white-space:nowrap}
.gt-no i{font:400 30px/1 var(--mono);font-style:normal;color:var(--faint)}
.gt-y{white-space:nowrap}
.gt-y{font:700 40px/1.15 var(--sans)}
.gt-no{font:400 27px/1.2 var(--sans);color:var(--dim)}
.gt-say em{flex:none;font:800 26px/1 var(--sans);font-style:normal;border-radius:8px;padding:8px 14px 9px}
.gt-y em{background:var(--green);color:var(--ink);font-size:32px}
.gt-no em{border:1.5px solid rgba(244,244,246,.4);color:var(--dim);font-size:22px;padding:6px 11px 7px}
/* motion: at rest (print, thumbnails, reduced motion) the slide shows the state of its step */
.gt[data-s="1"] .gt-token{transform:translateX(-474px) scale(.6)}
.slide.active.gt .gt-st.from img,.slide.active.gt .gt-st.from b{animation:svIn .5s ease .3s both}
.slide.active.gt .gt-token{animation:gtArrive 1.6s cubic-bezier(.2,.7,.2,1) .9s both}
.slide.active.gt .gt-me img{animation:svIn .5s ease 2.3s both}
.slide.active.gt .gt-say{animation:svIn .5s ease 2.6s both}
.slide.active.gt .gt-no{animation:svIn .5s ease 3s both}
.slide.active.gt[data-s="1"] .gt-token{animation:gtPass 1.5s cubic-bezier(.5,0,.2,1) .55s both}
.slide.active.gt:not([data-s="0"]) .gt-st.from img,.slide.active.gt:not([data-s="0"]) .gt-st.from b,.slide.active.gt:not([data-s="0"]) .gt-me img,.slide.active.gt:not([data-s="0"]) .gt-say,.slide.active.gt:not([data-s="0"]) .gt-no{animation:none}
.gt[data-s="1"] .gt-no{opacity:.35}
.no-motion .slide.active.gt *,.print-mode .slide.gt *{animation:none !important;transition:none !important}
/* the review: the work bounces back on "no", returns fixed, and only then passes */
.gt-token .f.after{position:absolute;left:0;top:0;opacity:0;transition:opacity .3s ease .5s}
.rv[data-s="2"] .gt-token .f.after{opacity:1}
.gt-stamp.no{background:var(--pink,#FF5C8A);color:#fff}
.rv[data-s="2"] .gt-stamp.no{opacity:0 !important}
.gt-stamp.fixed{font-size:36px}
.gt-y.no em{background:var(--pink,#FF5C8A);color:#fff}
.rv[data-s="2"] .gt-y.no{opacity:.4}
.rv-next{width:270px;height:270px;display:grid;place-items:center;font:500 150px/1 var(--pixel);color:var(--lime)}
.rv-skill{position:absolute;top:-34px;font:700 22px/1 var(--sans);font-style:normal;color:var(--ink);background:var(--green);border-radius:999px;padding:8px 14px 9px;white-space:nowrap}
.gt.rv[data-s="1"] .gt-track.l{background:repeating-linear-gradient(90deg,rgba(244,244,246,.22) 0 12px,transparent 12px 30px);animation:none}
.gt.rv[data-s="1"] .gt-st.to>*{opacity:.2}
.gt.rv .gt-st.to>*{opacity:.2;transition:opacity .7s ease 2s}
.gt.rv[data-s="2"] .gt-st.to>*{opacity:1}
.gt.rv[data-s="1"] .gt-bar{height:290px;background:var(--pink,#FF5C8A);box-shadow:0 0 26px rgba(255,92,138,.6)}
.gt.rv[data-s="1"] .gt-bar b{background:var(--pink,#FF5C8A);color:#fff}
.gt.rv[data-s="2"] .gt-bar{height:34px;background:var(--green);box-shadow:0 0 18px rgba(61,255,162,.6);animation:none;transition-delay:1.25s}
.gt.rv[data-s="2"] .gt-bar b{background:var(--green);transition-delay:1.25s}
.gt.rv[data-s="2"] .gt-track.l{background:repeating-linear-gradient(90deg,var(--green) 0 12px,transparent 12px 30px);animation:gtRun 1s linear infinite}
.gt.rv[data-s="2"] .gt-i{animation:none}
.gt.rv[data-s="1"] .gt-token{transform:translateX(436px) scale(.55)}
.gt.rv[data-s="2"] .gt-token{transform:translateX(-474px) scale(.6)}
.slide.active.gt.rv[data-s="1"] .gt-token{animation:rvBack 1.2s cubic-bezier(.5,0,.2,1) .5s both}
.slide.active.gt.rv[data-s="2"] .gt-token{animation:rvFix 2.6s cubic-bezier(.4,0,.2,1) .15s both}
@keyframes rvBack{from{transform:none}to{transform:translateX(436px) scale(.55)}}
@keyframes rvFix{0%{transform:translateX(436px) scale(.55)}42%{transform:none}58%{transform:none}100%{transform:translateX(-474px) scale(.6)}}
/* it checks itself: three posts on the way, one fails, the work goes back, returns, and only then reaches him */
.gt-track.r.ck-track{left:404px;right:404px}
.ck-post{position:absolute;top:606px;width:4px;height:52px;border-radius:2px;background:rgba(244,244,246,.45)}
.ck-post b{position:absolute;top:100%;left:50%;transform:translateX(-50%);margin-top:12px;white-space:nowrap;font:600 25px/1 var(--sans);color:var(--paper)}
.ck-post b[dir=ltr]{font:700 22px/1 var(--mono)}
.ck-m{position:absolute;top:100%;left:50%;width:44px;height:44px;margin:48px 0 0 -22px}
.ck-m i{position:absolute;inset:0;display:grid;place-items:center;border-radius:50%;font:800 26px/1 var(--mono);font-style:normal}
.ck-m i.ok{background:var(--green);color:var(--ink)}
.ck-m i.bad{background:#FF5C8A;color:#fff}
.ck-token{position:absolute;left:0;top:446px;width:300px;transform:translateX(424px);transform-origin:50% 100%}
.ck-token .f{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;object-position:right center;border-radius:10px;border:2px solid rgba(244,244,246,.55);box-shadow:0 10px 36px rgba(0,0,0,.7)}
.ck-caps{position:absolute;left:110px;right:110px;top:800px;height:60px}
.ck-caps p{position:absolute;inset:0;text-align:center;font:700 44px/1.2 var(--sans)}
.ck-caps p.bad{color:#FF8FB0} .ck-caps p.fin{color:var(--lime)}
.ck .gt-st.to img,.ck .gt-st.to b{opacity:1;transition:none}
.ck-me b{color:var(--ink) !important;background:var(--lime) !important;border-color:var(--lime) !important}
.ck-me b span{font-family:var(--sans)} .ck-me b i{color:rgba(7,7,10,.7) !important}
.slide.active.ck .gt-st.to img,.slide.active.ck .gt-st.to b{animation:ckMe .7s ease 8.3s both}
.slide.active.ck .ck-token{animation:ckRun 9s linear .3s both}
.no-motion .slide.active.ck .ck-token,.no-motion .slide.active.ck .gt-st.to img,.no-motion .slide.active.ck .gt-st.to b{animation:none !important}
@keyframes ckMe{from{opacity:.2}to{opacity:1}}
@keyframes ckRun{0%{transform:translateX(1226px) scale(.6);opacity:0}5%{transform:translateX(1226px);opacity:1}
  20%{transform:translateX(956px)}35%{transform:translateX(706px)}37%{transform:translateX(718px)}39%{transform:translateX(700px)}41%{transform:translateX(712px)}43%,46%{transform:translateX(706px)}
  58%{transform:translateX(1226px)}68%{transform:translateX(1226px)}90%,100%{transform:translateX(424px);opacity:1}}
/* no illustrated frame around the clips (Daniel: "why do I need it?"): the clip gets the room instead, 1664x936 in place of 1440x810 */
[data-theme="flight"] .slide .vbox{width:1664px;height:936px;border:1.5px solid rgba(244,244,246,.28);border-image:none;border-radius:14px;overflow:hidden;background:#000}
[data-theme="flight"] .slide .vfoot{padding:0 8px}
/* G2: the yes sends the PR to /ship, where it comes out clean and green; only then the developer gets the automatic message */
.ship-post{left:470px}
.ship-post b{font:700 30px/1 var(--mono) !important;color:var(--dim);border:1.5px solid rgba(244,244,246,.3);border-radius:10px;padding:8px 14px 9px;margin-top:10px;background:var(--ink);transition:color .5s ease 1.6s,background .5s ease 1.6s,border-color .5s ease 1.6s}
.gt.viaship[data-s="1"] .ship-post b{color:var(--ink);background:var(--lime);border-color:var(--lime)}
.gt.viaship .gt-st.to img,.gt.viaship .gt-st.to b{transition:opacity .7s ease 4.2s}
.gt.viaship .gt-say{top:748px}
.gt-st b{white-space:nowrap}
.gt.viaship[data-s="1"] .gt-token .f.after{opacity:1;transition:opacity .4s ease 2.5s}
.gt-cap .c1{position:absolute;right:0;bottom:0;display:flex;align-items:center;gap:10px;white-space:nowrap;opacity:0;transition:opacity .4s ease 2.5s}
.gt-cap .c0{transition:opacity .3s ease 2.4s}
.gt.viaship[data-s="1"] .gt-cap .c0{opacity:0}
.gt.viaship[data-s="1"] .gt-cap .c1{opacity:1}
.gt-stamp.clean{left:auto;right:-20px;top:-26px;transform:rotate(8deg);opacity:0;transition:opacity .3s ease 2.7s}
.gt.viaship[data-s="1"] .gt-stamp.clean{opacity:1}
.gt-y.then{opacity:0;font-size:34px;transition:opacity .5s ease 4.2s}
.gt.viaship[data-s="1"] .gt-y.then{opacity:1}
.gt.viaship[data-s="1"] .gt-token{transform:translateX(-560px) scale(.5)}
.slide.active.gt.viaship[data-s="1"] .gt-token{animation:gtShipChain 4.4s cubic-bezier(.45,0,.25,1) .5s both}
@keyframes gtShipChain{0%{transform:none}28%{transform:translateX(-398px) scale(.6)}70%{transform:translateX(-398px) scale(.6)}100%{transform:translateX(-560px) scale(.5)}}
/* after a yes the right side has done its part: it fades almost out, the eye belongs on the left */
.gt-st.from img,.gt-st.from b,.gt-track.r,.gt-no{transition:opacity .6s ease .9s}
.gt[data-s="1"] .gt-st.from img,.gt[data-s="1"] .gt-st.from b,.gt[data-s="1"] .gt-no{opacity:.34}
.gt[data-s="1"] .gt-track.r{opacity:1}
.gt.rv[data-s="1"] .gt-st.from img,.gt.rv[data-s="1"] .gt-st.from b,.gt.rv[data-s="1"] .gt-track.r{opacity:1}
.gt.rv[data-s="2"] .gt-st.from img,.gt.rv[data-s="2"] .gt-st.from b{opacity:.34;transition:opacity .6s ease 2.3s}
.gt.rv[data-s="2"] .gt-track.r{opacity:1}
/* the meeting and the research: tickets as small cards on the same track, queuing at the first gate */
.gt-track.r.full{left:180px;right:100px}
.gt-bar.first{left:158px}
.mt-call{position:absolute;right:110px;top:428px;width:300px;display:flex;flex-direction:column;align-items:center;gap:64px}
.mt-call img{display:block;width:300px;aspect-ratio:16/9;object-fit:cover;border-radius:10px;border:2px solid rgba(244,244,246,.5)}
.mt-call b{font:600 25px/1 var(--sans);color:var(--paper);border:1.5px solid rgba(244,244,246,.35);border-radius:999px;padding:9px 18px 10px;background:var(--ink)}
.gt-st.from.mt-pm{right:450px}
.tk{position:absolute;top:554px;width:236px;height:64px;display:flex;align-items:center;gap:10px;padding:0 14px;border-radius:12px;background:#15151C;border:1.5px solid rgba(244,244,246,.45);box-shadow:0 8px 26px rgba(0,0,0,.6);direction:ltr}
.tk i{flex:none;width:14px;height:14px;border-radius:50%;border:2.5px solid #FFB43C}
.tk b{flex:1;font:700 21px/1 var(--mono);color:var(--paper);white-space:nowrap}
.tk u{text-decoration:none;font:400 15px/1 var(--mono);color:var(--dim)}
.tk em{position:absolute;left:50%;top:100%;transform:translateX(-50%);margin-top:28px;white-space:nowrap;direction:rtl;font:700 20px/1 var(--sans);font-style:normal;color:var(--ink);background:var(--green);border-radius:999px;padding:7px 14px 8px}
.slide.active.mt .mt-call{animation:svIn .5s ease .3s both}
.slide.active.mt .mt-pm img,.slide.active.mt .mt-pm b{animation:svIn .5s ease 1.9s both}
.slide.active.mt .tk{animation:tkRide 1.6s cubic-bezier(.3,.7,.2,1) var(--d) both}
.rs-pack{position:absolute;top:462px;display:flex;gap:8px}
.rs-pack i{width:42px;height:66px;border-radius:6px;border:2px solid rgba(244,244,246,.8);background:linear-gradient(rgba(244,244,246,.5),rgba(244,244,246,.5)) 6px 8px/26px 4px no-repeat,linear-gradient(rgba(244,244,246,.25),rgba(244,244,246,.25)) 6px 18px/18px 4px no-repeat,#0E0E13}
.slide.active.rs .rs-pack{animation:tkRide 1.4s cubic-bezier(.3,.7,.2,1) var(--d) both}
.no-motion .slide.active.mt *,.no-motion .slide.active.rs *{animation:none !important}
@keyframes tkRide{from{transform:translateX(var(--from)) scale(.6);opacity:0}25%{opacity:1}to{transform:none;opacity:1}}
/* the build slide: the same track, and the work goes into the Mac */
.bm-sub{font:400 36px/1.25 var(--sans);color:var(--paper);margin-top:14px}
.bm-from{top:452px;right:110px}
.bm-from b i{font-family:var(--mono);font-size:19px}
.gt-track.r.bm-track{top:612px;left:1162px;right:410px}
.bm-token{position:absolute;left:1180px;top:556px;display:flex;align-items:center;gap:10px;white-space:nowrap;font:600 23px/1 var(--sans);color:var(--ink);background:var(--paper);border-radius:10px;padding:9px 14px 10px;opacity:0}
.bm-token img{width:26px;height:26px;filter:invert(1)}
.bm-mac{position:absolute;left:110px;top:372px;width:1040px;height:520px;border:3px solid rgba(244,244,246,.8);border-radius:20px;background:#0C0D12;box-shadow:0 0 0 9px #101015,0 0 0 10px rgba(244,244,246,.25)}
.bm-mac::after{content:'';position:absolute;left:50%;top:100%;margin-top:12px;width:240px;height:44px;transform:translateX(-50%);background:linear-gradient(#101015,#101015) center top/90px 30px no-repeat,linear-gradient(rgba(244,244,246,.5),rgba(244,244,246,.5)) center bottom/240px 3px no-repeat}
.bm-bar{height:46px;display:flex;align-items:center;gap:14px;padding:0 18px;border-bottom:1px solid rgba(244,244,246,.14);font:400 18px/1 var(--mono);color:var(--dim);direction:ltr}
.bm-bar u{width:12px;height:12px;border-radius:50%;background:#FF5F57;box-shadow:20px 0 #FEBC2E,40px 0 #28C840;margin-right:44px}
.bm-bar b{margin-left:auto;direction:rtl;font:700 20px/1 var(--sans);color:var(--ink);background:var(--lime);border-radius:999px;padding:7px 14px 8px}
.bm-scr{padding:26px 30px;font:400 28px/1 var(--mono);color:#D9DBE3;text-align:left}
.bm-l{display:flex;align-items:baseline;gap:14px;height:62px;white-space:nowrap}
.bm-l i{flex:none;width:26px;text-align:center;font-style:normal;color:var(--dim)}
.bm-l.cmd{font-weight:700;font-size:32px;color:var(--paper)}
.bm-l.cc,.bm-l.cc i{color:#E8956B;font-weight:700}
.bm-l.in{color:var(--paper)} .bm-l.dim{color:#8D92A0}
.bm-l.run i{color:#E8956B} .bm-l.ok,.bm-l.ok i{color:var(--green)}
.bm-type{display:inline-block;overflow:hidden;white-space:nowrap;vertical-align:bottom}
.slide.active.bm .bm-from img,.slide.active.bm .bm-from b{animation:svIn .5s ease .3s both}
.slide.active.bm .bm-token{animation:bmGo 1.3s cubic-bezier(.4,0,.3,1) .9s both}
.slide.active.bm .bm-type{animation:bmType .7s steps(6) 2.2s both}
.slide.active.bm .bm-mac{animation:bmWake .8s ease 1.9s both}
.no-motion .slide.active.bm *,.print-mode .slide.bm *{animation:none !important}
@keyframes bmGo{0%{transform:translateX(250px);opacity:0}15%{opacity:1}80%{opacity:1}100%{transform:translateX(-60px) scale(.7);opacity:0}}
@keyframes bmType{from{width:0}to{width:6ch}}
@keyframes bmWake{from{box-shadow:0 0 0 9px #101015,0 0 0 10px rgba(244,244,246,.25)}to{box-shadow:0 0 0 9px #101015,0 0 0 10px rgba(244,244,246,.25),0 0 70px rgba(232,149,107,.28)}}
@keyframes gtArrive{from{transform:translateX(500px) scale(.35);opacity:0}to{transform:none;opacity:1}}
@keyframes gtPass{from{transform:none}to{transform:translateX(-474px) scale(.6)}}
@keyframes gtRun{to{background-position:-30px 0}}
@keyframes gtPulse{0%,100%{filter:brightness(1)}50%{filter:brightness(1.35)}}
'''
# ---------- Daniel 29.11: "this slide can be deleted" (Figma next to the live preview, "amazing, and a bit scary" / "not a mockup") ----------
# Its bridge line ("so who decides if it is good?") now opens the notes of the checks slide; the 8-versus-12 articles point stays in the V3b notes.
m = re.search(r'<section class="slide[^"]*"[^>]*data-title="Not a mockup\. A pull request\."[\s\S]*?</section>\s*', s)
assert m
s = s[:m.start()] + s[m.end():]

i = s.index("</style>"); s = s[:i] + CSS + s[i:]
s = s.replace("<title>", "<title>[ניסוי · שערים] ", 1)
open(os.path.join(ROOT, "archive", "index-stages-experiment.html"), "w", encoding="utf-8").write(s)
secs = re.findall(r'<section class="slide[^"]*"[^>]*data-title="([^"]*)"', s)
print("experiment: archive/index-stages-experiment.html | slides:", len(secs), "| gates rebuilt:", n_done)
for k, t in enumerate(secs, 1):
    if t in GATES: print("  gate at", k, "·", t)
