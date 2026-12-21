# Draft: a Spring click on talk slide 2, between Design to Code and the change into the captain.
# python3 scenes/drafts/spring-clip/build_draft.py [src=index.html] [out=draft-spring-click.html] [clip path as written in the page]
# Order on the slide after this: 0 real figure + logo wall, 1 Design to Code, 2 Spring clip (12 s; when it ends the wall comes back by itself), 3 the change into the captain.
import io, sys

src = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
out = sys.argv[2] if len(sys.argv) > 2 else 'draft-spring-click.html'
clip = sys.argv[3] if len(sys.argv) > 3 else 'scenes/drafts/spring-clip/spring-tall.mp4'
s = io.open(src, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:90], s.count(old))
    s = s.replace(old, new)

# 1. CSS: the wall is hidden for Design to Code and while the clip plays; it is back once the clip is over and stays for the change.
rep('.intro[data-s="1"] .wall,.intro[data-s="1"] .wall-cap,.intro[data-s="2"] .wall,.intro[data-s="2"] .wall-cap{opacity:0}',
    '.intro[data-s="1"] .wall,.intro[data-s="1"] .wall-cap,.intro[data-s="2"]:not(.sp-done) .wall,.intro[data-s="2"]:not(.sp-done) .wall-cap{opacity:0}\n'
    '/* 14.12 draft: the Spring click. A tall clip on black over the left half of the slide (the canvas of Spring, made dark so it melts into the slide); when it ends it fades and the wall is back. */\n'
    '.intro[data-s="2"] .d2c.on,.intro[data-s="3"] .d2c.on{opacity:0;transition:opacity .35s}\n'
    '.intro .spring{position:absolute;left:0;top:44px;width:646px;height:1036px;pointer-events:none}\n'
    '.intro .spring video{position:absolute;left:0;top:0;width:646px;height:996px;opacity:0;mix-blend-mode:screen;transition:opacity .45s;'
    '-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 18px,#000 calc(100% - 30px),transparent 100%),linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 26px),transparent 100%);-webkit-mask-composite:source-in;'
    'mask-image:linear-gradient(90deg,transparent 0,#000 18px,#000 calc(100% - 30px),transparent 100%),linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 26px),transparent 100%);mask-composite:intersect}\n'
    '.intro .spring small{position:absolute;left:30px;bottom:16px;direction:ltr;font:400 15px/1 var(--mono);letter-spacing:.08em;color:var(--faint);opacity:0;transition:opacity .45s}\n'
    '.intro[data-s="2"]:not(.sp-done) .spring video,.intro[data-s="2"]:not(.sp-done) .spring small{opacity:1;transition:opacity .5s .3s}\n'
    '.no-motion .intro .spring video,.print-mode .intro .spring video{transition:none}')

# 2. Markup: the Spring window, and the change moves from click 2 to click 3.
rep('<i data-step="2" hidden></i></div>',
    '<i data-step="3" hidden></i></div>\n'
    '    <div class="spring" data-step="2"><video muted playsinline preload="auto" src="' + clip + '"></video><small>Staged demo · Illustrative workspace</small></div>')

# 3. JS: the change is now click 3, and the clip plays on click 2.
rep("if (step < 2){\n      if (!f.classList.contains('real')", "if (step < 3){\n      if (!f.classList.contains('real')")
rep("if (was !== 1 || reduce || m.readyState < 2) return;", "if (was !== 2 || reduce || m.readyState < 2) return;")
rep("  function toggleVideo(){",
    "  /* 14.12 draft: the Spring click. Only a press forward from Design to Code plays the clip; when it ends the window fades and the logo wall is back.\n"
    "     Reaching this click any other way (a press back, no motion, clip not loaded) shows the wall straight away. */\n"
    "  function springOf(sl){ return sl ? sl.querySelector('.spring video') : null; }\n"
    "  function springStep(sl){\n"
    "    var c = springOf(sl); if (!c) return;\n"
    "    var was = sl._sp; sl._sp = step;\n"
    "    if (!c.dataset.on){\n"
    "      c.dataset.on = '1';\n"
    "      c.addEventListener('ended', function(){ sl.classList.add('sp-done'); });\n"
    "      c.addEventListener('error', function(){ sl.classList.add('sp-done'); });\n"
    "    }\n"
    "    if (step === 2 && was === 1 && !reduce && c.readyState >= 2){\n"
    "      sl.classList.remove('sp-done');\n"
    "      try { c.currentTime = 0; } catch (e) {}\n"
    "      var p = c.play(); if (p && p.catch) p.catch(function(){ sl.classList.add('sp-done'); });\n"
    "      return;\n"
    "    }\n"
    "    if (step === 2 && was === 2) return;                       /* same click applied again: leave the clip alone */\n"
    "    c.pause();\n"
    "    if (step >= 2) sl.classList.add('sp-done'); else { sl.classList.remove('sp-done'); try { c.currentTime = 0; } catch (e) {} }\n"
    "  }\n"
    "  function leaveSpring(sl){ var c = springOf(sl); if (!c) return; c.pause(); sl._sp = null; }\n"
    "  function toggleVideo(){")
rep("    figStep(sl);\n    leadStep(sl);", "    springStep(sl);\n    figStep(sl);\n    leadStep(sl);")
rep("leaveFig(old); leaveLead(old);", "leaveFig(old); leaveSpring(old); leaveLead(old);")

# 4. Notes (draft wording, mine, waiting for his word): a line for the Spring click; the change lines move to click 3.
rep('<p data-s="2"><b>קליק:</b> עכשיו אני מחליף כובע: מהמארח למעצב.</p><p data-s="2">ואני תמיד מחפש איך לגרום לעבודה שלי לזוז מהר יותר.</p>',
    '<p data-s="2"><b>קליק:</b> וביום־יום אני VP Design ב-Spring. זה מה שאנחנו בונים שם.</p>'
    '<p data-s="3"><b>קליק:</b> עכשיו אני מחליף כובע: מהמארח למעצב.</p><p data-s="3">ואני תמיד מחפש איך לגרום לעבודה שלי לזוז מהר יותר.</p>'
    '<p class="todo-n">הסרטון של Spring נמשך 12 שניות. כשהוא נגמר קיר הלוגואים חוזר לבד, ורק אז הקליק לקפטן.</p>')

io.open(out, 'w', encoding='utf-8').write(s)
print('wrote', out, len(s))
