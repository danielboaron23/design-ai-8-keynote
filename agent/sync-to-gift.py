"""Make the dark copy of the agent guide inside the gift site.

agent/index.html is the source (light "lab" look, its own site).
gift/agent/index.html is generated from it: same content, the gift page's dark look and fonts,
and the "Gate Card" link points home ("../") instead of to the other site.

Run after any change to agent/index.html:   python3 -I agent/sync-to-gift.py
"""
import os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "agent")
DST = os.path.join(ROOT, "gift", "agent")

s = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()

def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)

once('<html lang="he" dir="rtl" data-theme="lab">', '<html lang="he" dir="rtl" data-theme="flight">')
once('<style>', '<meta name="theme-color" content="#050506">\n<style>')
# the gift site's fonts and lighter type, only in this copy
once('</style>', """
/* gift-site copy: the gift page's fonts and lighter weights */
@font-face{font-family:'ElmsSans';src:url('../fonts/ElmsSans-VariableFont_wght.ttf') format('truetype');font-weight:100 900;font-display:swap}
@font-face{font-family:'Heebo';src:url('../fonts/Heebo-Light.ttf') format('truetype');font-weight:300;font-display:swap}
@font-face{font-family:'Heebo';src:url('../fonts/Heebo-Regular.ttf') format('truetype');font-weight:400;font-display:swap}
@font-face{font-family:'Heebo';src:url('../fonts/Heebo-Medium.ttf') format('truetype');font-weight:500;font-display:swap}
[data-theme="flight"]{--sans:'ElmsSans','Heebo','Helvetica Neue',Arial,sans-serif}
[data-theme="flight"] h1{font-weight:300;letter-spacing:-.02em}
[data-theme="flight"] .step h2,[data-theme="flight"] .after h2{font-weight:400}
[data-theme="flight"] b,[data-theme="flight"] .links a .t,[data-theme="flight"] details summary,[data-theme="flight"] .res h3,[data-theme="flight"] .tile b{font-weight:500}
[data-theme="flight"] .copy{font-weight:500}
.home{display:inline-flex;align-items:center;gap:8px;font:400 13px/1 var(--mono);letter-spacing:.12em;color:var(--soft);text-decoration:none;margin-top:14px}
.home:hover{color:var(--lime)}
</style>""")
# a way back to the gift page, and the Gate Card link stays inside the site
once('<div class="top"><span>DESIGN AI 8.0 · 16.12.26</span>',
     '<div class="top"><a class="home" href="../">← THREE GATES · GIFT</a>')
n = len(re.findall(r'href="https://three-gates-gift\.vercel\.app" target="_blank" rel="noopener" data-gift-home', s))
assert n == 1, n
s = s.replace('href="https://three-gates-gift.vercel.app" target="_blank" rel="noopener" data-gift-home', 'href="../" data-gift-home')

os.makedirs(DST, exist_ok=True)
open(os.path.join(DST, "index.html"), "w", encoding="utf-8").write(s)
for sub in ("fonts", "img"):
    shutil.copytree(os.path.join(SRC, sub), os.path.join(DST, sub), dirs_exist_ok=True)
print("wrote", os.path.relpath(os.path.join(DST, "index.html"), ROOT))
