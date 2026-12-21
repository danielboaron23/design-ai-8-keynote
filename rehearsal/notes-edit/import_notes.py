#!/usr/bin/env python3
"""Brings hand-edited speaker notes back from the Google Doc into the decks. PRIVATE: works on the speaker notes.

  python3 -I rehearsal/notes-edit/import_notes.py                      -> lists every slide that differs from base.json (changes nothing)
  python3 -I rehearsal/notes-edit/import_notes.py --apply "הרצאה 3" "פתיחה 7" ...   -> writes those slides into the decks

Reads base.json (what was exported, with the original HTML of every line) and returned.json (the doc as it is now, one object per
paragraph with its runs). A line that did not change keeps its original HTML. A changed line takes the click attributes of the line
it replaced; a new line takes those of the line above it. A comment the speaker left in brackets at the end of a line "(...)" is
not text: if the line without it equals the original, the line counts as unchanged. A soft line break inside a paragraph splits it.
Back up the decks before --apply."""
import os, re, sys, json, html, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); DECK = os.path.dirname(os.path.dirname(HERE))
base = json.load(open(os.path.join(HERE, 'base.json'), encoding='utf-8'))
ret = json.load(open(os.path.join(HERE, 'returned.json'), encoding='utf-8'))
norm = lambda t: re.sub(r'\s+', ' ', t).strip()

def para_lines(p):   # one paragraph -> one or more lines (split at soft breaks), each (text, html)
    parts = [[]]
    for r in p['runs']:
        for n, piece in enumerate(r['text'].split('\n')):
            if n: parts.append([])
            if piece: parts[-1].append((piece, r['bold']))
    out = []
    for runs in parts:
        text = norm(''.join(t for t, _ in runs))
        if not text: continue
        h = ''.join(('<b>%s</b>' if b and t.strip() else '%s') % html.escape(t, quote=False) for t, b in runs)
        out.append((text, re.sub(r'\s+', ' ', h).replace('</b><b>', '').strip()))
    return out

groups = {}; cur = None
for p in ret:
    t = norm(p['text'])
    if p['style'] == 'HEADING_2':
        m = re.match(r'(פתיחה|הרצאה) (\d+)', t); cur = '%s %s' % m.groups(); groups[cur] = []
    elif p['style'] == 'HEADING_1': cur = None
    elif cur: groups[cur] += para_lines(p)

def plan(sl):
    """-> (ops, comments). ops: list of ('keep', base_line) / ('new', text, html, todo, attrs_from) ; deleted lines are just absent."""
    b = [('תזכורת: ' if l['todo'] else '') + norm(l['text']) for l in sl['lines']]
    bset = set(b); r = []; comments = []
    for text, h in groups[sl['key']]:
        if text not in bset:
            m = re.match(r'^(.*\S)\s*\(([^()]*)\)\s*$', text)
            if m and m.group(1) in bset: comments.append((m.group(1), m.group(2))); text = m.group(1)
        r.append((text, h))
    rt = [x[0] for x in r]; ops = []; last = None
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, b, rt, autojunk=False).get_opcodes():
        if tag == 'equal':
            for i in range(i1, i2): ops.append(('keep', sl['lines'][i])); last = sl['lines'][i]
        else:
            for n, j in enumerate(range(j1, j2)):
                src = sl['lines'][min(i1 + n, i2 - 1)] if i2 > i1 else (last or (sl['lines'][i1] if i1 < len(sl['lines']) else None))
                text, h = r[j]; todo = text.startswith('תזכורת:')
                if todo: h = re.sub(r'^\s*(<b>)?\s*תזכורת:\s*', lambda m: m.group(1) or '', h)
                attrs = src['attrs'] if src else ''
                if todo and 'todo-n' not in attrs: attrs = ' class="todo-n"'
                if not todo and 'todo-n' in attrs: attrs = ''
                ops.append(('new', text, h, attrs)); 
            for i in range(i1, i2): ops.append(('gone', sl['lines'][i]))
    return ops, comments

changed = []
for sl in base:
    ops, comments = plan(sl)
    if any(o[0] != 'keep' for o in ops) or comments: changed.append((sl, ops, comments))

if '--apply' not in sys.argv:
    for sl, ops, comments in changed:
        print('\n=== %s · %s' % (sl['key'], sl['title']))
        for o in ops:
            if o[0] == 'gone': print('   - ' + o[1]['text'])
            if o[0] == 'new': print('   + [%s] %s' % (o[3].strip(), o[2]))
        for c in comments: print('   ? (%s)  on: %s' % (c[1], c[0][:40]))
    sys.exit()

want = sys.argv[sys.argv.index('--apply') + 1:]
files = {'opening': os.path.join(DECK, 'opening', 'index.html'), 'flight': os.path.join(DECK, 'index.html')}
src = {k: open(v, encoding='utf-8').read() for k, v in files.items()}
for sl, ops, comments in changed:
    if sl['key'] not in want: continue
    old = ''.join('<p%s>%s</p>' % (l['attrs'], l['html']) for l in sl['lines'])
    assert src[sl['deck']].count(old) == 1, 'notes of %s not found exactly once in the deck (changed since the export?)' % sl['key']
    new = ''.join('<p%s>%s</p>' % ((o[1]['attrs'], o[1]['html']) if o[0] == 'keep' else (o[3], o[2])) for o in ops if o[0] != 'gone')
    src[sl['deck']] = src[sl['deck']].replace(old, new); print('applied', sl['key'], '| lines', len(sl['lines']), '->', sum(1 for o in ops if o[0] != 'gone'))
    want.remove(sl['key'])
assert not want, 'not changed or not found: %s' % want
for k, v in files.items(): open(v, 'w', encoding='utf-8').write(src[k])
