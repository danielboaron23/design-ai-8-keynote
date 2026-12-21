#!/usr/bin/env python3
"""Exports every speaker note of the opening and of the flight talk to one editable document (HTML, uploaded to Google Docs),
and a base copy (JSON) to compare against when the edited text comes back. PRIVATE: holds the speaker notes.

  python3 -I rehearsal/notes-edit/export_notes.py   ->  rehearsal/notes-edit/notes-edit.html and base.json

One heading per slide ("פתיחה 3 · ..." / "הרצאה 9 · ..."): the headings are the keys for the way back, the text under them is free.
A reminder (not said) starts with "תזכורת:". Which click a line belongs to is NOT in the document: on the way back every line
keeps the click of the line it was (a new line takes the click of the line above it)."""
import os, re, json, html
HERE = os.path.dirname(os.path.abspath(__file__)); DECK = os.path.dirname(os.path.dirname(HERE))
_src = open(os.path.join(DECK, 'rehearsal', 'flow-2026-11-29', 'build_flow.py'), encoding='utf-8').read(); _g = {}
exec(_src[_src.index('HE = {'):_src.index('assert len(slides)')], _g); HE = _g['HE']

def lines_of(notes_html):
    out = []
    for attrs, inner in re.findall(r'<p([^>]*)>([\s\S]*?)</p>', notes_html):
        s = re.search(r'data-s="(\d+)"', attrs); e = re.search(r'data-e="(\d+)"', attrs)
        out.append(dict(todo='todo-n' in attrs, s=int(s.group(1)) if s else None, e=int(e.group(1)) if e else None, attrs=attrs, html=inner))
    return out

def show(inner):   # what the document shows: bold kept, every other tag dropped
    t = re.sub(r'<(/?)b>', lambda m: '\x00%sb\x01' % m.group(1), inner)
    t = re.sub(r'<[^>]+>', '', t)
    return html.escape(html.unescape(t), quote=False).replace('\x00', '<').replace('\x01', '>')

plain = lambda inner: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', inner))).strip()

slides = []
o = open(os.path.join(DECK, 'opening', 'index.html'), encoding='utf-8').read()
cut = o.find('<!-- Slides cut'); o = o[:cut] if cut > 0 else o
for k, b in enumerate(re.split(r'(?=<section class="slide)', o)[1:], 1):
    spk = re.search(r'<template class="spk">([\s\S]*?)</template>', b)
    slides.append(dict(key='פתיחה %d' % k, deck='opening', k=k, title=re.search(r'data-title="([^"]*)"', b).group(1), lines=lines_of(spk.group(1)) if spk else []))
s = open(os.path.join(DECK, 'index.html'), encoding='utf-8').read()
for k, b in enumerate(re.split(r'(?=<section class="slide)', s)[1:], 1):
    b = b[:b.index('</section>')]
    n = re.search(r'<aside class="notes">([\s\S]*?)</aside>', b)
    slides.append(dict(key='הרצאה %d' % k, deck='flight', k=k, title=HE[re.search(r'data-title="([^"]*)"', b).group(1)], lines=lines_of(n.group(1)) if n else []))

odd = []; tags = set()
body = []
for part, name in (('opening', 'חלק א · דברי הפתיחה'), ('flight', 'חלק ב · ההרצאה: שלושת השערים')):
    body.append('<h1>%s</h1>' % name)
    for sl in [x for x in slides if x['deck'] == part]:
        body.append('<h2>%s · %s</h2>' % (sl['key'], html.escape(sl['title'], quote=False)))
        prev = 0
        for ln in sl['lines']:
            tags |= set(re.findall(r'<(\w+)', ln['html']))
            ln['text'] = plain(ln['html'])
            if ln['todo']:
                body.append('<p style="color:#888888">תזכורת: %s</p>' % show(ln['html'])); continue
            body.append('<p>%s</p>' % show(ln['html']))
        if not sl['lines']: body.append('<p style="color:#888888">תזכורת: אין הערות לשקף הזה.</p>')

doc = '''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>הערות דובר · גרסת עריכה</title></head><body dir="rtl">
<p style="font-size:22pt"><b>הערות דובר · גרסת עריכה</b></p>
<p>Design AI 8.0 · דברי הפתיחה וההרצאה · כפי שהן במצגות ב־13.12. המסמך פרטי, לא לשתף.</p>
<p><b>איך עורכים:</b></p>
<p>1. משנים, מוחקים ומוסיפים שורות חופשי. כל שורה היא משפט שאומרים.</p>
<p>2. לא נוגעים בכותרות של השקפים ("פתיחה 3 · ...", "הרצאה 9 · ..."). לפיהן הטקסט חוזר למקום.</p>
<p>3. הקליקים נשארים במקומם: כל שורה נשארת בקליק שבו היא הייתה, ושורה חדשה מצטרפת לקליק של השורה שמעליה. כדי להעביר משפט לקליק אחר, כותבים ל־Claude.</p>
<p>4. שורה אפורה שמתחילה ב"תזכורת:" לא נאמרת, ולא מופיעה בתצוגת המרצה על הבמה. אפשר למחוק או לערוך גם אותה.</p>
<p>5. כשסיימת, כותבים ל־Claude "סיימתי".</p>
%s
</body></html>''' % '\n'.join(body)
open(os.path.join(HERE, 'notes-edit.html'), 'w', encoding='utf-8').write(doc)
json.dump(slides, open(os.path.join(HERE, 'base.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('slides', len(slides), '| lines', sum(len(x['lines']) for x in slides), '| reminders', sum(1 for x in slides for l in x['lines'] if l['todo']), '| tags inside notes', sorted(tags))
