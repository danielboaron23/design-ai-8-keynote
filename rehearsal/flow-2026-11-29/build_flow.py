"""Builds flow.html: every slide of the flight deck in order, grouped by chapter, from the thumbnails in thumbs/.
Run rehearsal/deckshots.mjs first (node deckshots.mjs http://localhost:4180/index.html flow-2026-11-29/thumbs)."""
import re, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
deck = open(os.path.join(HERE, "..", "..", "index.html"), encoding="utf-8").read()
secs = re.findall(r'<section class="slide[^"]*"[^>]*>', deck)
slides = [(re.search(r'data-title="([^"]*)"', s).group(1), re.search(r'data-at="([^"]*)"', s).group(1)) for s in secs]

HE = {
 "Opening · where can the design process go": "קוקפיט: לאן תהליך העיצוב יכול להגיע?",
 "Daniel Boaron": "דניאל בוארון",
 "Last conference: one process, Skills": "בכנס הקודם: תהליך אחד",
 "Today: four terminals, and my agents run them with me": "ככה אני עובד היום: ארבעה טרמינלים והסוכנים",
 "What is Grok Bot": "Grok Bot: צוות של בוטים",
 "The room: one conversation with all my agents": "החדר: שיחה אחת עם כל הסוכנים",
 "My team": "הצוות שלי",
 "DESIGNERS ___": "מעצבים ___",
 "Agents do the work. I hold the gates.": "אני מחזיק את השערים",
 "What is a gate": "מה זה שער?",
 "The product": "המוצר",
 "One feature. Three stops.": "שלושה פיצ׳רים, אותו מסלול",
 "V1 · The meeting": "סרטון: הפגישה",
 "V1c · The research (illustration)": "סרטון: המחקר (המחשה)",
 "G0 · Is this worth building?": "שער G0: שווה לבנות?",
 "V2 · The room (G0)": "סרטון: החדר",
 "G1 · Three directions. I pick one.": "שער G1: שלושה כיוונים",
 "V3 · Three directions (G1)": "סרטון: שלושה כיוונים",
 "V3b · The build": "סרטון: הבנייה",
 "Stage · The meeting: three tickets": "שלב: הפגישה, שלושה טיקטים",
 "Stage · The research: something to decide on": "שלב: המחקר (המחשה)",
 "Stage · Grok Bot starts Claude Code on my Mac": "שלב: ה־PM פותח את Claude Code ב־Mac",
 "Stage · It checks itself before I look": "שלב: הוא בודק את עצמו",
 "Stage · My review: the one real no": "שלב: ה־review שלי, ה״לא״ האחד",
 "V5 · It checks itself": "סרטון: הוא בודק את עצמו",
 "V6 · Your review": "סרטון: ה־review שלי",
 "V6b · I go over the product, then decide (G2)": "סרטון: עובר על המסך, ואז מחליט",
 "Every review comment is a training session.": "כל הערה היא שיעור",
 "G2 · Ready for dev?": "שער G2: מוכן לפיתוח?",
 "V7 · The handoff": "סרטון: ההעברה",
 "The handoff message": "הודעה אחת למפתח",
 "Before the yes: /ship": "ומכאן: /ship",
 "V7a · /ship at work (illustration)": "המחשה: /ship בעבודה",
 "You saw one. Three were built.": "ראיתם אחד. נבנו שלושה.",
 "V4 · Three at once": "סרטון: שלושה במקביל",
 "3 features, ready for dev at the same time": "3 פיצ׳רים מוכנים, באותו זמן",
 "What this gives me": "מה זה נותן לי",
 "The Gate Card": "ה־Gate Card",
 "What happens at a gate": "מה קורה בשער?",
 "DESIGNERS BUILD": "מעצבים בונים",
 "From a team of one to a whole team": "מצוות של איש אחד לצוות שלם",
 "The next design system isn't only components. It's gates.": "מערכת העיצוב הבאה היא שערים",
 "Pick one workflow. Write three gates. This week.": "תהליך אחד, שלושה שערים, השבוע",
 "V8 · Closing": "סרטון הסיום",
 "They lead · QR": "מעצבים מובילים, ואז ה־QR",
 "They lead": "מעצבים מובילים",
 "QR · Gate Card and resources": "QR: ה־Gate Card והמשאבים",
 "Thank you · curtain call": "תודה על ההקשבה",
}
BADGE = {
 "What is a gate": ("חדש", "new"),
 "The product": ("חדש", "new"),
 "What happens at a gate": ("חדש", "new"),
 "They lead · QR": ("חדש", "new"),
 "Stage · The meeting: three tickets": ("חדש", "new"),
 "Stage · The research: something to decide on": ("חדש", "new"),
 "Stage · Grok Bot starts Claude Code on my Mac": ("חדש", "new"),
 "Stage · It checks itself before I look": ("חדש", "new"),
 "Stage · My review: the one real no": ("חדש", "new"),
 "G0 · Is this worth building?": ("עיצוב חדש", "chg"),
 "G1 · Three directions. I pick one.": ("עיצוב חדש", "chg"),
 "G2 · Ready for dev?": ("עיצוב חדש", "chg"),
}
CH = [("א", "מאיפה באתי", 1, 10, "שנה שעברה Skills ותהליך אחד. היום סוכנים, והצוות שלי."),
      ("ב", "התהליך מקצה לקצה", 11, 32, "המוצר, ואז פיצ׳ר אחד עובר שלושה שערים, מהפגישה ועד ה־PR."),
      ("ג", "שלושה במקביל", 33, 34, "אותה ריצה, שלושה פיצ׳רים, ומה יצא."),
      ("ד", "מה לוקחים", 35, 39, "מה זה נותן לי, מעצב אחד וצוות שלם, והסיום עם ה־QR.")]
assert len(slides) == 39 and all(t in HE for t, _ in slides), [t for t, _ in slides if t not in HE]

def tile(k):
    t, at = slides[k - 1]
    b = BADGE.get(t)
    return ('<figure><div class="im%s"><img src="thumbs/%02d.jpg" alt=""></div><figcaption><b>%d</b><span>%s%s</span><i>%s</i></figcaption></figure>'
            % ((' ' + b[1]) if b else '', k, k, html.escape(HE[t]), (' <em class="%s">%s</em>' % (b[1], b[0])) if b else '', at))

out = ['''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>שלושה שערים · הפלואו · 29.11.2026</title><style>
@font-face{font-family:'Ploni';src:url('../../fonts/ploni-regular.woff2') format('woff2');font-weight:400}
@font-face{font-family:'Ploni';src:url('../../fonts/ploni-bold.woff2') format('woff2');font-weight:700 900}
@font-face{font-family:'JetBrains Mono';src:url('../../fonts/JetBrainsMono-Regular.ttf') format('truetype')}
*{box-sizing:border-box}body{margin:0;background:#07070A;color:#F4F4F6;font:400 17px/1.4 'Ploni',Arial,sans-serif;padding:34px 40px 50px;width:1920px}
h1{font-size:40px;font-weight:900;margin:0}h1 span{color:#D6F225}
.sub{color:rgba(244,244,246,.6);font-size:19px;margin:6px 0 4px}
.legend{display:flex;gap:16px;margin:12px 0 0;font-size:15px;color:rgba(244,244,246,.7)}
em{font-style:normal;font-weight:700;font-size:13px;padding:3px 8px;border-radius:4px}
em.new{background:#D6F225;color:#07070A}em.chg{background:#FFB43C;color:#07070A}em.mov{background:#8B5CFF;color:#fff}
section{margin-top:30px}
.ch{display:flex;align-items:baseline;gap:14px;border-bottom:2px solid rgba(244,244,246,.25);padding-bottom:8px;margin-bottom:14px}
.ch b{font:700 20px/1 'JetBrains Mono',monospace;background:#D6F225;color:#07070A;width:34px;height:34px;display:grid;place-items:center;border-radius:50%}
.ch h2{font-size:28px;font-weight:900;margin:0}.ch p{margin:0;color:rgba(244,244,246,.6);font-size:18px}
.ch i{margin-inline-start:auto;font:400 16px/1 'JetBrains Mono',monospace;font-style:normal;color:#D6F225;direction:ltr}
.grid{display:grid;grid-template-columns:repeat(6,1fr);gap:16px 14px}
figure{margin:0}.im{position:relative;border:1px solid rgba(244,244,246,.22);border-radius:8px;overflow:hidden;aspect-ratio:16/9;background:#000}
.im img{display:block;width:100%;height:100%;object-fit:cover}.im.new{border:2px solid #D6F225}.im.chg{border:2px solid #FFB43C}.im.mov{border:2px solid #8B5CFF}
figcaption em{margin-inline-start:6px;vertical-align:1px;white-space:nowrap;display:inline-block}
figcaption{display:flex;align-items:baseline;gap:8px;margin-top:6px;font-size:16px}
figcaption b{font:700 14px/1 'JetBrains Mono',monospace;color:#D6F225;flex:none}
figcaption span{flex:1;font-weight:700}figcaption i{font:400 13px/1 'JetBrains Mono',monospace;font-style:normal;color:rgba(244,244,246,.5);direction:ltr;flex:none}
</style></head><body>
<h1>שלושה שערים · <span>הפלואו החדש</span></h1>
<p class="sub">40 שקפים · השקף האחרון עולה ב־16:45 · אחרי דברי הפתיחה (17 שקפים, 9:35) · כל שקף מצולם אחרי כל הלחיצות שלו</p>
<div class="legend"><span><em class="new">חדש</em> שקף שלב שנבנה עכשיו</span><span><em class="chg">עיצוב חדש</em> אותו שער, בשפת המסילה</span><span>הסרטונים עכשיו בלי מסגרת ובלי כרטיס המטוס</span></div>''']
for letter, name, a, b, desc in CH:
    out.append('<section><div class="ch"><b>%s</b><h2>%s</h2><p>%s</p><i>%s → %s · %d slides</i></div><div class="grid">%s</div></section>'
               % (letter, name, desc, slides[a - 1][1], slides[b - 1][1], b - a + 1, "".join(tile(k) for k in range(a, b + 1))))
out.append("</body></html>")
open(os.path.join(HERE, "flow.html"), "w", encoding="utf-8").write("\n".join(out))
print("ok")
