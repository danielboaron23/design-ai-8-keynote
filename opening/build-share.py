"""Build the public share copy of the opening into ../_share-opening/ (then: cd ../_share-opening && vercel deploy --prod --yes).

- adds noindex
- drops the slides kept aside in <template id="cut-slides">
- copies assets/ as they are
- puts the flight talk next to it at flight/ (taken from ../_share-vercel/, which ~/demo-rec/edit/00-admin/build_share2.py builds:
  no speaker notes, no private slide), so one click past the opening's last slide opens the talk,
  and one click back from the talk's first slide returns to the opening's last slide
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "_share-opening")
FLIGHT_SRC = os.path.join(ROOT, "_share-vercel")

s = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()

def once(text, a, b):
    assert text.count(a) == 1, (text.count(a), a[:60])
    return text.replace(a, b)

s = once(s, '<head>', '<head>\n<meta name="robots" content="noindex,nofollow">')
s = once(s, "location.href='../index.html#1'", "location.href='flight/#1'")
m = re.search(r"\n*<!-- Slides cut on 29\.11\.2026[^>]*-->\n<template id=\"cut-slides\">[\s\S]*?</template>", s)
assert m
s = s[:m.start()] + s[m.end():]
n_slides = len(re.findall(r'<section class="slide', s))
# speaker notes stay out of the public copy
s, n_notes = re.subn(r'\n\s*<template class="spk">[\s\S]*?</template>', '', s)
assert n_notes == n_slides, (n_notes, n_slides)

os.makedirs(OUT, exist_ok=True)
dst_assets = os.path.join(OUT, "assets")
if os.path.isdir(dst_assets):
    shutil.rmtree(dst_assets)
shutil.copytree(os.path.join(HERE, "assets"), dst_assets, ignore=shutil.ignore_patterns("*.before-*"))
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(s)

refs = set(re.findall(r'(assets/[A-Za-z0-9_./\-]+\.(?:webp|svg|png|jpe?g|mp4|js|woff2?|ttf|css))', s))
missing = [r for r in refs if not os.path.exists(os.path.join(OUT, r))]
print("opening slides:", n_slides, "| missing files:", missing)

# ---- the flight talk, next to the opening ----
fl_out = os.path.join(OUT, "flight")
if os.path.isdir(fl_out):
    shutil.rmtree(fl_out)
shutil.copytree(FLIGHT_SRC, fl_out, ignore=shutil.ignore_patterns(".vercel", ".gitignore", "*.before-*"))
fp = os.path.join(fl_out, "index.html")
f = open(fp, encoding="utf-8").read()
f = once(f, "    else if (i > 0) show(i - 1, true);\n  }",
            "    else if (i > 0) show(i - 1, true);\n    else location.href = '../#" + str(n_slides) + "';\n  }")
open(fp, "w", encoding="utf-8").write(f)
tot = sum(os.path.getsize(os.path.join(d, x)) for d, _, xs in os.walk(OUT) for x in xs if ".vercel" not in d)
print("flight slides:", len(re.findall(r'<section class="slide', f)), "| site total %.1f MB" % (tot / 1e6))
