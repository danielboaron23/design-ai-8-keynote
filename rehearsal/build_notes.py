#!/usr/bin/env python3
"""Builds the rehearsal document from the deck: every slide with its picture, timing, clicks and speaker notes.
Run again after any change to the notes:  python3 rehearsal/build_notes.py   (thumbnails come from the deck walk, see the log)."""
import io, os, re, html, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); DECK = os.path.dirname(HERE)
s = io.open(os.path.join(DECK, 'index.html'), encoding='utf-8').read()
ms = [m.start() for m in re.finditer(r'<section class="slide', s)]; ms.append(len(s))
def sec(t): m, x = t.split(':'); return int(m) * 60 + int(x)
def mmss(n): return '%d:%02d' % (n // 60, n % 60)
slides = []
for i in range(len(ms) - 1):
    b = s[ms[i]:ms[i + 1]]
    n = re.search(r'<aside class="notes">(.*?)</aside>', b, re.S)
    ps = re.findall(r'<p( class="todo-n")?>(.*?)</p>', n.group(1), re.S) if n else []
    v = re.search(r'data-video="assets/video/([^"]*)"', b); d = re.search(r'<span class="r">([^<]*)</span>', b)
    slides.append(dict(k=i + 1, title=re.search(r'data-title="([^"]*)"', b).group(1), at=sec(re.search(r'data-at="([^"]*)"', b).group(1)),
                       act=re.search(r'data-act="([^"]*)"', b).group(1), steps=max([int(x) for x in re.findall(r'data-step="(\d+)"', b)] or [0]),
                       video=v.group(1) if v else None, vlen=d.group(1) if (v and d) else ('0:26' if v else None),
                       say=[p for c, p in ps if not c], todo=[p for c, p in ps if c]))
for a, b in zip(slides, slides[1:]): a['slot'] = b['at'] - a['at']
slides[-1]['slot'] = 0
total = slides[-1]['at']; clicks = sum(x['steps'] for x in slides); vids = [x for x in slides if x['video']]
vsec = sum(sec(x['vlen']) for x in vids)
E = html.escape
rows = ''.join('<tr><td class="n">%d</td><td class="n">%s</td><td class="n">%s</td><td class="t" dir="ltr">%s</td><td class="n">%s</td><td class="n">%s</td></tr>' %
               (x['k'], mmss(x['at']), ('%d ש׳' % x['slot']) if x['slot'] else '', E(x['title']), x['steps'] or '', ('▶ ' + x['vlen']) if x['video'] else '') for x in slides)
cards = []; act = None
for x in slides:
    if x['act'] != act:
        act = x['act']; cards.append('<h2 class="act">%s</h2>' % E(act))
    badges = '<span class="b time">%s</span>' % mmss(x['at'])
    if x['slot']: badges += '<span class="b">%d שניות</span>' % x['slot']
    if x['steps']: badges += '<span class="b click">%d קליקים</span>' % x['steps'] if x['steps'] > 1 else '<span class="b click">קליק אחד</span>'
    if x['video']: badges += '<span class="b vid">סרטון %s%s</span>' % (x['vlen'], ' · עם קול' if x['video'].startswith('v1-') else '')
    say = ''.join('<p>%s</p>' % p for p in x['say']) or '<p class="none">אין הערות לשקף הזה.</p>'
    todo = ('<div class="todo"><b>לבדוק לפני הבמה (לא לומר):</b>' + ''.join('<p>%s</p>' % p for p in x['todo']) + '</div>') if x['todo'] else ''
    cards.append('<article class="s"><div class="pic"><img src="thumbs/%02d.jpg" alt=""><div class="num">%d</div></div><div class="txt"><div class="meta">%s</div><div class="ttl" dir="ltr">%s</div>%s%s</div></article>'
                 % (x['k'], x['k'], badges, E(x['title']), say, todo))
doc = '''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>הערות לדובר · שלושת השערים</title><style>
@font-face{font-family:'Heebo';src:url('../fonts/Heebo-Light.ttf') format('truetype');font-weight:300}
@font-face{font-family:'Heebo';src:url('../fonts/Heebo-Regular.ttf') format('truetype');font-weight:400}
@font-face{font-family:'Heebo';src:url('../fonts/Heebo-Medium.ttf') format('truetype');font-weight:500 700}
@font-face{font-family:'JetBrains Mono';src:url('../fonts/JetBrainsMono-Regular.ttf') format('truetype')}
:root{--ink:#111114;--dim:#5b5b63;--line:#dcdcd6;--paper:#fbfbf8;--lime:#5f7300;--limebg:#eef6b8;--amber:#9a5b00;--amberbg:#ffe9c4;--pink:#b3125f;--pinkbg:#ffe3ef}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--paper);color:var(--ink);font:400 17px/1.6 'Heebo',Arial,sans-serif;padding:28px 20px 60px}
.wrap{max-width:980px;margin:0 auto}
h1{font:500 34px/1.15 'Heebo',sans-serif}
.sub{color:var(--dim);margin-top:6px}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 8px}
.stats span{border:1px solid var(--line);border-radius:10px;padding:8px 14px;background:#fff}
.stats b{font-weight:500}
.how{margin:16px 0 0;padding:14px 16px;border:1px solid var(--line);border-radius:12px;background:#fff}
.how p{margin-top:6px} .how p:first-child{margin-top:0}
.open{margin-top:12px;padding:14px 16px;border-radius:12px;background:var(--pinkbg);color:#5a0a31}
.open li{margin-inline-start:20px;margin-top:4px}
h2{font:500 22px/1.2 'Heebo',sans-serif;margin:34px 0 12px}
table{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);font-size:14px}
th,td{border-bottom:1px solid var(--line);padding:5px 9px;text-align:right}
th{font-weight:500;background:#f1f1ec} td.n{white-space:nowrap;font-family:'JetBrains Mono',monospace;font-size:13px} td.t{text-align:left;font-size:13.5px}
h2.act{margin:40px 0 14px;padding:8px 14px;background:var(--ink);color:#fff;border-radius:10px;font-size:20px;break-after:avoid}
.s{display:grid;grid-template-columns:300px 1fr;gap:20px;padding:16px;margin-bottom:14px;background:#fff;border:1px solid var(--line);border-radius:14px;break-inside:avoid}
.pic{position:relative}
.pic img{display:block;width:100%;border-radius:8px;border:1px solid #000}
.num{position:absolute;top:8px;right:8px;min-width:34px;height:34px;padding:0 8px;border-radius:9px;background:#d6f225;color:#050506;font:500 20px/34px 'JetBrains Mono',monospace;text-align:center}
.meta{display:flex;flex-wrap:wrap;gap:6px}
.b{font:400 13px/1 'Heebo',sans-serif;padding:6px 9px;border-radius:7px;background:#f1f1ec;color:var(--dim)}
.b.time{font-family:'JetBrains Mono',monospace;background:var(--ink);color:#fff}
.b.click{background:var(--limebg);color:var(--lime)} .b.vid{background:var(--amberbg);color:var(--amber)}
.ttl{font:400 13px/1.3 'JetBrains Mono',monospace;color:var(--dim);margin:10px 0 8px;text-align:left}
.txt p{font-size:18px;line-height:1.55;margin-top:9px}
.txt p b{background:var(--limebg);color:#3d4a00;font-weight:500;padding:1px 6px;border-radius:5px}
.txt p.none{color:var(--dim)}
.todo{margin-top:12px;padding:10px 12px;border-right:4px solid var(--pink);background:var(--pinkbg);border-radius:8px}
.todo>b{font:500 13px/1 'Heebo',sans-serif;color:var(--pink);background:none;padding:0}
.todo p{font-size:14.5px;line-height:1.5;color:#5a0a31;margin-top:6px}
.todo p b{background:none;color:inherit;padding:0}
@media (max-width:720px){.s{grid-template-columns:1fr}}
@media print{body{padding:0;background:#fff;font-size:12.5pt}.wrap{max-width:none}.s{grid-template-columns:230px 1fr;border-radius:8px;padding:10px}.txt p{font-size:12.5pt}@page{size:A4;margin:12mm}}
</style></head><body><div class="wrap">
<h1>הערות לדובר · שלושת השערים של המעצב</h1>
<p class="sub">Design AI 8.0 · 16.12.2026 · הבימה · נבנה מתוך המצגת, כולל כל הקליקים והסרטונים.</p>
<div class="stats"><span><b>{{n}}</b> שקפים</span><span>אורך מתוכנן <b dir="ltr">{{total}}</b></span><span><b>{{clicks}}</b> קליקים</span><span><b>{{nv}}</b> סרטונים, יחד <b dir="ltr">{{vt}}</b></span></div>
<div class="how"><p><b>איך לקרוא את הדף:</b> לכל שקף יש תמונה (אחרי כל הקליקים), הזמן שבו הוא אמור לעלות, כמה זמן יש לו, ומה אומרים.</p>
<p>מילים מסומנות בירוק הן קליק או רגע בסרטון. קופסה ורודה היא תזכורת בשבילך, לא משהו שאומרים על הבמה.</p>
<p>בזמן סרטון: בסרטון הפגישה (V1) יש קול, אז שותקים. בסרטון הסיום (V8) לא מדברים. בשאר הסרטונים מדברים מעליהם.</p></div>
<div class="open"><b>שלושה דברים שעוד מחכים לך:</b><ul><li>שקף 2: שלושת המספרים עליך (כנסים, מעצבים, סדנאות) עדיין משנה שעברה.</li><li>שקף 7: כמה זמן אתה עובד ככה עם Grok Bot.</li><li>שקף 5: לאשר את שמות חמשת הסוכנים מול הדפים הרשמיים.</li></ul></div>
<h2>סדר ההרצאה בעמוד אחד</h2>
<table><tr><th>#</th><th>עולה ב־</th><th>אורך</th><th>שקף</th><th>קליקים</th><th>סרטון</th></tr>{{rows}}</table>
{{cards}}
</div></body></html>'''
for key, val in dict(n=len(slides), total=mmss(total), clicks=clicks, nv=len(vids), vt=mmss(vsec), rows=rows, cards=''.join(cards)).items():
    doc = doc.replace('{{%s}}' % key, str(val))
out = os.path.join(HERE, 'speaker-notes.html'); io.open(out, 'w', encoding='utf-8').write(doc)
pdf = os.path.join(HERE, 'speaker-notes.pdf')
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                '--print-to-pdf=' + pdf, 'file://' + out], capture_output=True)
print('slides', len(slides), 'total', mmss(total), 'clicks', clicks, 'videos', len(vids), mmss(vsec), '| pdf', os.path.getsize(pdf) // 1024, 'KB')
