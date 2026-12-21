#!/usr/bin/env python3
"""Builds the practice sheet: the opening remarks and the flight talk in one document, every slide with its picture,
its time on the 30-minute clock, its clicks and its speaker notes. PRIVATE: it holds the speaker notes and the research slide.

  python3 -I rehearsal/build_practice.py      ->  rehearsal/practice-2026-12-13/דף-אימון-הערות-לדובר.html and .pdf

Pictures (run from rehearsal/, with the local server up; the folders must exist):
  node deckshots.mjs http://localhost:4180/index.html practice-2026-12-13/flight-thumbs
  node deckshots.mjs http://localhost:4180/opening/index.html practice-2026-12-13/opening-thumbs
Run both walks again after a change to the slides, then this script. The 30.11 and 7.12 sheets stay in their own folders as they were."""
import os, re, sys, html, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); DECK = os.path.dirname(HERE)
FOLDER = 'practice-2026-12-13'; OUT = os.path.join(HERE, FOLDER)
# Hebrew slide names and the four chapters of the flight come from the flow page's builder. Only that part of it is run:
# importing the whole file would write flow.html again from its own, older pictures.
class bf: pass
_src = open(os.path.join(HERE, 'flow-2026-11-29', 'build_flow.py'), encoding='utf-8').read(); _g = {}
exec(_src[_src.index('HE = {'):_src.index('assert len(slides)')], _g); bf.HE, bf.CH = _g['HE'], _g['CH']
# 14.12: two names changed after the flow page was built (the map slide's new title; 'agents', never 'bots')
bf.HE['One feature. Three stops.'] = 'המסלול של כל פיצ׳ר: שלושה שערים'; bf.HE['What is Grok Bot'] = 'Grok Bot: צוות של סוכנים'
E = html.escape
sec = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1])
mmss = lambda n: '%d:%02d' % (n // 60, n % 60)
OPENING_LEN = sec('10:29'); SHOW = 30 * 60

# ---------- the opening ----------
o = open(os.path.join(DECK, 'opening', 'index.html'), encoding='utf-8').read()
cut = o.find('<!-- Slides cut'); o = o[:cut] if cut > 0 else o
op = []
for k, b in enumerate(re.split(r'(?=<section class="slide)', o)[1:], 1):
    spk = re.search(r'<template class="spk">([\s\S]*?)</template>', b)
    ps = re.findall(r'<p(?: data-s="(\d+)")?>([\s\S]*?)</p>', spk.group(1)) if spk else []
    todo = re.findall(r'<p class="todo-n">([\s\S]*?)</p>', spk.group(1)) if spk else []   # 13.12: reminders in the opening are shown too
    vid = 's-after' in b[:b.index('>')]   # 13.12: the "what you get from us" video, three parts, one per click
    steps = max([int(s) for s, _ in ps if s] or [0])
    say = [('<span class="k">קליק %s</span> ' % s if s and int(s) else '') + p for s, p in ps]
    op.append(dict(k=k, title=re.search(r'data-title="([^"]*)"', b).group(1), at=sec(re.search(r'data-time="([^"]*)"', b).group(1)),
                   steps=steps, say=say, todo=todo, video='after-conference' if vid else None, vlen='3 חלקים, בלי קול' if vid else None, pic='opening-thumbs/%02d.jpg' % k))
for a, b in zip(op, op[1:]): a['slot'] = b['at'] - a['at']
op[-1]['slot'] = OPENING_LEN - op[-1]['at']

# ---------- the flight ----------
s = open(os.path.join(DECK, 'index.html'), encoding='utf-8').read()
fl = []
for k, b in enumerate(re.split(r'(?=<section class="slide)', s)[1:], 1):
    b = b[:b.index('</section>')]
    n = re.search(r'<aside class="notes">([\s\S]*?)</aside>', b)
    ps = re.findall(r'<p( class="todo-n")?(?: data-[se]="\d+")*>([\s\S]*?)</p>', n.group(1)) if n else []
    v = re.search(r'data-video="assets/video/([^"]*)"', b); d = re.search(r'<span class="r">([^<]*)</span>', b)
    title = re.search(r'data-title="([^"]*)"', b).group(1)
    fl.append(dict(k=k, title=bf.HE[title], at=sec(re.search(r'data-at="([^"]*)"', b).group(1)),
                   steps=0 if 'data-quiet' in b[:b.index('>')] else max([int(x) for x in re.findall(r'data-step="(\d+)"', b)] or [0]),   # 6.12: on a quiet slide a press goes straight on
                  
                   video=v.group(1) if v else None, vlen=d.group(1) if (v and d) else None, private='data-noshare' in b[:400],
                   say=[p for c, p in ps if not c], todo=[p for c, p in ps if c], pic='flight-thumbs/%02d.jpg' % k))
for a, b in zip(fl, fl[1:]): a['slot'] = b['at'] - a['at']
fl[-1]['slot'] = 0
FLIGHT_LEN = fl[-1]['at']; TOTAL = OPENING_LEN + FLIGHT_LEN

def card(x, base, tag):
    clock = base + x['at']
    badges = '<span class="b time">%s</span>' % mmss(clock)
    if x['slot']: badges += '<span class="b">%s</span>' % ('%d שניות' % x['slot'] if x['slot'] < 60 else ('דקה' if x['slot'] == 60 else 'דקה ו־%d שניות' % (x['slot'] - 60)))
    if x['steps']: badges += '<span class="b click">%s</span>' % ('קליק אחד' if x['steps'] == 1 else '%d קליקים' % x['steps'])
    if x['video']: badges += '<span class="b vid">סרטון%s%s</span>' % (' ' + x['vlen'] if x.get('vlen') else '', ' · עם קול, לא מדברים' if x['video'].startswith('v1-') else (' · לא מדברים' if x['video'] != 'after-conference' else ''))
    if x.get('private'): badges += '<span class="b prv">רק בקישור הפרטי</span>'
    say = ''.join('<p>%s</p>' % p for p in x['say']) or '<p class="none">אין הערות לשקף הזה.</p>'
    todo = ('<div class="todo"><b>תזכורת לעצמך, לא לומר</b>' + ''.join('<p>%s</p>' % p for p in x['todo']) + '</div>') if x['todo'] else ''
    return ('<article class="s"><div class="pic"><img src="%s" alt=""><div class="num">%s%d</div></div><div class="txt"><div class="ttl">%s</div><div class="meta">%s</div>%s%s</div></article>'
            % (x['pic'], tag, x['k'], x['title'], badges, say, todo))

def rows(xs, base, tag):
    return ''.join('<tr><td class="n"><bdi>%s%d</bdi></td><td class="n">%s</td><td class="n">%s</td><td>%s</td><td class="n">%s</td><td class="n">%s</td></tr>'
                   % (tag, x['k'], mmss(base + x['at']), x['slot'] or '', x['title'], x['steps'] or '', ('▶ <bdi>' + (x.get('vlen') or '') + '</bdi>') if x['video'] else '') for x in xs)

flight_cards = []
for letter, name, a, z, desc in bf.CH:
    flight_cards.append('<h3 class="ch"><b>%s</b>%s<i>שקפים %d עד %d · %s עד %s בשעון</i></h3>' % (letter, name, a, z, mmss(OPENING_LEN + fl[a - 1]['at']), mmss(OPENING_LEN + fl[z - 1]['at'] + fl[z - 1]['slot'])))
    flight_cards += [card(x, OPENING_LEN, '') for x in fl[a - 1:z]]

doc = '''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">
<title>דף אימון · הערות לדובר · Design AI 8.0</title><style>
@font-face{font-family:'Ploni';src:url('../../fonts/ploni-regular.woff2') format('woff2');font-weight:400}
@font-face{font-family:'Ploni';src:url('../../fonts/ploni-bold.woff2') format('woff2');font-weight:700 900}
@font-face{font-family:'JetBrains Mono';src:url('../../fonts/JetBrainsMono-Regular.ttf') format('truetype')}
:root{--ink:#111114;--dim:#5b5b63;--line:#d9d9d2;--lime:#4d5e00;--limebg:#eaf4a8;--amber:#8a5200;--amberbg:#ffe7bf;--pink:#a3104f;--pinkbg:#ffe6f0}
*{box-sizing:border-box;margin:0;padding:0}
@page{size:A4;margin:13mm 12mm}
body{color:var(--ink);font:400 12pt/1.55 'Ploni',Arial,sans-serif;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.wrap{max-width:186mm;margin:0 auto}
h1{font:900 30pt/1.1 'Ploni',sans-serif;letter-spacing:-.01em}
.sub{color:var(--dim);margin-top:5pt;font-size:12.5pt}
.stats{display:flex;flex-wrap:wrap;gap:7pt;margin:14pt 0 4pt}
.stats span{border:1px solid var(--line);border-radius:8pt;padding:6pt 11pt}
.stats b{font-weight:700}
.how{margin-top:12pt;padding:11pt 13pt;border:1px solid var(--line);border-radius:10pt}
.how h4{font:700 12.5pt/1.2 'Ploni',sans-serif;margin-bottom:5pt}
.how li{margin:3pt 18pt 0 0}
h2{font:900 20pt/1.15 'Ploni',sans-serif;margin:0 0 9pt;padding:9pt 13pt;background:var(--ink);color:#fff;border-radius:9pt;break-after:avoid}
h2 small{font:400 11.5pt/1 'Ploni',sans-serif;color:rgba(255,255,255,.7);margin-inline-start:9pt}
.part{break-before:page}
h3{font:700 13pt/1.2 'Ploni',sans-serif;margin:16pt 0 7pt}
h3.ch{display:flex;align-items:center;gap:9pt;margin:16pt 0 9pt;padding-bottom:6pt;border-bottom:2px solid var(--ink);font-size:15pt;font-weight:900;break-after:avoid}
h3.ch b{display:grid;place-items:center;width:22pt;height:22pt;border-radius:50%;background:#d6f225;font:700 12pt/1 'Ploni',sans-serif}
h3.ch i{margin-inline-start:auto;font:400 10.5pt/1 'Ploni',sans-serif;font-style:normal;color:var(--dim)}
table{width:100%;border-collapse:collapse;font-size:10pt;margin-bottom:6pt}
th,td{border-bottom:1px solid var(--line);padding:2.6pt 6pt;text-align:right}
th{font-weight:700;background:#f1f1ec}
td.n{white-space:nowrap;font:400 9pt/1.3 'JetBrains Mono',monospace;direction:ltr;text-align:right}
tr{break-inside:avoid}
.s{display:grid;grid-template-columns:60mm 1fr;gap:6mm;padding:9pt 0 11pt;border-bottom:1px solid var(--line);break-inside:avoid}
.pic{position:relative;align-self:start}
.pic img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:5pt;border:1px solid #000;background:#000}
.num{position:absolute;top:5pt;right:5pt;min-width:20pt;height:20pt;padding:0 5pt;border-radius:5pt;background:#d6f225;color:#050506;font:700 11pt/20pt 'JetBrains Mono',monospace;text-align:center}
.ttl{font:900 14pt/1.2 'Ploni',sans-serif}
.meta{display:flex;flex-wrap:wrap;gap:4pt;margin:5pt 0 2pt}
.b{font:400 9.5pt/1 'Ploni',sans-serif;padding:4pt 7pt;border-radius:5pt;background:#f1f1ec;color:var(--dim)}
.b.time{font-family:'JetBrains Mono',monospace;background:var(--ink);color:#fff}
.b.click{background:var(--limebg);color:var(--lime)} .b.vid{background:var(--amberbg);color:var(--amber)} .b.prv{background:var(--pinkbg);color:var(--pink)}
.txt p{font-size:12.5pt;line-height:1.5;margin-top:6pt}
.txt p b{background:var(--limebg);color:#2f3a00;font-weight:700;padding:0 4pt;border-radius:4pt}
.txt p .k{font:700 9pt/1 'Ploni',sans-serif;background:var(--ink);color:#fff;border-radius:4pt;padding:3pt 6pt;vertical-align:1pt}
.txt p.none{color:var(--dim)}
.todo{margin-top:8pt;padding:7pt 10pt;border-right:3pt solid var(--pink);background:var(--pinkbg);border-radius:6pt}
.todo>b{display:block;font:700 9.5pt/1 'Ploni',sans-serif;color:var(--pink)}
.todo p{font-size:10pt;line-height:1.45;color:#52082a;margin-top:4pt}
.todo p b{background:none;color:inherit;padding:0}
@media screen{body{background:#eeeee9;padding:24px}.wrap{background:#fff;padding:14mm 12mm;border-radius:10px}}
</style></head><body><div class="wrap">
<h1>דף אימון · הערות לדובר</h1>
<p class="sub">Design AI 8.0 · 16.12.2026 · הבימה · דברי הפתיחה ואחריהם "שלושת השערים". נבנה מתוך המצגות כפי שהן ב־{{built}}.</p>
<div class="stats"><span>פתיחה: <b>{{no}} שקפים</b>, <b dir="ltr">{{ol}}</b></span><span>הטיסה: <b>{{nf}} שקפים</b>, <b dir="ltr">{{fll}}</b></span><span>יחד: <b dir="ltr">{{tot}}</b> מתוך 30 דקות</span><span>מרווח: <b dir="ltr">{{spare}}</b></span><span><b>{{clicks}}</b> קליקים</span></div>
<div class="how"><h4>איך לקרוא את הדף</h4><ul>
<li>לכל שקף יש תמונה, השעה שבה הוא אמור לעלות <b>בשעון של 30 הדקות</b>, כמה זמן יש לו, ומה אומרים.</li>
<li>מילים מסומנות בירוק הן הדגשה או רגע של קליק. תגית שחורה "קליק" אומרת שהמשפט נאמר אחרי הקליק הזה.</li>
<li>קופסה ורודה היא תזכורת בשבילך. לא אומרים אותה על הבמה.</li>
<li>בזמן סרטון שותקים. מה שהקהל צריך לדעת נאמר בשקף שלפני הסרטון, ובשקף הסרטון כתוב רק מה שאומרים כשהוא נגמר. בסרטון הפגישה (שקף {{v1}} בטיסה) יש גם קול.</li>
<li>הזמנים הם יעד, לא מדידה. תסמן לעצמך איפה אתה חורג.</li>
</ul></div>
<h3>הסדר בעמוד אחד · הפתיחה</h3>
<table><tr><th>#</th><th>בשעון</th><th>שניות</th><th>שקף</th><th>קליקים</th><th>סרטון</th></tr>{{rows_o}}</table>
<h3>הסדר בעמוד אחד · הטיסה</h3>
<table><tr><th>#</th><th>בשעון</th><th>שניות</th><th>שקף</th><th>קליקים</th><th>סרטון</th></tr>{{rows_f}}</table>
<section class="part"><h2>חלק א · דברי הפתיחה<small>{{no}} שקפים · 0:00 עד {{ol}}</small></h2>{{cards_o}}</section>
<section class="part"><h2>חלק ב · הטיסה: שלושת השערים<small>{{nf}} שקפים · {{ol}} עד {{tot}}</small></h2>{{cards_f}}</section>
</div></body></html>'''
_d = datetime.date.today()
rep = {'v1': next(x['k'] for x in fl if x['video'] and x['video'].startswith('v1-')), 'built': '%d.%d' % (_d.day, _d.month), 'no': len(op), 'nf': len(fl), 'ol': mmss(OPENING_LEN), 'fll': mmss(FLIGHT_LEN), 'tot': mmss(TOTAL), 'spare': mmss(SHOW - TOTAL),
       'clicks': sum(x['steps'] for x in op + fl), 'rows_o': rows(op, 0, 'פ'), 'rows_f': rows(fl, OPENING_LEN, ''),
       'cards_o': ''.join(card(x, 0, 'פ') for x in op), 'cards_f': ''.join(flight_cards)}
for k, v in rep.items(): doc = doc.replace('{{%s}}' % k, str(v))
os.makedirs(OUT, exist_ok=True)
hp = os.path.join(OUT, 'דף-אימון-הערות-לדובר.html'); pp = hp[:-5] + '.pdf'
open(hp, 'w', encoding='utf-8').write(doc)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                '--print-to-pdf=' + pp, 'http://localhost:4180/rehearsal/' + FOLDER + '/' + 'דף-אימון-הערות-לדובר.html'], check=True, stderr=subprocess.DEVNULL)
print('opening', len(op), mmss(OPENING_LEN), '| flight', len(fl), mmss(FLIGHT_LEN), '| total', mmss(TOTAL), '| clicks', rep['clicks'], '|', os.path.getsize(pp) // 1024, 'KB')
