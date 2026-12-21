"""Build the STAGE copy into _stage-vercel/ : everything the show needs, at full quality, nothing stripped.

Unlike the public share copies, this one keeps the speaker notes, the presenter view, the research slide
(data-noshare) and the original videos. It is for Daniel and the technician only: the address is not published
and every page carries noindex.

  python3 -I build-stage.py        then:  cd _stage-vercel && vercel deploy --prod --yes
  Open:  <address>/stage.html      (the root address redirects there)
"""
import json, os, re, shutil

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(SRC, "_stage-vercel")

def noindex(html):
    if 'name="robots"' in html:
        return html
    return re.sub(r'(<meta charset="?[Uu][Tt][Ff]-8"?>)', r'\1\n<meta name="robots" content="noindex,nofollow">', html, count=1)

os.makedirs(OUT, exist_ok=True)

# ---- the flight deck, as it is ----
flight = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
refs = set(re.findall(r'''["'(]((?:assets|scenes|fonts)/[^"'()\s]+\.[A-Za-z0-9]+)''', flight))
for name in re.findall(r'data-scene="([^"]+)"', flight):
    refs.add("scenes/loops/%s.mp4" % name)
m = re.search(r"clients: \[(.*?)\]", flight, re.S)
if m:
    for c in re.findall(r"'([a-z0-9-]+)'", m.group(1)):
        refs.add("assets/clients/white/%s.png" % c)
for f in re.findall(r'data-src="([^"]+)"', flight):
    refs.add(f)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(noindex(flight))

copied, missing, size = 0, [], 0
for r in sorted(refs):
    src = os.path.join(SRC, r)
    if not os.path.isfile(src):
        missing.append(r)
        continue
    dst = os.path.join(OUT, r)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not (os.path.isfile(dst) and os.path.getsize(dst) == os.path.getsize(src) and os.path.getmtime(dst) >= os.path.getmtime(src)):
        shutil.copy2(src, dst)
    copied += 1

# ---- fonts (the presenter view uses them too), presenter, stage ----
shutil.copytree(os.path.join(SRC, "fonts"), os.path.join(OUT, "fonts"), dirs_exist_ok=True)
for name in ("presenter.html", "stage.html"):
    h = open(os.path.join(SRC, name), encoding="utf-8").read()
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(noindex(h))

# ---- the opening, with its speaker notes ----
op_out = os.path.join(OUT, "opening")
os.makedirs(op_out, exist_ok=True)
op = open(os.path.join(SRC, "opening", "index.html"), encoding="utf-8").read()
open(os.path.join(op_out, "index.html"), "w", encoding="utf-8").write(noindex(op))
if os.path.isdir(os.path.join(op_out, "assets")):
    shutil.rmtree(os.path.join(op_out, "assets"))
shutil.copytree(os.path.join(SRC, "opening", "assets"), os.path.join(op_out, "assets"), ignore=shutil.ignore_patterns("*.before-*"))

# ---- the root address opens the stage file ----
json.dump({"redirects": [{"source": "/", "destination": "/stage.html", "permanent": False}],
           "headers": [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}]},
          open(os.path.join(OUT, "vercel.json"), "w"), indent=1)

big = []
for d, _, fs in os.walk(OUT):
    if ".vercel" in d:
        continue
    for f in fs:
        n = os.path.getsize(os.path.join(d, f))
        size += n
        if n > 20e6:
            big.append((round(n / 1e6, 1), f))
print("flight slides:", flight.count('<section class="slide'), "| notes:", flight.count('<aside class="notes">'),
      "| private slide kept:", "data-noshare" in flight)
print("opening slides with notes:", op.count('<template class="spk">'))
print("files copied:", copied, "| total %.0f MB" % (size / 1e6), "| biggest:", sorted(big, reverse=True)[:3])
print("missing (unused references):", missing)
